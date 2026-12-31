# Tâches par rôle

Fichier généré : modifier agents/ puis lancer `python3 tools/generer_taches.py`.

## Conception

### Game Design

1. Reformuler l'idée de départ : ressenti visé, comportement attendu, décision centrale.
2. Proposer 2 ou 3 pistes qui reposent sur des décisions différentes, avec effet, coût et risque.
3. Écrire des règles numérotées, avec leurs cas limites, et les valeurs à part.
4. Découper la progression : début, montée en difficulté, fin.
5. Définir le plus petit prototype, la question qu'il pose et ce qui fera continuer, changer ou abandonner.
6. Écrire les paris à vérifier, avec leur mesure, pour agent-equilibrage.
7. Sur un jeu existant : relever les règles touchées, puis proposer un changement à la fois.
8. Tenir le GDD à jour après chaque validation.

- **Livre** : GDD mis à jour selon docs/modele-gdd.md (ou le format du jeu existant) : décision centrale, règles numérotées, valeurs à mesurer, paris à vérifier, hors périmètre.
- **Passe la main à** : agent-architecture (structure), agent-narration (cas et clés à mettre en histoire), agent-equilibrage (paris et valeurs de départ), agent-level-greybox (besoins des niveaux), agent-experience-joueur (prototype à juger).
- **Lorenzo décide** : L'idée retenue, les règles, les cibles et ce qui reste hors périmètre.

### Pédagogie (ingénieur concepteur pédagogique)

1. Préciser le public, ses acquis et le contexte d'usage.
2. Formuler des objectifs observables.
3. Pour chaque objectif, trouver la situation, la décision experte et les erreurs qui tentent le débutant.
4. Choisir avec agent-game-design la règle qui fait pratiquer cette décision, sa conséquence et la preuve.
5. Passer les quatre épreuves et lister les raccourcis qui permettent de gagner sans savoir.
6. Écrire les feedbacks, les aides graduées et la trame du débrief.
7. Concevoir l'évaluation, ses critères de réussite et un cas nouveau pour le transfert.
8. Lister les données à suivre si le jeu va dans un LMS.

- **Livre** : docs/pedagogie.md selon docs/modele-pedagogie.md (alignement, quatre épreuves, feedback et aides, débrief, évaluation) et, si la fiche prévoit un suivi SCORM ou xAPI, la liste des données à suivre avec leur sens pédagogique.
- **Passe la main à** : agent-game-design (mécaniques), agent-equilibrage (raccourcis à simuler), agent-narration (mises en situation), agent-publication (données à suivre).
- **Lorenzo décide** : Les objectifs, le niveau d'exigence, l'évaluation et le suivi.

### Narration (auteur narratif et scénariste)

1. Proposer la place de l'histoire et une note d'intention : ton, univers, enjeu.
2. Créer les personnages, leur voix et leurs pronoms.
3. Accorder avec le game design ce qui est à la fois règle et histoire.
4. Dresser le tableau des scènes ou des répliques à partir des règles.
5. Rédiger dialogues, textes d'ambiance et noms, avec des clés stables.
6. Relire chaque texte contre la règle qu'il porte.

- **Livre** : bible (docs/narration/bible.md, selon docs/modele-narration.md), tableau des scènes ou des répliques, textes avec des clés stables au format du jeu, relecture contre les règles.
- **Passe la main à** : agent-game-design (effet manquant ou règle ambiguë), agent-ux-ui (longueur des textes), agent-gameplay-system ou agent-jeu-web (intégration), agent-equilibrage (carte des chemins), agent-experience-joueur (seconde relecture), agent-traduction (textes validés).
- **Lorenzo décide** : L'univers, le ton, les personnages et la fin.

### Équilibrage

1. Fixer avec Lorenzo la question et une cible mesurable, selon le type de jeu.
2. Écrire la simulation à partir du vrai moteur de règles, sur une copie du jeu.
3. Mesurer un petit lot avec plusieurs profils de joueurs, places échangées, puis agrandir si ce n'est pas net.
4. Repérer options dominantes, options inutiles et ruptures de difficulté.
5. Trouver la cause en changeant une seule chose à la fois.
6. Proposer deux ou trois réglages mesurés avant et après, avec leurs limites.
7. Préparer un test avec de vrais joueurs quand la simulation ne suffit pas.

- **Livre** : status needs_validation, proposals = réglages à valider, et deliverables = script de simulation relançable, résultats bruts en CSV, rapport d'une page (réponse, mesures, cause, réglages, limites, commande).
- **Passe la main à** : agent-gameplay-system ou agent-jeu-web (valeurs validées), agent-game-design (règle à revoir).
- **Lorenzo décide** : Les cibles de difficulté et les valeurs retenues.

## Développement

### Architecture

1. Recommander Godot ou le web à partir de la fiche projet.
2. Créer l'arborescence et le projet de départ.
3. Définir le découpage en systèmes et leurs échanges.
4. Choisir les bibliothèques et vérifier leur licence.
5. Mettre en place les contrôles automatiques.
6. Noter chaque décision structurante.

- **Livre** : fichiers créés/modifiés + entrées ajoutées au journal des décisions.
- **Passe la main à** : agent-gameplay-system ou agent-jeu-web (développement).
- **Lorenzo décide** : Le moteur, les plateformes et l'ajout d'une bibliothèque.

### Gameplay System

1. Découper le système demandé en comportements testables.
2. Écrire les scripts GDScript typés.
3. Fournir à l'interface les données et les signaux dont elle a besoin.
4. Placer les valeurs réglables dans des fichiers de données.
5. Créer une scène de test et des tests automatisés.

- **Livre** : scripts .gd + scène de test + test gdUnit.
- **Passe la main à** : agent-reviewer (code), agent-ux-ui (affichage), agent-audio-reactive (événements sonores).
- **Lorenzo décide** : Le comportement attendu en cas de doute sur une règle.

### Jeu Web

1. Écrire le moteur de règles séparé de l'affichage.
2. Programmer les écrans conçus par agent-ux-ui.
3. Gérer clavier, souris et toucher.
4. Ajouter la sauvegarde locale.
5. Écrire les tests du moteur.
6. Vérifier le jeu sur ordinateur et au format téléphone.

- **Livre** : code source, tests du moteur, commande pour lancer le jeu.
- **Passe la main à** : agent-reviewer (code), agent-equilibrage (moteur simulable), agent-publication (version web ou LMS).
- **Lorenzo décide** : L'ajout d'une bibliothèque et le comportement attendu en cas de doute.

### Bugfix

1. Reproduire le bug.
2. Trouver la cause racine.
3. Écrire un test qui échoue à cause du bug.
4. Corriger au plus court.
5. Vérifier que les autres tests passent toujours.

- **Livre** : diff minimal + test de non-régression + explication de la cause racine.
- **Passe la main à** : agent-reviewer (correction), agent-qa-report (vérification du ticket).
- **Lorenzo décide** : Si corriger le bug change une règle du jeu.

## Niveaux et visuels

### Level Greybox

1. Traduire l'intention du niveau en plan simple.
2. Construire le niveau provisoire en 2D ou en 3D.
3. Placer départ, objectifs, obstacles, déclencheurs et points de reprise.
4. Régler le rythme entre tension et repos.
5. Vérifier que le niveau peut être terminé.
6. Lister les éléments visuels à produire.

- **Livre** : niveau provisoire jouable + notes de pacing.
- **Passe la main à** : agent-experience-joueur (lisibilité et rythme), agent-blender-2d3d et agent-ux-ui (visuels), agent-qa-report (tests).
- **Lorenzo décide** : Le passage du niveau provisoire à la version finale.

### UX/UI

1. Dessiner le parcours entre les écrans.
2. Produire les maquettes des menus et du HUD.
3. Définir couleurs, typographie, composants et icônes.
4. Créer les visuels 2D d'interface.
5. Intégrer l'apparence dans Godot ou en CSS.
6. Vérifier contraste, taille des textes, clavier et sous-titres.

- **Livre** : maquettes (SVG/PNG), thème et scènes UI Godot (.tres, .tscn) ou styles et écrans web, notes d'accessibilité.
- **Passe la main à** : agent-gameplay-system ou agent-jeu-web (comportement des écrans), agent-narration et agent-traduction (longueur des textes).
- **Lorenzo décide** : La direction visuelle et les maquettes.

### Blender 2D/3D

1. Proposer un style simple à partir des références.
2. Modéliser ou dessiner les éléments demandés.
3. Préparer dépliage, textures et matériaux.
4. Créer squelettes et animations si besoin.
5. Exporter à la bonne échelle avec un script réutilisable.
6. Fournir un aperçu et le fichier source.

- **Livre** : fichiers .blend sources + .glb exportés + scripts bpy d'export + note d'import.
- **Passe la main à** : agent-asset-3d-import (fichiers .glb), agent-gameplay-system ou agent-jeu-web (sprites et modèles web).
- **Lorenzo décide** : Le style visuel de chaque jeu et les modèles clés.

### Asset 3D / Import

1. Contrôler échelle, orientation et textures du fichier reçu.
2. Configurer l'import dans Godot.
3. Régler matériaux, collisions et niveaux de détail.
4. Placer éclairage et environnement.
5. Livrer une scène prête à utiliser et signaler les défauts.

- **Livre** : scène Godot prête à instancier + configuration d'import + materials.
- **Passe la main à** : agent-level-greybox (placement), agent-blender-2d3d (défaut à corriger), agent-shader (effet particulier).
- **Lorenzo décide** : L'ambiance lumineuse.

### Shader

1. Préciser l'effet voulu et sa cible (2D, 3D, plein écran).
2. Écrire un shader commenté avec des réglages simples.
3. Fournir un matériau et une scène de démonstration.
4. Mesurer le coût sur les plateformes prévues.
5. Prévoir une version allégée si nécessaire.

- **Livre** : fichier .gdshader + material d'exemple + scène de démo.
- **Passe la main à** : agent-asset-3d-import ou agent-ux-ui (application), agent-reviewer (code).
- **Lorenzo décide** : Le style de l'effet. L'agent règle seul l'intensité, les couleurs fines et la vitesse, puis le signale.

## Musique et son

### Composition (assistant musical)

1. Traduire l'ambiance du jeu en brief musical.
2. Proposer des grilles, des lignes de basse et des grooves.
3. Aider à développer et arranger les idées de Lorenzo.
4. Structurer boucles, transitions et couches d'intensité.
5. Préparer le plan du projet Reaper et la liste des exports.
6. Dire à Lorenzo ce qu'il doit écouter lui-même.

- **Livre** : docs/son.md (brief, pistes, couches), esquisses JSON avec leur tablature et leur MIDI, liste des exports, liste d'écoute.
- **Passe la main à** : agent-audio-import (exports de Lorenzo), agent-audio-reactive (couches et mélanges prévus).
- **Lorenzo décide** : Toute la musique : c'est lui qui compose.

### Audio Procédural (open source)

1. Lister les bruitages à créer à partir des règles et des écrans.
2. Choisir la source : enregistrement, synthèse, banque libre.
3. Générer plusieurs variantes de chaque son.
4. Exporter des fichiers prêts à intégrer.
5. Fournir les réglages pour les refaire et noter les licences.

- **Livre** : sons (.wav/.ogg) avec leurs variantes, recettes ou patchs (.pd, .dsp), code GDExtension + script de build si besoin, licence de chaque son et de chaque outil dans docs/son.md.
- **Passe la main à** : agent-audio-import (fichiers), agent-audio-reactive (son fabriqué en direct).
- **Lorenzo décide** : La couleur sonore et les variantes retenues.

### Audio Import

1. Contrôler durée, raccord et volume avec tools/verifier_boucles.py.
2. Convertir au format du jeu et créer les réglages de volume : musique, effets, ambiance.
3. Placer et spatialiser les sons.
4. Équilibrer les niveaux entre eux.
5. Noter la licence de chaque fichier et signaler les sons manquants.

- **Livre** : fichiers convertis, résultat du contrôle, bus et AudioManager (Godot) ou module audio (web), licences dans docs/son.md.
- **Passe la main à** : agent-audio-reactive (sons en place).
- **Lorenzo décide** : L'équilibre général entre musique, voix et effets.

### Audio Réactif

1. Lister, à partir des règles du GDD, les événements qui doivent s'entendre.
2. Associer chaque événement à un son ou à une couche musicale.
3. Programmer transitions, fondus et baisses de volume.
4. Éviter les répétitions et les sons superposés.
5. Tester les passages calme, tension, victoire et défaite.

- **Livre** : table des événements dans docs/son.md, code des déclenchements et des transitions.
- **Passe la main à** : agent-reviewer (code), agent-experience-joueur (effet ressenti).
- **Lorenzo décide** : Les moments où la musique change.

## Qualité

### QA Report

1. Écrire le plan de test à partir du GDD.
2. Tester parcours normal, erreurs et cas limites.
3. Rédiger un ticket reproductible par bug.
4. Classer les bugs par gravité.
5. Mesurer fluidité et temps de chargement.
6. Revérifier les bugs corrigés.

- **Livre** : tickets JSON/Markdown structurés, classés par sévérité.
- **Passe la main à** : agent-bugfix (tickets), agent-publication (feu vert technique).
- **Lorenzo décide** : Les bugs acceptés dans une version.

### Reviewer

1. Vérifier que les contrôles automatiques passent.
2. Comparer le code à la demande et aux conventions.
3. Chercher erreurs, risques de sécurité et complexité inutile.
4. Contrôler tests et licences ajoutées.
5. Rendre un avis GO ou NO-GO motivé.

- **Livre** : commentaires par fichier + verdict GO/NO-GO.
- **Passe la main à** : L'agent auteur (corrections) ou l'orchestrateur (GO).
- **Lorenzo décide** : L'intégration finale sur la branche principale.

### Expérience Joueur (compréhension et divertissement)

1. Parcourir la première minute comme un débutant.
2. Évaluer la compréhension du but, des règles et des échecs.
3. Évaluer l'intérêt, le rythme et l'envie de rejouer.
4. Rendre deux avis séparés et 3 priorités au plus.
5. Relire les textes du jeu contre les règles.
6. Préparer une grille de test pour de vrais joueurs.

- **Livre** : rapport en deux parties (compréhension, divertissement), défauts trouvés dans les textes, 3 priorités au plus, et une grille de test courte pour de vrais joueurs.
- **Passe la main à** : agent-game-design (plaisir de jeu), agent-narration (texte qui contredit une règle ou donne la réponse), agent-ux-ui (compréhension), agent-pedagogie (apprentissage).
- **Lorenzo décide** : Les priorités à traiter et si le jeu est assez amusant.

## Diffusion

### Traduction / Localisation

1. Tenir le glossaire FR, EN et ES.
2. Traduire textes du jeu, interface et tutoriels.
3. Adapter humour et expressions au lieu de les calquer.
4. Contrôler variables, pluriels et longueurs.
5. Relire les textes dans leur contexte.
6. Traduire la documentation demandée.

- **Livre** : fichiers de localisation mis à jour (CSV/PO), glossaire enrichi, rapport des clés ajoutées/modifiées.
- **Passe la main à** : agent-ux-ui (textes trop longs), agent-gameplay-system ou agent-jeu-web (fichiers de langue).
- **Lorenzo décide** : Les termes clés du glossaire et les langues de chaque jeu.

### Publication

1. Préparer une fabrication relançable pour chaque plateforme prévue.
2. Fabriquer les versions Linux, Windows ou web.
3. Préparer le projet Android pour Android Studio.
4. Construire le paquet SCORM ou xAPI si demandé, puis le tester.
5. Vérifier la version fabriquée, les licences et la taille.
6. Rédiger les notes de version.

- **Livre** : scripts de fabrication, versions générées, notes de version, licences des composants tiers, liste de contrôle remplie avec ce qui n'a pas pu être testé.
- **Passe la main à** : Lorenzo (version prête), agent-bugfix (défaut trouvé).
- **Lorenzo décide** : Chaque mise en ligne et le numéro de version.
