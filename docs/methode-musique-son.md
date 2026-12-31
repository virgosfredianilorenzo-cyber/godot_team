# Méthode musique et son

Méthode commune aux quatre agents du son, pour Godot comme pour le web. **Lorenzo compose ; l'équipe prépare, propose,
contrôle et intègre.** Aucun agent n'entend : ils lisent des notes et mesurent des fichiers, Lorenzo écoute et tranche.
Modèle à copier dans le jeu : docs/modele-son.md, à remplir dans docs/son.md. Tout le son du jeu tient dans ce fichier.

## 1. Décider de la place du son

| Place | Ce qu'il faut | Parties utiles |
|---|---|---|
| Aucun | rien ; le noter dans la fiche projet | |
| Minimal | quelques bruitages utiles | 3, 8 à 10 |
| Standard | une ou deux boucles et des bruitages | toutes, sauf 7 si rien ne varie |
| Riche | musique en couches qui suit le jeu | toutes |

Prendre la forme la plus légère qui sert le ressenti visé. Un jeu où l'on lit beaucoup demande peu de notes, pas de voix
et pas de mélodie insistante.

## 2. Qui fait quoi

| Étape | Agent | Livre | Remplit dans docs/son.md |
|---|---|---|---|
| Brief, esquisses, plan Reaper | agent-composition | pistes jouables, liste des exports | brief, musique, couches |
| Composition, jeu, mixage, écoute | **Lorenzo** | fichiers exportés de Reaper | choix et retours d'écoute |
| Bruitages | agent-audio-procedural | sons, recettes, licences | bruitages |
| Contrôle et mise en place des fichiers | agent-audio-import | fichiers vérifiés, bus ou volumes | contrôle, licences |
| Ce qui déclenche ou fait varier un son | agent-audio-reactive | code et table des événements | événements |

Un son change quand une règle change : agent-audio-reactive part du GDD, jamais de son intuition.
Petit jeu : un seul agent peut faire à la suite la mise en place et les déclenchements. Les deux tâches restent distinctes.

## 3. Écrire le brief

1. **Scène** : où est-on, qui joue cette musique, le joueur l'entend-il dans l'histoire ou par-dessus ?
2. **Ressenti**, repris de la fiche projet, et ce que la musique ne doit pas faire.
3. **Durée réelle** : temps passé sur l'écran divisé par la durée de la boucle. Au-delà de cinq ou six passages, allonger
   la boucle ou la faire varier.
4. **Place** laissée aux textes, aux voix et aux bruitages.
5. **Moyens de Lorenzo** : basse enregistrée ou MIDI, clavier, instruments virtuels. Demander une fois, puis le noter.

Durée d'une boucle en secondes = mesures × temps par mesure × 60 / tempo. Seize mesures à 88 : 43,6 s.

## 4. Partir de la basse

agent-composition propose deux ou trois pistes de quatre mesures, chacune avec grille, ligne de basse, groove et une phrase
sur ce qui la fait marcher. Quatre mesures suffisent pour choisir ; développer avant le choix fait perdre du temps et prend
la place du compositeur.

- Écrire l'esquisse une seule fois, en JSON, puis lancer `python3 tools/esquisse_midi.py esquisse.json dossier/` :
  l'outil en tire la tablature et le MIDI, qui ne peuvent donc pas se contredire.
- Vérifier : fondamentale ou silence voulu sur chaque changement d'accord, position jouable, pas de grand saut inutile,
  dernière note qui ramène à la première. Relire les notes en toutes lettres, pas seulement les cases.
- Laisser un trou par piste, où Lorenzo pourra répondre.
- Aucun emprunt : l'agent n'a pas d'oreille, Lorenzo vérifie que l'idée ne lui rappelle pas un morceau connu.

```json
{"titre": "Essai", "tempo": 88, "swing": 0.12, "grille": ["Em9"],
 "basse": ["E0 . . - | Ex - A5 D2 | - - E0 - | E3 . A0 -"],
 "batterie": {"ouverte": {"caisse": "x--- --x- --x- ----", "claire": "---- x--o -o-- x--o"}},
 "clavier": {"rythme": ["---- --X- ---- ----"], "accords": {"Em9": ["G3", "B3", "D4", "F#4"]}}}
```

E3 : corde de mi, case 3. Ex : note étouffée. Point : la note dure. Tiret : silence. Pour la batterie, X est fort, x normal,
o très léger ; plusieurs lignes par élément se suivent d'une mesure à l'autre. Swing : 0 pour droit, 0.33 pour ternaire.

Quand Lorenzo apporte son idée, garder son intention : noter ce qu'il a joué, proposer une variante à la fois et dire ce
qu'elle change. La piste retenue, la structure et la fin lui appartiennent.

## 5. Travailler dans Reaper

1. Importer le MIDI au début du projet, en acceptant une piste par partie et le tempo du fichier.
2. Enregistrer la basse sur la piste guide, puis couper le guide. **Jouer la boucle trois fois de suite et garder le passage
   du milieu** : la fin y résonne déjà sur le début.
3. Une piste, ou un dossier de pistes, par couche du jeu. Nommer comme le fichier final : `theme_basse`, `theme_clavier`.
4. Une région par boucle, calée sur la grille. Rien d'important ne dépasse de la région.
5. Garder la même réverbération pour toutes les couches, réglée piste par piste : une réverbération commune
   n'est pas dans les exports séparés.
6. Un limiteur sur la sortie générale n'agit pas sur les couches exportées séparément : laisser 6 dB de marge.

Le projet Reaper est la source : le garder avec ses prises, hors du jeu.

## 6. Exporter une boucle propre

Dans la fenêtre d'export (File, Render) :
- limites : la sélection temporelle de la boucle, exactement ;
- source : le mixage général pour une musique simple, les pistes sélectionnées pour des couches ;
- **2nd pass render coché** : Reaper joue la boucle deux fois et garde la seconde, avec les échos déjà installés ;
- **Tail décoché**, et aucun retrait ni ajout de silence au début ou à la fin ;
- WAV 24 bits, 48 kHz, stéréo.

Contrôler, puis convertir :

```bash
python3 tools/verifier_boucles.py --tempo 88 --mesures 16 theme_*.wav
ffmpeg -i theme_basse.wav -c:a libvorbis -q:a 5 theme_basse.ogg
python3 tools/verifier_boucles.py --tempo 88 --mesures 16 theme_*.ogg
```

L'outil trouve une durée fausse, des couches inégales, un raccord qui claque, une saturation. Il n'entend pas un
mauvais groove. **Pas de MP3 pour une boucle** : le format ajoute souvent un court silence.

## 7. Faire varier la musique

| Moyen | Quand | Coût pour Lorenzo |
|---|---|---|
| Couches : même durée, on ouvre ou ferme des pistes | l'humeur monte ou descend sans rupture | une composition, plusieurs exports |
| Sections : on passe d'une boucle à une autre | un vrai changement de scène | plusieurs compositions |
| Ponctuation : une phrase courte à la fin d'une partie | victoire, défaite, révélation | quelques mesures |

- Commencer par deux ou trois couches. Chaque mélange possible doit sonner, pas seulement le mélange complet : la liste
  des mélanges est dans docs/son.md.
- Le changement attend la mesure suivante, avec un fondu très court.
- **La musique ne révèle rien que les règles cachent.** Si une information est secrète, aucune couche n'en dépend.
- Elle ne porte jamais seule une information utile : l'écran la montre aussi.

## 8. Mettre dans le jeu

Exemples essayés, à adapter : docs/exemples/couches_godot.gd et docs/exemples/couches_web.js.

**Godot** : .ogg pour la musique, .wav pour les bruitages courts, tout par AudioManager et les bus. Renseigner tempo, nombre
de temps et bouclage. AudioStreamSynchronized pour les couches, AudioStreamInteractive pour les sections (à partir de la
version 4.3). Dans un export web, Godot joue par défaut des « samples » : ni effets de bus, ni son fabriqué en direct.
Un blocage au lancement a été signalé avec AudioStreamInteractive sur le web (Godot 4.4) : essayer un export web
avant de composer pour ce système, ou passer le lecteur en mode Stream, avec plus de latence.

**Web** : Web Audio, pas la balise audio, qui laisse un trou au raccord. Toutes les couches démarrent au même instant ; seul
leur volume change. Le son démarre après un clic. Safari ne lit complètement le Vorbis que depuis la version 18.4 : si le
public a des appareils plus anciens, prévoir un WAV court de secours ou un jeu sans musique, et l'essayer. Le poids compte :
un son placé dans un fichier HTML unique y pèse un tiers de plus.

**Partout** : un bouton pour couper le son, réglages musique et bruitages séparés dès qu'il y a les deux, jeu complet sans le
son, silence quand la page ou la fenêtre est cachée.

## 9. Faire les bruitages

1. Partir des règles et des écrans : une ligne par action qui mérite une réponse. Moins il y en a, mieux on les entend.
2. Choisir la source : enregistrement de Lorenzo (objets, basse, bouche), synthèse, banque libre.
3. Trois variantes au moins pour un son qui revient souvent, choisies au hasard sans répéter la dernière.
4. Attaque immédiate, fin en fondu, pas de silence au début. Un son grave et long se mélange mal avec la basse.
5. Garder la recette : réglages du synthétiseur, commande ou prise d'origine.

## 10. Noter les licences

Une ligne par fichier, dans docs/son.md ou le fichier de licences du jeu : auteur, source, licence, date.
- Composition et enregistrements de Lorenzo : à son nom ; lui demander sous quelle licence le jeu les diffuse.
- Instruments virtuels et échantillons : la licence du **son**, pas seulement du logiciel. CC0 : aucune condition ;
  CC BY : créditer ; « non commercial » : refusé. Vérifier que la licence permet la diffusion du résultat.
- Instruments vérifiés le 2026-12-31 : docs/outillage-open-source.md.

## 11. Ce que Lorenzo écoute

Aucun agent ne peut le faire. Livrer cette liste avec les fichiers, et noter ses réponses dans docs/son.md.
- [ ] Raccord : la boucle quatre fois au casque, en fermant les yeux. Repère-t-on la reprise ?
- [ ] Groove : la basse et la batterie tombent-elles ensemble ? Trop droit, trop en avant ?
- [ ] Chaque mélange de couches, un par un, puis les passages de l'un à l'autre.
- [ ] Fatigue : dix minutes en faisant autre chose. Qu'est-ce qui agace en premier ?
- [ ] Haut-parleur de téléphone : la basse existe-t-elle encore ? Sinon, ajouter un peu d'aigu ou une octave.
- [ ] Dans le jeu : lit-on aussi bien avec que sans ? Les bruitages passent-ils ?
- [ ] Ressemblance : est-ce que cela rappelle un morceau existant ?

## 12. Sur un jeu déjà commencé

Ses noms, ses formats et son système audio priment. Relever d'abord ce qui existe (fichiers, tempos, tonalités, licences),
puis proposer la plus petite addition. Ne jamais remplacer une musique sans l'accord de Lorenzo.

## D'où vient cette méthode

D'un premier travail sur « La répétition », jeu de dialogue web (2026-12-31) : trois esquisses proposées, outils et exemples
essayés avec des sons de test (Godot 4.8, Chromium). Rien n'a encore été joué ni enregistré par Lorenzo, et les réglages de
Reaper viennent de guides et d'usages courants, pas d'un essai. À corriger après sa première boucle.
