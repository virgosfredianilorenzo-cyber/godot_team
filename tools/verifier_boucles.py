"""Contrôle des boucles exportées, avant de les mettre dans un jeu.

Usage : python3 tools/verifier_boucles.py --tempo 88 --mesures 16 [--temps 4] basse.wav batterie.wav ...

Vérifie la longueur, l'égalité des couches, le raccord et la saturation. Ne juge ni la musique ni le mixage.
Lit le WAV 16 ou 24 bits ; les autres formats (.ogg, WAV flottant) demandent ffmpeg.
Code de sortie : 0 si tout va bien, 1 si un problème est trouvé.
"""
import argparse
import io
import math
import shutil
import subprocess
import sys
import wave
from array import array

TOLERANCE = 0.001  # seconde


def lire(chemin):
    """Renvoie (fréquence, nombre de canaux, échantillons entre -1 et 1, canaux entrelacés)."""
    try:
        source = wave.open(chemin, "rb")
        if source.getsampwidth() not in (2, 3):
            raise wave.Error
    except (wave.Error, EOFError):
        if not shutil.which("ffmpeg"):
            raise ValueError("format non lu sans ffmpeg : exporter en WAV 24 bits") from None
        r = subprocess.run(["ffmpeg", "-v", "error", "-i", chemin, "-f", "wav", "-c:a", "pcm_s16le", "-"], capture_output=True)
        if r.returncode:
            raise ValueError("fichier audio illisible") from None
        # Le WAV reçu par un tube n'annonce pas sa vraie longueur : lire les données jusqu'au bout.
        source = wave.open(io.BytesIO(r.stdout), "rb")
        brut = r.stdout[r.stdout.index(b"data") + 8:]
        return source.getframerate(), source.getnchannels(), [v / 32768 for v in array("h", brut[:len(brut) // 2 * 2])]
    with source:
        brut, taille = source.readframes(source.getnframes()), source.getsampwidth()
        if taille == 2:
            valeurs = [v / 32768 for v in array("h", brut)]
        else:
            valeurs = [int.from_bytes(brut[i:i + 3], "little", signed=True) / 8388608 for i in range(0, len(brut), 3)]
        return source.getframerate(), source.getnchannels(), valeurs


def db(x):
    return 20 * math.log10(x) if x > 0 else -math.inf


def controler(chemin, attendue):
    freq, canaux, v = lire(chemin)
    duree = len(v) / canaux / freq
    if not v:
        return duree, freq, ["fichier vide"], ""
    problemes = []
    ecart = duree - attendue
    if abs(ecart) > TOLERANCE:
        problemes.append(f"durée {duree:.4f} s au lieu de {attendue:.4f} s ({ecart * 1000:+.1f} ms)")
    crete = max(map(abs, v))
    if crete >= 0.999:
        problemes.append("saturation : baisser la piste avant l'export")
    if crete < 0.001:
        problemes.append("piste silencieuse")
    # Raccord : le saut de la fin vers le début, comparé aux plus grands écarts habituels autour de lui.
    zone = int(freq * 0.05)
    for c in range(canaux):
        fin, debut = v[c::canaux][-zone:], v[c::canaux][:zone]
        saut = abs(debut[0] - fin[-1])
        normal = max((abs(b - a) for x in (fin, debut) for a, b in zip(x, x[1:])), default=0)
        if saut > 0.02 and saut > 2 * normal:
            problemes.append(f"claquement probable au raccord (canal {c + 1}, saut de {saut:.2f})")
    niveau = math.sqrt(sum(x * x for x in v) / len(v))
    return duree, freq, problemes, f"crête {db(crete):.1f} dB, moyenne {db(niveau):.1f} dB"


def main(arguments=None):
    p = argparse.ArgumentParser(description="Contrôle des boucles exportées.")
    p.add_argument("--tempo", type=float, required=True)
    p.add_argument("--mesures", type=int, required=True)
    p.add_argument("--temps", type=int, default=4, help="temps par mesure")
    p.add_argument("fichiers", nargs="+")
    a = p.parse_args(arguments)
    if a.tempo <= 0 or a.mesures <= 0 or a.temps <= 0:
        p.error("tempo, mesures et temps doivent être positifs")
    attendue = a.mesures * a.temps * 60 / a.tempo
    print(f"Durée attendue : {attendue:.4f} s")
    bon, vues = True, []
    for f in a.fichiers:
        try:
            duree, freq, problemes, resume = controler(f, attendue)
            vues.append((duree, freq))
        except (ValueError, OSError) as e:
            problemes, resume = [str(e)], ""
        bon &= not problemes
        print(f"{'À REVOIR' if problemes else 'OK':9}{f}  {resume}")
        for x in problemes:
            print("         -", x)
    if len({f for _, f in vues}) > 1:
        bon = False
        print("À REVOIR couches exportées à des fréquences différentes")
    if vues and max(d for d, _ in vues) - min(d for d, _ in vues) > 1.5 / min(f for _, f in vues):
        bon = False
        print("À REVOIR couches de longueurs différentes : elles se décaleraient à chaque tour")
    print("Reste à écouter : le raccord en boucle au casque, le groove, l'équilibre des couches.")
    return 0 if bon else 1


if __name__ == "__main__":
    sys.exit(main())
