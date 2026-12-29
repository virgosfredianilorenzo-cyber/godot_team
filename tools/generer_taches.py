"""Génère docs/taches-par-role.md à partir des fichiers agents/. Usage : python3 tools/generer_taches.py"""
from pathlib import Path
import re

RACINE = Path(__file__).resolve().parent.parent
METIERS = {
    "Conception": ["game-design", "pedagogie", "narration", "equilibrage"],
    "Développement": ["architecture", "gameplay-system", "jeu-web", "bugfix"],
    "Niveaux et visuels": ["level-greybox", "ux-ui", "blender-2d3d", "asset-3d-import", "shader"],
    "Musique et son": ["composition", "audio-procedural", "audio-import", "audio-reactive"],
    "Qualité": ["qa-report", "reviewer", "experience-joueur"],
    "Diffusion": ["traduction", "publication"],
}


def section(texte, titre):
    trouve = re.search(rf"^## {re.escape(titre)}\n(.*?)(?=\n## |\Z)", texte, re.M | re.S)
    if not trouve:
        raise SystemExit(f"Section manquante : {titre}")
    return trouve.group(1).strip()


prevus = {nom for noms in METIERS.values() for nom in noms}
presents = {f.stem.removeprefix("agent-") for f in (RACINE / "agents").glob("agent-*.md")}
if prevus != presents:
    raise SystemExit(f"Agents à classer ou à retirer de METIERS : {sorted(prevus ^ presents)}")

lignes = ["# Tâches par rôle", "", "Fichier généré : modifier agents/ puis lancer `python3 tools/generer_taches.py`.", ""]
for metier, noms in METIERS.items():
    lignes += [f"## {metier}", ""]
    for nom in noms:
        texte = (RACINE / "agents" / f"agent-{nom}.md").read_text(encoding="utf-8")
        titre = re.search(r"^# Agent (.+)$", texte, re.M).group(1)
        livre = re.sub(r"^Réponse JSON avec ", "", " ".join(section(texte, "Sortie").split()))
        livre = re.sub(r"^(proposals.*? ou )?deliverables = ", "", livre)
        lignes += [f"### {titre}", "", section(texte, "Tâches"), "",
                   f"- **Livre** : {livre}",
                   f"- **Passe la main à** : {section(texte, 'Passe la main à')}",
                   f"- **Lorenzo décide** : {section(texte, 'Lorenzo décide')}", ""]
(RACINE / "docs" / "taches-par-role.md").write_text("\n".join(lignes).rstrip() + "\n", encoding="utf-8")
