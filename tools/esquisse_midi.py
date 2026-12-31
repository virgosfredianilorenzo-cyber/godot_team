"""Fabrique un fichier MIDI et une tablature de basse à partir d'une esquisse JSON.

Usage : python3 tools/esquisse_midi.py esquisse.json dossier_de_sortie

Une seule source pour les deux : la tablature lue et le MIDI entendu ne peuvent pas se contredire.
Chaque mesure est découpée en pas (16 doubles croches en 4/4), séparés par des espaces :
  E3   corde de mi, case 3        Ex   note étouffée sur la corde de mi
  .    la note continue           -    silence
Batterie : une ligne de 16 signes par élément, X fort, x normal, o très léger, - rien.
Accords : X attaque, . tenue, - silence. Format complet : docs/methode-musique-son.md, partie 4.
"""
import json
import struct
import sys
import unicodedata
from pathlib import Path

CORDES = {"G": 43, "D": 38, "A": 33, "E": 28}  # basse 4 cordes, accord standard
ELEMENTS = {"caisse": 36, "claire": 38, "rebord": 37, "charley": 42, "ouvert": 46, "ride": 51, "crash": 49}
FORCES = {"X": 112, "x": 84, "o": 38}
NOTES = {"C": 0, "D": 2, "E": 4, "F": 5, "G": 7, "A": 9, "B": 11}
NOIRE = 480


def hauteur(nom):
    """« F#3 » -> 54 (do central = C4 = 60)."""
    altere = {"#": 1, "b": -1}.get(nom[1:2], 0)
    return 12 * (int(nom[2 if altere else 1:]) + 1) + NOTES[nom[0]] + altere


def lire_basse(mesures, pas):
    """Liste de (pas de départ, durée en pas, corde, case) ; case None pour une note étouffée."""
    notes = []
    tenue = False
    for m, mesure in enumerate(mesures):
        signes = mesure.replace("|", " ").split()
        if len(signes) != pas:
            raise ValueError(f"basse, mesure {m + 1} : {len(signes)} pas au lieu de {pas}")
        for i, s in enumerate(signes):
            if s == ".":
                if not tenue:
                    raise ValueError(f"basse, mesure {m + 1}, pas {i + 1} : « . » sans note à tenir")
                notes[-1][1] += 1
            elif s == "-":
                tenue = False
            elif s[0] in CORDES and (s[1:] == "x" or s[1:].isdigit() and int(s[1:]) <= 24):
                notes.append([m * pas + i, 1, s[0], None if s[1:] == "x" else int(s[1:])])
                tenue = s[1:] != "x"
            else:
                raise ValueError(f"basse, mesure {m + 1}, pas {i + 1} : « {s} » illisible")
    return notes


def tablature(e, pas):
    notes = {n[0]: n for n in lire_basse(e["basse"], pas)}
    par_temps = pas // e.get("temps", 4)
    blocs = []
    for m, accord in enumerate(e["grille"]):
        lignes = {c: f"{c}|" for c in CORDES}
        compte = "  "
        for i in range(pas):
            n = notes.get(m * pas + i)
            for c in CORDES:
                signe = ("x" if n[3] is None else str(n[3])) if n and n[2] == c else ""
                lignes[c] += signe.ljust(3, "-")
            compte += (str(i // par_temps + 1) if i % par_temps == 0 else "e+a"[i % par_temps - 1] if par_temps == 4 else ".").ljust(3)
        blocs.append("\n".join([f"Mesure {m + 1} : {accord}", compte.rstrip()] + [lignes[c] + "|" for c in CORDES]))
    return "\n\n".join(blocs) + "\n"


def longueur_variable(n):
    octets = [n & 0x7F]
    while n := n >> 7:
        octets.append(n & 0x7F | 0x80)
    return bytes(reversed(octets))


def piste(evenements, fin):
    """evenements : liste de (tic, ordre, octets). À tic égal, les fins de note passent d'abord."""
    corps, avant = b"", 0
    for tic, _, octets in sorted(evenements):
        corps += longueur_variable(tic - avant) + octets
        avant = tic
    corps += longueur_variable(fin - avant) + b"\xff\x2f\x00"
    return b"MTrk" + struct.pack(">I", len(corps)) + corps


def meta(genre, texte):
    # Sans accents : le MIDI ne dit pas comment lire ses textes, et les logiciels ne font pas tous le même choix.
    t = unicodedata.normalize("NFD", texte).encode("ascii", "ignore")
    return bytes([0xFF, genre]) + longueur_variable(len(t)) + t


def jouer(liste, canal, tic, fin):
    ev = []
    for debut, duree, note, force in liste:
        a = tic(debut)
        ev.append((a, 1, bytes([0x90 | canal, note, force])))
        ev.append((max(a + 1, min(fin, tic(debut + duree)) - 5), 0, bytes([0x80 | canal, note, 0])))
    return ev


def couches(e, pas):
    """Dictionnaire nom -> (canal, programme General MIDI, liste de notes)."""
    basse = [(d, l, CORDES[c] + (f or 0), 45 if f is None else 96) for d, l, c, f in lire_basse(e["basse"], pas)]
    resultat = {"basse": (0, 33, basse)}
    nb = len(e["grille"])
    for nom, elements in e.get("batterie", {}).items():
        notes = []
        for element, lignes in elements.items():
            lignes = [lignes] if isinstance(lignes, str) else lignes
            for m in range(nb):
                ligne = lignes[m % len(lignes)].replace("|", "").replace(" ", "")
                if len(ligne) != pas:
                    raise ValueError(f"{nom}, {element} : {len(ligne)} pas au lieu de {pas}")
                notes += [(m * pas + i, 1, ELEMENTS[element], FORCES[s]) for i, s in enumerate(ligne) if s != "-"]
        resultat[f"batterie {nom}"] = (9, None, notes)
    if "clavier" in e:
        notes, rythmes = [], e["clavier"]["rythme"]
        for m, accord in enumerate(e["grille"]):
            ligne = rythmes[m % len(rythmes)].replace("|", "").replace(" ", "")
            if len(ligne) != pas:
                raise ValueError(f"clavier : {len(ligne)} pas au lieu de {pas}")
            for i, s in enumerate(ligne):
                if s == "X":
                    duree = 1 + len(ligne[i + 1:]) - len(ligne[i + 1:].lstrip("."))
                    notes += [(m * pas + i, duree, hauteur(n), 70) for n in e["clavier"]["accords"][accord]]
        resultat["clavier"] = (1, 4, notes)
    return resultat


def midi(e):
    temps = e.get("temps", 4)
    pas = temps * 4
    if len(e["basse"]) != len(e["grille"]):
        raise ValueError("il faut une mesure de basse par accord de la grille")
    if not 0 <= e.get("swing", 0) <= 0.5:
        raise ValueError("swing : entre 0 (droit) et 0.5")
    double = NOIRE // 4
    fin = len(e["grille"]) * temps * NOIRE
    # Swing : une double croche sur deux est retardée. 0 = droit, 0.33 = ternaire.
    tic = lambda p: p * double + (round(double * e.get("swing", 0)) if p % 2 else 0)
    depart = [(0, 0, meta(3, e["titre"])), (0, 0, b"\xff\x51\x03" + round(60_000_000 / e["tempo"]).to_bytes(3, "big")),
              (0, 0, bytes([0xFF, 0x58, 4, temps, 2, 24, 8]))]
    depart += [(m * temps * NOIRE, 0, meta(6, a)) for m, a in enumerate(e["grille"])]
    pistes = [piste(depart, fin)]
    for nom, (canal, programme, notes) in couches(e, pas).items():
        ev = [(0, -1, meta(3, nom))]
        if programme is not None:
            ev.append((0, 0, bytes([0xC0 | canal, programme])))
        pistes.append(piste(ev + jouer(notes, canal, tic, fin), fin))
    return b"MThd" + struct.pack(">IHHH", 6, 1, len(pistes), NOIRE) + b"".join(pistes)


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    source, sortie = Path(sys.argv[1]), Path(sys.argv[2])
    esquisse = json.loads(source.read_text(encoding="utf-8"))
    try:
        donnees, tab = midi(esquisse), tablature(esquisse, esquisse.get("temps", 4) * 4)
    except (ValueError, KeyError) as erreur:
        sys.exit(f"Esquisse à corriger : {erreur}")
    sortie.mkdir(parents=True, exist_ok=True)
    (sortie / f"{source.stem}.mid").write_bytes(donnees)
    (sortie / f"{source.stem}.txt").write_text(f"{esquisse['titre']}, {esquisse['tempo']} à la noire\n\n{tab}", encoding="utf-8")
    print(sortie / f"{source.stem}.mid", "et", f"{source.stem}.txt")
