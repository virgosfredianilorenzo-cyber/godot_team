# Conventions projet web (jeux HTML/JavaScript)

S'applique quand la fiche projet choisit le web. Pour Godot, voir docs/conventions.md.

**Jeu existant : ses propres conventions priment.** Ce fichier ne sert que là où le jeu ne dit rien.

## Arborescence
```
src/engine.js      règles du jeu, sans DOM, exportées pour Node
src/ui.js          écrans et interactions
src/template.html  structure et styles
src/scorm.js       suivi LMS, seulement si la fiche le prévoit
textes/fr.json     textes du jeu, clés stables, un fichier par langue
assets/            images, sons, polices
tests/             tests du moteur (node --test)
tools/             fabrication, simulation d'équilibrage, faux LMS de test
docs/              fiche projet, GDD, décisions
dist/              versions fabriquées
```

## Code
- JavaScript moderne, camelCase, sans framework par défaut.
- Le moteur ne lit ni l'écran ni l'horloge ; le hasard passe par un générateur à graine.
- L'interface lit l'état et envoie des actions ; elle ne contient aucune règle.
- Textes du jeu dans textes/<langue>.json ; aucune phrase écrite dans src/.
- Si le jeu doit s'ouvrir d'un double-clic : scripts classiques, car un navigateur refuse les modules lus depuis
  un fichier. Le moteur s'exporte pour Node si `module` existe, et tools/ assemble un seul fichier dans dist/.

## Son
- Web Audio, lancé après un clic ; un bouton coupe le son et le jeu reste complet sans lui.
- Musique en .ogg dont la boucle est contrôlée ; pas de MP3 pour une boucle (docs/methode-musique-son.md, partie 8).
- Le moteur ne joue aucun son : l'interface lit l'état et choisit ce qui s'entend.

## Robustesse et sécurité
- Le jeu s'ouvre sans internet, sauf décision contraire notée dans docs/decisions.md.
- Saisies et données du LMS affichées avec textContent, jamais innerHTML ; données relues champ par champ.
- Pas de eval. Dépendances en version fixe, licence notée.
- Sauvegarde locale versionnée ; une sauvegarde illisible ne bloque pas le jeu.

## Accessibilité
- Clavier, souris et toucher ; focus visible ; contraste suffisant ; animations réductibles.
- Une information n'est jamais portée par la couleur ou le son seul.
