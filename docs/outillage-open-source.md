# Outillage open source

Règle (décision de Lorenzo) : outils et bibliothèques libres ou open source, Godot et Blender en tête.
Seule exception acceptée : Reaper, un logiciel propriétaire choisi par Lorenzo pour composer et mixer.
Reaper sert à produire des fichiers audio ; le jeu ne doit jamais en dépendre pour être compilé ou lancé.
Toute autre exception demande l'accord explicite de Lorenzo et une ligne dans docs/decisions.md.

Chaque maillon de la chaîne a au moins une alternative open source viable.
Les agents doivent privilégier ces outils et citer la licence de tout outil ajouté.

## 2D / UI
- Krita (GPL) : sprites, textures, illustrations.
- Inkscape (GPL) : icônes vectorielles, logo, UI.
- Penpot (MPL) : maquettes et design system (alternative open source à Figma).
- GIMP (GPL) : retouche ponctuelle.

## 3D
- Blender (GPL) : modélisation, sculpt, retopo, UV, rigging, animation, Grease Pencil (2D), scripts bpy.
- Export glTF (.glb) vers Godot : format pivot officiel du pipeline.

## Audio - composition et mixage
- Reaper (propriétaire, exception acceptée) : composition, enregistrement, mixage, export des boucles et couches.
- Ardour (GPL) ou LMMS (GPL) : alternatives open source.

## Audio - instruments pour Reaper
Lus par sfizz (BSD), utilisable comme plugin dans Reaper. Licences lues dans les dépôts le 2026-12-31.
| Instrument | Licence des sons |
|---|---|
| Virtuosity Drums (batterie jazz) | CC0 |
| Growlybass (basse) | CC0 |
| jRhodes3d (piano électrique) | CC BY 4.0 pour redistribuer les sons ; CC0 pour la musique faite avec |

## Audio - post-production
- Audacity / Tenacity (GPL) : montage, nettoyage, normalisation.

## Audio - synthèse et MIDI
| Besoin | Outil | Licence |
|---|---|---|
| MIDI + SoundFonts SF2, léger, header-only | TinySoundFont (tsf) | MIT |
| SF2 pur code managé (Godot C#) | MeltySynth | MIT |
| SFZ (format moderne) | sfizz | BSD |
| SFX rétro procéduraux | sfxr / jsfxr / rfxgen | MIT et variantes |
| Chiptune (Game Boy, YM2612, SID) | Furnace | LGPL |
| Synthèse visuelle compilée en C++ | Pure Data / PlugData + hvcc | BSD/LGPL |
| DSP fonctionnel compilé (C++, Rust, WASM) | Faust | LGPL |
| Moteur audio jeu + SFXR + Speech intégrés | SoLoud | zlib |
| Couche audio bas niveau single-header | miniaudio | MIT |
| Émulation FM AdLib/OPL3 (rétro) | libADLMIDI, Nuked-OPL3 | LGPL/GPL |
| Lecture formats consoles (NSF, SPC, VGM) | Game_Music_Emu, libvgm | LGPL |

## Jeux web
- Three.js (MIT) pour la 3D, seulement si le jeu en a besoin.
- Polices sous licence libre (OFL), copiées dans le projet.

## Bibliothèques et assets
1. Vérifier la licence à la source avant tout ajout, et sa compatibilité avec la licence du jeu.
2. Une bibliothèque GPL ou LGPL intégrée au jeu impose des obligations de diffusion : le signaler à
   Lorenzo avant de l'ajouter. Un outil GPL qui sert seulement à créer (Blender, Krita) n'en impose pas au jeu.
3. Images, sons, polices et modèles : licence libre ou création originale, avec auteur et source notés.
   Une mention « usage non commercial » n'est pas une licence libre.

## Règles d'intégration dans Godot
1. Préférer l'audio natif Godot (bus, AudioStreamPlayer, AudioStreamGenerator) dès que possible.
2. Une bibliothèque externe passe par GDExtension (C++) ou un module C# : l'agent audio-procedural
   fournit le code de compilation et un exemple minimal, jamais un binaire sans source.
3. Toute lib ajoutée est documentée dans docs/decisions.md avec sa licence et sa raison.
4. Formats : .ogg pour la musique, .wav court pour les SFX, .sf2/.sfz uniquement via les lecteurs ci-dessus.
