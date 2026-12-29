# Rôles et tâches de l'équipe (référence métier)

## Rôles

- **Game Director / Lead Dev** : vision, scope, roadmap, arbitrages, validation des livrables.
  *Décision : porté par Lorenzo seul.*
- **Gameplay Programmer** : architecture Godot, systèmes de jeu, optimisation, CI.
  *Décision : GDScript + C# (C# notamment pour MeltySynth et le code managé).*
- **Blender Artist (3D & 2D)** : modélisation, sculpt, retopo, UV, PBR, rigging, animation,
  Grease Pencil pour la 2D, scripts bpy. *Décision : style visuel choisi jeu par jeu,
  le pipeline doit rester agnostique (glTF).*
- **Sound Designer** : banques de sons, foley, bus audio, spatialisation 3D, post-production (Audacity).
  *Décision : musique composée sur mesure (Furnace / DAW libre).*
- **Agent Audio Procédural** : synthèse open source (sfizz, TinySoundFont, SoLoud, miniaudio,
  Pure Data/hvcc, Faust) intégrée via GDExtension.
- **UX/UI Designer** : design system, maquettes (Penpot), HUD, menus, icônes (Krita/Inkscape),
  intégration Control/Theme dans Godot. *Décision : exigence élevée - labels, contraste,
  tailles, remapping, sous-titres, réglages fins.*
- **Level Designer** : greyboxing, pacing, placement, triggers.
  *Décision : répartition greybox / art final décidée niveau par niveau.*
- **QA / Playtester** : plans de test, rapports de bugs reproductibles, suivi des tickets.
  *Décision : tests manuels ET automatisés (gdUnit, CI).*
- **Traducteur / Localisation** : traduction FR -> EN + ES des textes du jeu (CSV/PO Godot)
  ET de la documentation (GDD, prompts d'agents, tickets). Glossaire terminologique,
  gestion des clés, relecture contextuelle en jeu, contraintes de longueur et de pluriels.

## Notes

- Plateformes de sortie non tranchées (PC / mobile / web) : QA et CI restent génériques.
- Dans une très petite équipe, ces rôles sont portés par les mêmes personnes ou par les agents.

## Écosystème d'agents

Un agent = un fichier de prompt système + le protocole JSON de docs/protocole.md.
Le repo Git est la source de vérité ; un vérificateur non-LLM valide chaque livrable.
