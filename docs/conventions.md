# Conventions projet Godot (lues par les agents sur un jeu Godot)

Pour un jeu web, voir docs/conventions-web.md.

**Jeu existant : ses propres conventions priment.** Ce fichier ne sert que là où le jeu ne dit rien.

## Projet
- Moteur : Godot 4.x, langage principal GDScript 4 typé.
- 2D et 3D. C# seulement pour un jeu sans version web.
- Dépôt Git, LFS recommandé pour les assets binaires (.glb, .ogg, .wav, .png > 256px).

## Arborescence
```
scenes/       scènes .tscn (une scène par feature quand possible)
scripts/      scripts .gd, même arborescence que scenes/
assets/       3D (glTF), audio (.ogg musique, .wav SFX courts), textures
autoload/     singletons (Game, SaveManager, AudioManager, EventBus)
tests/        tests gdUnit4
docs/         GDD, conventions, journal des décisions
```

## Code
- snake_case pour fichiers, PascalCase pour classes, typage systématique (-> void, : int).
- Communication par signaux via un autoload EventBus, pas de get_node() en dur dans les scènes.
- gdformat avant chaque commit.
- Audio : tout son passe par AudioManager et les bus (Music, SFX, Ambience). Jamais d'AudioStreamPlayer libre.
  Boucles contrôlées avant import (docs/methode-musique-son.md, partie 6).
- 3D : import glTF, collisions dans une couche dédiée, LOD au-delà de 500 polygones.

## Journal des décisions
Toute décision d'architecture est ajoutée à docs/decisions.md (date, décision, raison).
