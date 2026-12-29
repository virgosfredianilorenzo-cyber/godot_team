# Équipe Godot : rôles et écosystème d'agents

*(document de référence métier de l'écosystème godot_team)*

## 1. Rôles de l'équipe

- **Game Director / Lead Dev** : vision, scope, roadmap, arbitrages, validation des livrables.
- **Gameplay Programmer** : architecture Godot, systèmes de jeu, optimisation, CI.
- **3D Artist** : modélisation, texturing PBR, rigging/animation, intégration moteur, shaders.
- **Sound Designer** : banques de sons, foley, musique adaptative, bus audio, spatialisation 3D.
- **Level Designer** : greyboxing, pacing, placement, triggers.
- **QA / Playtester** : plans de test, rapports de bugs reproductibles, suivi des tickets.

## 2. Écosystème d'agents

Un agent = un fichier de prompt système + liste d'outils + format de sortie JSON strict.
Le repo Git est la source de vérité. Un vérificateur non-LLM valide chaque livrable.
