"""Tests des outils musique. Usage : python3 tools/test_musique.py"""
import contextlib
import io
import math
import tempfile
import unittest
import wave
from pathlib import Path

import esquisse_midi as e
import verifier_boucles as v

ESQUISSE = {"titre": "Essai", "tempo": 120, "grille": ["Em7"],
            "basse": ["E0 . . - | Ex - A5 D2 | - - E0 - | E3 . A0 -"],
            "batterie": {"ouverte": {"caisse": "x--- --x- X--- ---o"}},
            "clavier": {"rythme": "X... ---- ---- ----".splitlines(), "accords": {"Em7": ["G3", "D4"]}}}


class Esquisse(unittest.TestCase):
    def test_basse_hauteurs_et_durees(self):
        notes = e.couches(ESQUISSE, 16)["basse"][2]
        self.assertEqual([(d, l, h) for d, l, h, _ in notes],
                         [(0, 3, 28), (4, 1, 28), (6, 1, 38), (7, 1, 40), (10, 1, 28), (12, 2, 31), (14, 1, 33)])

    def test_accord(self):
        self.assertEqual([n[:3] for n in e.couches(ESQUISSE, 16)["clavier"][2]], [(0, 4, 55), (0, 4, 62)])
        self.assertEqual((e.hauteur("C4"), e.hauteur("Bb3"), e.hauteur("F#4")), (60, 58, 66))

    def test_tablature_alignee(self):
        lignes = e.tablature(ESQUISSE, 16).splitlines()[2:]
        self.assertEqual(len({len(x) for x in lignes}), 1)
        self.assertTrue(lignes[3].startswith("E|0"))

    def test_midi_structure(self):
        m = e.midi(ESQUISSE)
        self.assertEqual(m[:4], b"MThd")
        self.assertEqual(m.count(b"MTrk"), 4)
        self.assertEqual(m.count(b"\xff\x2f\x00"), 4)

    def test_erreurs_lisibles(self):
        for basse in (["E0 ."], [". " * 16], ["H3 " + "- " * 15], ["E99 " + "- " * 15]):
            with self.assertRaises(ValueError):
                e.midi({**ESQUISSE, "basse": basse})


class Boucles(unittest.TestCase):
    def ecrire(self, nom, trames, valeur, octets=2):
        chemin = str(Path(self.dossier.name) / nom)
        with wave.open(chemin, "wb") as w:
            w.setnchannels(2), w.setsampwidth(octets), w.setframerate(48000)
            w.writeframes(b"".join(int(valeur(i) * (2 ** (8 * octets - 1) - 1)).to_bytes(octets, "little", signed=True) * 2 for i in range(trames)))
        return chemin

    def setUp(self):
        self.dossier = tempfile.TemporaryDirectory()
        self.addCleanup(self.dossier.cleanup)

    def lancer(self, *fichiers):
        sortie = io.StringIO()
        with contextlib.redirect_stdout(sortie):
            code = v.main(["--tempo", "120", "--mesures", "1", *fichiers])
        return code, sortie.getvalue()

    def test_boucle_propre_16_et_24_bits(self):
        son = lambda i: 0.5 * math.sin(2 * math.pi * 100 * i / 48000)  # 2 s, 200 périodes entières
        self.assertEqual(self.lancer(self.ecrire("a.wav", 96000, son), self.ecrire("b.wav", 96000, son, 3))[0], 0)

    def test_queue_oubliee(self):
        code, texte = self.lancer(self.ecrire("a.wav", 98000, lambda i: 0.1 * math.sin(i / 50)))
        self.assertEqual(code, 1)
        self.assertIn("durée", texte)

    def test_claquement(self):
        code, texte = self.lancer(self.ecrire("a.wav", 96000, lambda i: 0.5 * math.sin(2 * math.pi * 100.125 * i / 48000)))
        self.assertEqual(code, 1)
        self.assertIn("raccord", texte)

    def test_couches_inegales(self):
        son = lambda i: 0.1 * math.sin(i / 50)
        self.assertIn("longueurs différentes", self.lancer(self.ecrire("a.wav", 96000, son), self.ecrire("b.wav", 96010, son))[1])

    def test_saturation_et_silence(self):
        self.assertIn("saturation", self.lancer(self.ecrire("a.wav", 96000, lambda i: 1))[1])
        self.assertIn("silencieuse", self.lancer(self.ecrire("a.wav", 96000, lambda i: 0))[1])

    def test_fichier_illisible(self):
        faux = Path(self.dossier.name) / "faux.wav"
        faux.write_text("rien")
        self.assertEqual(self.lancer(str(faux))[0], 1)


if __name__ == "__main__":
    unittest.main()
