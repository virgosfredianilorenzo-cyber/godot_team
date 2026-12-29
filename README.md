# godot_team

**Écosystème d'agents métiers pour le développement d'un jeu vidéo avec le moteur Godot.**

## De quoi s'agit-il ?

Ce dépôt contient un **système multi-agents** conçu pour assister (ou simuler) une petite équipe
de développement de jeu vidéo : gameplay, 3D, sound design, level design et QA.
Chaque tâche métier est couverte par un **agent** défini ici comme un simple **contrat textuel** :
un prompt système + un protocole d'échange en JSON. Un **orchestrateur** découpe les demandes,
route les sous-tâches vers les bons agents et fait valider chaque livrable par une CI non-LLM.
Traduction FR -> EN/ES prise en charge par agent-traduction (jeu + documentation).
Le pipeline créatif est 100 % open source : Blender, Krita, Inkscape, Penpot, Audacity,
et une stack audio libre (sfizz, TinySoundFont, SoLoud, miniaudio, Pure Data/hvcc, Faust).

### Pourquoi cette architecture ?

- **Indépendance vis-à-vis du modèle** : les agents sont des fichiers de prompt et un protocole
  JSON, pas du code lié à un framework. Ils fonctionnent avec Vibe, Claude, Gemini, GPT ou tout
  autre LLM : changer de modèle revient à changer un adaptateur, pas le système.
- **Le repo Git est la source de vérité** : les agents lisent et écrivent des fichiers réels
  (scènes Godot, scripts .gd, assets, docs). La mémoire du projet vit ici, pas dans un chat.
  Elle survit donc au changement de modèle.
- **Le modèle peut se tromper, la CI non** : chaque livrable passe un vérificateur mécanique
  (godot --headless --check-only, gdformat, gdunit) avant d'être accepté.
- **Humain dans la boucle** : l'orchestrateur résume les changements et demande validation
  avant merge sur les branches sensibles (gameplay, audio).

## Contenu du dépôt

```
docs/
  roles.md            Rôles et tâches de l'équipe (référence métier)
  protocole.md        Protocole d'échange orchestrateur <-> agent (JSON)
  conventions.md      Conventions de code et de projet Godot lues par tous les agents
  outillage-open-source.md   Stack open source par métier (licences incluses)
agents/
  agent-architecture.md
  agent-gameplay-system.md
  agent-bugfix.md
  agent-asset-3d-import.md
  agent-shader.md
  agent-audio-import.md
  agent-audio-reactive.md
  agent-audio-procedural.md   Synthèse open source (sfizz, TinySoundFont, hvcc, Faust, SoLoud...)
  agent-level-greybox.md
  agent-ux-ui.md              UX/UI et 2D (Penpot, Krita, Inkscape)
  agent-blender-2d3d.md       Pipeline Blender 3D et 2D (Grease Pencil, scripts bpy)
  agent-qa-report.md
  agent-traduction.md         Localisation FR -> EN/ES du jeu et de la doc
  agent-reviewer.md
orchestrator/
  ORCHESTRATOR.md     Prompt système de l'orchestrateur (routing, décomposition, validation)
  adapters.md         Adaptateurs minces par modèle (Vibe, Claude, Gemini, GPT)
validators/
  run_checks.md       Vérifications mécaniques à brancher en CI
.gitignore            Godot
```

## Démarrage rapide

1. Lire docs/roles.md et docs/protocole.md.
2. Ouvrir l'orchestrateur (orchestrator/ORCHESTRATOR.md) dans votre assistant IA (Vibe,
   Claude Code, etc.) et lui donner le dossier du projet Godot comme contexte.
3. Donner une demande en langage naturel : l'orchestrateur la décompose, appelle les agents
   et applique les vérifications.
4. Chaque agent se charge dans une nouvelle conversation/instance avec son prompt système
   et les fichiers de contexte indiqués par l'orchestrateur.

## Roadmap

- [x] Définition des rôles et du protocole
- [x] Prompts système des 10 agents
- [x] Orchestrateur (version prompt)
- [ ] Script d'orchestrateur automatique (appels API)
- [ ] CI complète (godot --headless, gdformat, gdunit)
