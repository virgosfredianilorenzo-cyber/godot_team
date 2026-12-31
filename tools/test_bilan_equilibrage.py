"""Tests du bilan d'équilibrage. Usage : python3 tools/test_bilan_equilibrage.py"""
import random
import tempfile
import unittest
from pathlib import Path

import bilan_equilibrage as b


def ligne(graine, partie, option, reussite, place="", mesure=None, variante="base"):
    return dict(variante=variante, graine=str(graine), partie=str(partie), option=option,
                reussite=reussite, place=place, mesure=mesure, profil="tous")


class Bilan(unittest.TestCase):
    def test_wilson_valeur_connue(self):
        bas, haut = b.wilson(0.5, 100)
        self.assertAlmostEqual(bas, 0.404, 3)
        self.assertAlmostEqual(haut, 0.596, 3)

    def test_student_valeur_connue(self):
        m, (bas, haut) = b.intervalle([1, 2, 3, 4, 5])
        self.assertEqual(m, 3)
        self.assertAlmostEqual(haut - m, 1.963, 3)

    def test_repeter_une_graine_ne_rend_pas_plus_sur(self):
        court = [ligne(g, 0, "A", g % 2) for g in range(10)]
        long = [ligne(g, p, "A", g % 2) for g in range(10) for p in range(50)]
        largeur = lambda ls: b.taux(ls)[1][1] - b.taux(ls)[1][0]
        self.assertGreater(largeur(long), 0.9 * largeur(court))

    def test_toujours_gagner_reste_incertain(self):
        _, (bas, haut) = b.taux([ligne(g, 0, "A", 1) for g in range(8)])
        self.assertLess(bas, 0.7)
        self.assertGreater(haut, 0.999)

    def test_verdicts(self):
        cible = (0.4, 0.6)
        self.assertEqual(b.verdict((0.45, 0.55), cible), "dans la cible")
        self.assertEqual(b.verdict((0.1, 0.3), cible), "sous la cible")
        self.assertEqual(b.verdict((0.7, 0.9), cible), "au-dessus de la cible")
        self.assertEqual(b.verdict((0.3, 0.5), cible), "pas net")

    def test_place_et_miroirs(self):
        ls = [ligne(1, 1, "A", 1, "premier"), ligne(1, 1, "B", 0, "second"),
              ligne(1, 2, "A", 1, "premier"), ligne(1, 2, "A", 0, "second")]
        texte = b.bilan(ls)
        self.assertIn("A n'a pas joué autant à chaque place", texte)
        self.assertIn("1 parties entre options identiques", texte)

    def test_ecart_apparie(self):
        ls = [ligne(g, 0, "A", 1, mesure=g * 10 + d, variante=v)
              for g in range(12) for v, d in (("base", 0), ("essai", 2 + g % 2))]
        self.assertIn("mesure +2.50 [+2.17 à +2.83]", b.bilan(ls, reference="base"))

    def test_couverture_proche_de_95(self):
        alea, dedans = random.Random(1), 0
        for _ in range(400):
            ls = []
            for g in range(20):
                p = alea.choice((0.3, 0.7))
                ls += [ligne(g, i, "A", int(alea.random() < p)) for i in range(6)]
            bas, haut = b.taux(ls)[1]
            dedans += bas <= 0.5 <= haut
        self.assertGreater(dedans / 400, 0.92)

    def test_fichier_incorrect(self):
        with tempfile.TemporaryDirectory() as d:
            f = Path(d) / "r.csv"
            f.write_text("variante,graine,partie,option\n")
            with self.assertRaisesRegex(ValueError, "reussite"):
                b.lire(f)
            f.write_text("variante,graine,partie,option,reussite\nbase,1,1,A,oui\n")
            with self.assertRaisesRegex(ValueError, "ligne 2"):
                b.lire(f)


if __name__ == "__main__":
    unittest.main()
