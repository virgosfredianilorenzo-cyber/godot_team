# Outillage open source (pipeline sans licence propriétaire)

Principe : chaque maillon de la chaîne a au moins une alternative open source viable.
Les agents doivent privilégier ces outils et citer la licence de tout outil ajouté.

## 2D / UI
- Krita (GPL) : sprites, textures, illustrations.
- Inkscape (GPL) : icônes vectorielles, logo, UI.
- Penpot (MPL) : maquettes et design system (alternative open source à Figma).
- GIMP (GPL) : retouche ponctuelle.

## 3D
- Blender (GPL) : modélisation, sculpt, retopo, UV, rigging, animation, Grease Pencil (2D), scripts bpy.
- Export glTF (.glb) vers Godot : format pivot officiel du pipeline.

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

## Règles d'intégration dans Godot
1. Préférer l'audio natif Godot (bus, AudioStreamPlayer, AudioStreamGenerator) dès que possible.
2. Une bibliothèque externe passe par GDExtension (C++) ou un module C# : l'agent audio-procedural
   fournit le code de compilation et un exemple minimal, jamais un binaire sans source.
3. Toute lib ajoutée est documentée dans docs/decisions.md avec sa licence et sa raison.
4. Formats : .ogg pour la musique, .wav court pour les SFX, .sf2/.sfz uniquement via les lecteurs ci-dessus.
