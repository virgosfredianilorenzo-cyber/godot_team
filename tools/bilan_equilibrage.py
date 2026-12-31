"""Bilan d'équilibrage : résume des parties simulées ou jouées. Python seul, sans bibliothèque.

Usage : python3 tools/bilan_equilibrage.py resultats.csv [--cible 40-60] [--reference base]

Une ligne par option évaluée et par partie :
  obligatoires  variante, graine, partie, option, reussite (0 ou 1)
  facultatives  profil, place (premier, second...), mesure (nombre : écart de score, durée...)
« option » est ce que l'on compare : camp, arme, niveau, question. Le format est expliqué dans
docs/methode-equilibrage.md. Les intervalles sont à 95 % et comptent les graines, pas les parties :
des parties jouées sur la même graine se ressemblent et n'apportent pas autant d'information.
"""
import argparse
import csv
import math
import sys
from collections import defaultdict
from statistics import mean, stdev

# Loi de Student, 95 % bilatéral, 1 à 30 degrés de liberté.
T95 = [12.706, 4.303, 3.182, 2.776, 2.571, 2.447, 2.365, 2.306, 2.262, 2.228,
       2.201, 2.179, 2.160, 2.145, 2.131, 2.120, 2.110, 2.101, 2.093, 2.086,
       2.080, 2.074, 2.069, 2.064, 2.060, 2.056, 2.052, 2.048, 2.045, 2.042]
PEU_DE_GRAINES = 10


def lire(chemin):
    with open(chemin, newline="", encoding="utf-8-sig") as f:
        lecteur = csv.DictReader(f)
        manque = {"variante", "graine", "partie", "option", "reussite"} - set(lecteur.fieldnames or [])
        if manque:
            raise ValueError(f"colonnes manquantes : {', '.join(sorted(manque))}")
        lignes = []
        for n, l in enumerate(lecteur, 2):
            if l["reussite"] not in ("0", "1"):
                raise ValueError(f"ligne {n} : reussite doit valoir 0 ou 1")
            l["reussite"] = int(l["reussite"])
            texte = (l.get("mesure") or "").strip()
            try:
                l["mesure"] = float(texte) if texte else None
            except ValueError:
                raise ValueError(f"ligne {n} : mesure doit être un nombre (point décimal)") from None
            if l["mesure"] is not None and not math.isfinite(l["mesure"]):
                raise ValueError(f"ligne {n} : mesure doit être un nombre fini")
            l["profil"] = l.get("profil") or "tous"
            l["place"] = l.get("place") or ""
            lignes.append(l)
    if not lignes:
        raise ValueError("aucune partie")
    return lignes


def par_graine(lignes, champ):
    """Moyenne du champ pour chaque graine."""
    groupes = defaultdict(list)
    for l in lignes:
        if l[champ] is not None:
            groupes[l["graine"]].append(l[champ])
    return {g: mean(v) for g, v in groupes.items()}


def intervalle(valeurs):
    """Moyenne et intervalle de Student ; None si l'incertitude n'est pas calculable."""
    m, n = mean(valeurs), len(valeurs)
    if n < 2 or max(valeurs) == min(valeurs):
        return m, None
    t = T95[n - 2] if n <= 31 else 1.96 + 2.4 / (n - 1)
    e = t * stdev(valeurs) / math.sqrt(n)
    return m, (m - e, m + e)


def wilson(taux, n):
    z2 = 1.96 ** 2
    centre = (taux + z2 / (2 * n)) / (1 + z2 / n)
    demi = 1.96 * math.sqrt(taux * (1 - taux) / n + z2 / (4 * n * n)) / (1 + z2 / n)
    return max(0.0, centre - demi), min(1.0, centre + demi)


def taux(lignes):
    """Moyenne des graines et intervalle. Wilson si une partie par graine ou si toutes se valent."""
    graines = par_graine(lignes, "reussite")
    m, ic = intervalle(list(graines.values()))
    if ic is None or len(lignes) == len(graines):
        return m, wilson(m, len(graines))
    return m, (max(0.0, ic[0]), min(1.0, ic[1]))


def verdict(ic, cible):
    if ic[0] >= cible[0] and ic[1] <= cible[1]:
        return "dans la cible"
    if ic[1] < cible[0]:
        return "sous la cible"
    if ic[0] > cible[1]:
        return "au-dessus de la cible"
    return "pas net"


def pct(m, ic):
    return f"{100 * m:.0f} % [{100 * ic[0]:.0f} à {100 * ic[1]:.0f}]"


def nombre(m, ic):
    return f"{m:+.2f} " + (f"[{ic[0]:+.2f} à {ic[1]:+.2f}]" if ic else "[incertitude non calculable]")


def separer_miroirs(lignes):
    """Met à part les parties où tous les participants ont la même option."""
    parties = defaultdict(list)
    for l in lignes:
        parties[l["profil"], l["graine"], l["partie"]].append(l)
    normales, miroirs = [], []
    for p in parties.values():
        (miroirs if len(p) > 1 and len({l["option"] for l in p}) == 1 else normales).extend(p)
    return normales, miroirs


def bilan(lignes, cible=None, reference=None):
    sortie = []
    groupes = defaultdict(list)
    for l in lignes:
        groupes[l["profil"], l["variante"]].append(l)
    if reference and reference not in {v for _, v in groupes}:
        raise ValueError(f"variante de référence absente : {reference}")
    for (profil, variante), toutes in groupes.items():
        normales, miroirs = separer_miroirs(toutes)
        graines = {l["graine"] for l in toutes}
        parties = {(l["graine"], l["partie"]) for l in toutes}
        sortie.append(f"\n## Variante {variante}, profil {profil} : {len(parties)} parties, {len(graines)} graines")
        if len(graines) < PEU_DE_GRAINES:
            sortie.append(f"  Attention : moins de {PEU_DE_GRAINES} graines, à lire comme une piste.")
        options = defaultdict(list)
        for l in normales:
            options[l["option"]].append(l)
        for nom, ls in sorted(options.items(), key=lambda o: -taux(o[1])[0]):
            m, ic = taux(ls)
            texte = f"  {nom} : réussite {pct(m, ic)}, {len(ls)} lignes"
            mesures = par_graine(ls, "mesure")
            if mesures:
                texte += f", mesure {nombre(*intervalle(list(mesures.values())))}"
            if cible:
                texte += f" -> {verdict(ic, cible)}"
            sortie.append(texte)
            compte = defaultdict(int)
            for l in ls:
                compte[l["place"]] += 1
            places = {l["place"] for l in normales}
            if len(places) > 1 and len({compte[p] for p in places}) > 1:
                sortie.append(f"    Attention : {nom} n'a pas joué autant à chaque place, comparaison faussée.")
        places = defaultdict(list)
        for l in toutes:
            places[l["place"]].append(l)
        if len(places) > 1:
            sortie.append("  Effet de la place : " + " ; ".join(
                f"{p or 'non notée'} {pct(*taux(ls))}" for p, ls in sorted(places.items())))
        if miroirs:
            sortie.append(f"  {len({(l['graine'], l['partie']) for l in miroirs})} parties entre options "
                          "identiques, comptées seulement pour la place.")
        base = groupes.get((profil, reference))
        if reference and variante != reference and base:
            sortie.append(f"  Écart avec {reference}, sur les graines communes :")
            avant_options = defaultdict(list)
            for l in separer_miroirs(base)[0]:
                avant_options[l["option"]].append(l)
            for nom, ls in options.items():
                morceaux = []
                for champ, libelle, echelle in (("reussite", "réussite (points)", 100), ("mesure", "mesure", 1)):
                    avant, apres = par_graine(avant_options[nom], champ), par_graine(ls, champ)
                    ecarts = [echelle * (apres[g] - avant[g]) for g in apres if g in avant]
                    if ecarts:
                        morceaux.append(f"{libelle} {nombre(*intervalle(ecarts))}")
                sortie.append(f"    {nom} : " + (", ".join(morceaux) or "aucune graine commune"))
    return "\n".join(sortie).lstrip("\n")


def lire_cible(texte):
    try:
        bas, haut = (float(x) / 100 for x in texte.split("-"))
    except ValueError:
        raise argparse.ArgumentTypeError("écrire la cible comme 40-60") from None
    if not 0 <= bas < haut <= 1:
        raise argparse.ArgumentTypeError("la cible va de 0 à 100, le plus petit d'abord")
    return bas, haut


if __name__ == "__main__":
    a = argparse.ArgumentParser(description="Bilan d'équilibrage")
    a.add_argument("csv")
    a.add_argument("--cible", type=lire_cible, help="taux de réussite visé, par exemple 40-60")
    a.add_argument("--reference", help="variante à laquelle comparer les autres")
    o = a.parse_args()
    try:
        print(bilan(lire(o.csv), o.cible, o.reference))
    except (OSError, ValueError) as e:
        sys.exit(f"Erreur : {e}")
