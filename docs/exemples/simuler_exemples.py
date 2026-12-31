"""Simule les deux jeux de docs/exemples/conception.md et écrit le CSV lu par tools/bilan_equilibrage.py.

Usage : python3 docs/exemples/simuler_exemples.py boite|solo [graines] > resultats.csv
Ici les règles vivent dans ce script, faute de jeu : dans un vrai projet, appeler le moteur du jeu.
"""
import csv
import random
import sys

# Boîte de réception (pédagogique) : une variante = les valeurs à équilibrer.
BOITE = {
    "base": dict(messages=12, pieges=4, trompeurs=2, temps=24),
    "ambigu": dict(messages=12, pieges=4, trompeurs=4, temps=28),
}
VERIFIER, TRAITER, SIGNALER = 3, 1, 1
INCIDENTS_MAX, SIGNALEMENTS_MAX = 1, 1


def journee(v, profil, alea):
    """R1 à R5. Renvoie (réussite, temps restant)."""
    # (piégé, porte un indice de doute)
    pile = ([(True, True)] * v["pieges"] + [(False, True)] * v["trompeurs"]
            + [(False, False)] * (v["messages"] - v["pieges"] - v["trompeurs"]))
    alea.shuffle(pile)
    temps, incidents, abus = v["temps"], 0, 0
    for piege, indice in pile:
        vu = indice and alea.random() < 0.9  # même un joueur attentif manque un indice sur dix
        action = {
            "attentif": "verifier" if vu else "traiter",
            "presse": "traiter",
            "mefiant": "verifier",
            "raccourci": "signaler" if vu else "traiter",
            "hasard": alea.choice(("traiter", "verifier", "signaler")),
        }[profil]
        temps -= {"verifier": VERIFIER, "traiter": TRAITER, "signaler": SIGNALER}[action]
        incidents += action == "traiter" and piege
        abus += action == "signaler" and not piege
    return temps >= 0 and incidents <= INCIDENTS_MAX and abus <= SIGNALEMENTS_MAX, temps


# Le solo (ludique) : on prolonge son solo ou on s'arrête à temps.
SOLO = {"base": dict(but=60, reprise=False), "reprise": dict(but=60, reprise=True)}
SEUILS = {"prudent": 8, "mesure": 18, "audacieux": 32}


def duel(v, joueurs, alea):
    """R1 à R4. Renvoie les deux scores."""
    scores, perdu = [0, 0], 0
    for tour in range(400):
        j = tour % 2
        solo = 0
        while solo < min(SEUILS[joueurs[j]], v["but"] - scores[j]):
            note = alea.randint(1, 6)
            if note == 1:
                perdu, solo = solo, None
                break
            solo += note
        if solo is None:
            continue
        scores[j] += solo + (perdu if v["reprise"] else 0)
        perdu = 0
        if scores[j] >= v["but"]:
            break
    return scores


def main():
    jeu, graines = sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 200
    s = csv.writer(sys.stdout, lineterminator="\n")
    s.writerow("variante graine partie profil option place reussite mesure".split())
    if jeu == "boite":
        for nom, v in BOITE.items():
            for g in range(graines):
                for profil in ("attentif", "presse", "mefiant", "raccourci", "hasard"):
                    ok, temps = journee(v, profil, random.Random(g))
                    s.writerow([nom, g, profil, "tous", profil, "", int(ok), temps])
    elif jeu == "solo":
        noms = list(SEUILS)
        for nom, v in SOLO.items():
            for g in range(graines):
                for a, b in [(a, b) for a in noms for b in noms if a != b]:
                    x, y = duel(v, (a, b), random.Random(g))
                    for option, place, e in ((a, "premier", x - y), (b, "second", y - x)):
                        s.writerow([nom, g, f"{a}-{b}", "tous", option, place, int(e > 0), e])
    else:
        sys.exit("jeu inconnu : boite ou solo")


if __name__ == "__main__":
    main()
