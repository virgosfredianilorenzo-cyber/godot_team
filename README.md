# godot_team

**Équipe d'agents pour concevoir, développer et publier des jeux ludiques ou pédagogiques, en 2D ou en 3D, avec Godot ou pour le web.**

## De quoi s'agit-il ?

Ce dépôt contient un **système multi-agents** conçu pour assister (ou simuler) une petite équipe
de développement de jeu vidéo : game design, pédagogie, narration, gameplay, 3D, sound design,
level design, équilibrage, QA et publication.
Chaque tâche métier est couverte par un **agent** défini ici comme un simple **contrat textuel** :
un prompt système + un protocole d'échange en JSON. Un **orchestrateur** découpe les demandes,
route les sous-tâches vers les bons agents et fait valider chaque livrable par une CI non-LLM.

## Démarrer un nouveau jeu

1. **Fiche projet** : l'orchestrateur la remplit avec Lorenzo (idée, public, univers, style, son, moteur, plateformes).
2. **Conception** : règles, pédagogie si besoin, histoire s'il y en a une, validées ensemble.
3. **Mise en place** : projet Godot ou web, selon la fiche.
4. **Prototype** : la boucle de jeu, jouable et jugée avant toute production.
5. **Étapes** : partie complète, contenu complet, version prête à diffuser.

Traduction FR -> EN/ES prise en charge par agent-traduction (jeu + documentation).
Le pipeline créatif est open source, à l'exception de Reaper, choisi pour la musique : Blender, Krita, Inkscape, Penpot, Audacity,
et une stack audio libre (sfizz, TinySoundFont, SoLoud, miniaudio, Pure Data/hvcc, Faust).

### Pourquoi cette architecture ?

- **Indépendance vis-à-vis du modèle** : les agents sont des fichiers de prompt et un protocole
  JSON, pas du code lié à un framework. Ils fonctionnent avec Vibe, Claude, Gemini, GPT ou tout
  autre LLM : changer de modèle revient à changer un adaptateur, pas le système.
- **Le repo Git est la source de vérité** : les agents lisent et écrivent des fichiers réels
  (scènes Godot, scripts .gd, assets, docs). La mémoire du projet vit ici, pas dans un chat.
  Elle survit donc au changement de modèle.
- **Le modèle peut se tromper, la CI non** : chaque livrable passe un vérificateur mécanique
  (Godot, gdformat et gdUnit, ou Node pour le web) avant d'être accepté.
- **Co-création** : pour le game design, la pédagogie, la narration et la musique, Lorenzo et les agents
  proposent ; seul Lorenzo valide.
- **Humain dans la boucle** : l'orchestrateur résume les changements et demande validation
  avant merge sur les branches sensibles (gameplay, audio).

## Contenu du dépôt

```
docs/
  roles.md            Rôles et tâches de l'équipe (référence métier)
  taches-par-role.md  Tâches détaillées des 22 agents (généré depuis agents/)
  protocole.md        Protocole d'échange orchestrateur <-> agent (JSON)
  fiche-projet.md     Seul document de démarrage, à remplir pour chaque jeu
  conventions.md      Conventions des jeux Godot
  conventions-web.md  Conventions des jeux web
  methode-conception.md   D'une idée ou d'un objectif d'apprentissage à des règles jouables
  methode-narration.md    Écrire une histoire et des dialogues qui respectent les règles
  modele-narration.md     Modèle de la bible et du tableau des textes
  methode-musique-son.md  Composer avec Lorenzo, boucler, varier, exporter, mettre dans le jeu
  modele-son.md       Modèle du plan de la musique et du son d'un jeu
  modele-gdd.md       Modèle du document de conception d'un jeu
  modele-pedagogie.md Modèle de la conception pédagogique d'un jeu
  exemples/           Trois essais de conception avec leur simulation, couches musicales Godot et web
  methode-equilibrage.md  Mesurer et régler l'équilibre de tout type de jeu
  decisions.md        Décisions sur l'équipe
  outillage-open-source.md   Stack open source par métier (licences incluses)
agents/
  agent-game-design.md        Boucle de jeu, règles, GDD (co-création)
  agent-pedagogie.md          Objectifs, feedback, débrief, évaluation (co-création)
  agent-narration.md          Univers, scénarios, dialogues
  agent-equilibrage.md        Difficulté mesurée par parties simulées
  agent-architecture.md
  agent-gameplay-system.md    Systèmes de jeu Godot
  agent-jeu-web.md            Jeux HTML/JavaScript
  agent-bugfix.md
  agent-asset-3d-import.md
  agent-shader.md
  agent-composition.md        Aide à la composition (Lorenzo compose)
  agent-audio-procedural.md   Bruitages (enregistrement, synthèse open source, banques libres)
  agent-audio-import.md       Contrôle et mise en place des fichiers son
  agent-audio-reactive.md     Déclenchements et variations de la musique
  agent-level-greybox.md      Niveaux provisoires 2D et 3D
  agent-ux-ui.md              UX/UI et 2D (Penpot, Krita, Inkscape)
  agent-blender-2d3d.md       Pipeline Blender 3D et 2D (Grease Pencil, scripts bpy)
  agent-qa-report.md
  agent-traduction.md         Localisation FR -> EN/ES du jeu et de la doc
  agent-reviewer.md           Relecture du code
  agent-experience-joueur.md  Compréhension et divertissement
  agent-publication.md        Linux, Windows, web, Android, SCORM/xAPI
orchestrator/
  ORCHESTRATOR.md     Prompt système de l'orchestrateur (routing, décomposition, validation)
  adapters.md         Adaptateurs minces par modèle (Vibe, Claude, Gemini, GPT)
tools/
  bilan_equilibrage.py  Bilan des parties simulées ou jouées (avec ses tests)
  esquisse_midi.py    Tablature et MIDI à partir d'une même esquisse
  verifier_boucles.py Contrôle des boucles exportées (tests : test_musique.py)
  generer_taches.py   Régénère taches-par-role.md
validators/
  run_checks.md       Vérifications mécaniques à brancher en CI
CLAUDE.md             Point d'entrée pour Claude Code
.claude/agents        Lien vers agents/
```

## Démarrage rapide

1. Lire docs/roles.md et docs/protocole.md.
2. Ouvrir l'orchestrateur (orchestrator/ORCHESTRATOR.md) dans votre assistant IA (Vibe,
   Claude Code, etc.) et lui donner le dossier du projet Godot comme contexte.
3. Donner une demande en langage naturel : l'orchestrateur la décompose, appelle les agents
   et applique les vérifications.
4. Chaque agent se charge dans une nouvelle conversation/instance avec son prompt système
   et les fichiers de contexte indiqués par l'orchestrateur.

### Avec Claude Code

Depuis ce dossier, ouvrir Claude Code en lui donnant accès au dossier du jeu :

```bash
claude --add-dir ../mon-jeu
```

Puis décrire le jeu voulu : l'orchestrateur commence par la fiche projet.

## Roadmap

- [x] Définition des rôles et du protocole
- [x] Prompts système des 22 agents
- [x] Orchestrateur (version prompt)
- [ ] Script d'orchestrateur automatique (appels API)
- [ ] CI complète (godot --headless, gdformat, gdunit)
