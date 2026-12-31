# Rôles et tâches de l'équipe (référence métier)

Tâches détaillées de chaque agent : docs/taches-par-role.md.

## Rôles

- **Game Director / Lead Dev** : vision, scope, roadmap, arbitrages, validation des livrables.
  *Décision : porté par Lorenzo seul.*
- **Game Designer** : intention, boucle de jeu, règles, progression, GDD (docs/methode-conception.md).
  *Décision : co-création, Lorenzo et l'agent proposent, Lorenzo valide.*
- **Ingénieur concepteur pédagogique** : objectifs, alignement, feedback, débrief, évaluation (même méthode, partie 3).
  *Décision : même co-création ; rôle activé pour les jeux pédagogiques.*
- **Auteur narratif / Scénariste** : univers, personnages, scénarios, dialogues, embranchements (docs/methode-narration.md).
  *Décision : co-création, Lorenzo valide l'univers, le ton, les personnages et la fin.*
- **Équilibrage** : parties simulées, difficulté, économie, valeurs proposées à validation (docs/methode-equilibrage.md).
- **Gameplay Programmer** : architecture Godot, systèmes de jeu, optimisation, CI.
  *Décision : GDScript + C# (C# notamment pour MeltySynth et le code managé). GDScript par défaut ;
  C# réservé aux jeux sans version web.*
- **Développeur jeu web** : jeux HTML/JavaScript, moteur de règles, écrans.
  *Décision : Godot ou web, choisi jeu par jeu.*
- **Blender Artist (3D & 2D)** : modélisation, sculpt, retopo, UV, PBR, rigging, animation,
  Grease Pencil pour la 2D, scripts bpy. *Décision : style visuel choisi jeu par jeu,
  le pipeline doit rester agnostique (glTF).*
- **Compositeur** : musique composée sur mesure dans Reaper (docs/methode-musique-son.md).
  *Décision : Lorenzo compose, agent-composition l'assiste.*
- **Sound Designer**, réparti entre trois agents :
  - agent-audio-procedural crée les bruitages (enregistrement, synthèse, banques libres) ;
  - agent-audio-import contrôle les fichiers et les met en place (formats, bus, spatialisation 3D, licences) ;
  - agent-audio-reactive relie les règles du jeu aux sons et aux variations de la musique.
- **UX/UI Designer** : design system, maquettes (Penpot), HUD, menus, icônes (Krita/Inkscape),
  intégration Control/Theme dans Godot. *Décision : exigence élevée - labels, contraste,
  tailles, remapping, sous-titres, réglages fins.*
- **Level Designer** : greyboxing 2D et 3D, pacing, placement, triggers.
  *Décision : répartition greybox / art final décidée niveau par niveau.*
- **QA / Playtester** : plans de test, rapports de bugs reproductibles, suivi des tickets.
  *Décision : tests manuels ET automatisés (gdUnit, CI).*
- **Relecteur de code** : conformité, lisibilité, sécurité, verdict GO / NO-GO.
- **Expérience joueur** : compréhension et divertissement, deux avis distincts ; textes relus contre les règles.
  *Décision : séparé de la relecture du code.*
- **Publication** : Linux, Windows, web, Android, paquet LMS (SCORM ou xAPI en option).
- **Traducteur / Localisation** : traduction FR -> EN + ES des textes du jeu (CSV/PO Godot)
  ET de la documentation (GDD, prompts d'agents, tickets). Glossaire terminologique,
  gestion des clés, relecture contextuelle en jeu, contraintes de longueur et de pluriels.

## Notes

- Tous types de jeux, 2D et 3D. Moteur et plateformes sont fixés par la fiche de chaque jeu
  (docs/fiche-projet.md).
- Dans une très petite équipe, ces rôles sont portés par les mêmes personnes ou par les agents.

## Écosystème d'agents

Un agent = un fichier de prompt système + le protocole JSON de docs/protocole.md.
Le repo Git est la source de vérité ; un vérificateur non-LLM valide chaque livrable.
