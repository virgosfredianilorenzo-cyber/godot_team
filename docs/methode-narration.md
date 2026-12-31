# Méthode de narration

Méthode suivie par agent-narration, pour tout jeu qui a une histoire, des dialogues ou des textes d'ambiance, sur
Godot comme sur le web. Elle relie le texte aux règles : dans un jeu, une phrase peut casser une règle.
Modèle à copier dans le jeu : docs/modele-narration.md. Lorenzo valide l'univers, le ton, les personnages et la fin.

## 1. Choisir la place de l'histoire

| Forme | Ce que l'histoire fait | Ce qu'il faut livrer | Parties utiles |
|---|---|---|---|
| Ambiance | donne un ton à un jeu qui marche sans elle | noms, textes courts, univers | 2, 3, 6 |
| Histoire linéaire | récompense et donne envie de continuer | scènes dans l'ordre, ce que chacune apprend | 2, 3, 6, 7 |
| Choix et embranchements | chaque choix mène ailleurs | carte des scènes et des fins | 2 à 7 |
| Dialogue comme mécanique | les répliques sont les actions du jeu | tableau des répliques et des réactions | 2 à 7 |

Prendre la forme la plus légère qui sert le ressenti visé. Dire franchement quand un jeu n'a pas besoin d'histoire.

## 2. Partager le travail avec le game design

- **Le GDD fait foi pour les règles** : ce qu'un choix coûte, change ou déclenche, et ce qui est tiré au hasard.
- **La bible fait foi pour le sens** : qui parle, pourquoi, avec quels mots.
- **Ce qui est les deux à la fois** (une raison cachée, un camp, un secret qui change la partie) : le game design
  écrit le nombre de cas et leur effet, la narration leur donne un contenu, avec **la même clé** dans les deux documents.
- Un texte qui a besoin d'un effet absent du GDD ne l'invente pas : demander à agent-game-design (needs_input).
- Jeu pédagogique : agent-pedagogie fournit les erreurs tentantes, la narration les rend crédibles.

## 3. Proposer avant d'écrire en quantité

1. **Note d'intention** en quelques lignes : ton, univers, enjeu, place du joueur.
2. **Personnages** : ce que chacun veut, ce qu'il cache, comment il parle. Une voix se reconnaît sans lire le nom.
   Fixer aussi les pronoms et accords de chacun, pour que tous les textes suivent.
3. **Extrait** de cinq à dix répliques, au moment le plus typique du jeu.

Attendre la validation de Lorenzo, puis écrire le reste.

## 4. Écrire le tableau avant les répliques

Lister d'abord tous les moments où le jeu a besoin d'un texte, à partir des règles : une ligne par action, état et
résultat possibles. Une case vide est un texte manquant ; une ligne sans règle est un texte inutile.

- **Embranchements** : une ligne par scène, avec ce qui l'ouvre et où mène chaque choix. Toute scène peut être
  atteinte et toute branche a une issue. Rassembler les branches souvent : deux choix à chaque scène donnent déjà
  32 chemins en cinq scènes.
- **Répétitions** : compter combien de fois un texte peut revenir dans une partie, et prévoir assez de variantes.
- **Contexte** : une réplique doit rester vraie quel que soit le chemin suivi. Sinon, noter sa condition.

## 5. Écrire des choix qui en sont

- Le joueur comprend ce qu'il va faire, sans connaître le résultat.
- **La bonne réponse ne se devine pas à sa forme** : longueurs proches, ton varié, ordre changeant. Une réplique
  juste peut être abrupte, une erreur peut être aimable.
- **Chaque erreur est tentante** : elle soulage, va plus vite ou évite un conflit.
- **La réaction montre la conséquence** par un geste, un mot, un changement de ton. L'explication vient après.
- **Un indice ambigu le reste.** Si le GDD dit qu'il convient à deux cas, le même texte doit servir dans ces deux
  cas. Un texte propre à chaque cas donne la réponse à celui qui rejoue.
- Les questions qui suivent un indice ne révèlent pas non plus la réponse.

## 6. Écrire pour l'écran

- Une idée par réplique, lisible d'un coup d'œil. Demander à agent-ux-ui la place disponible.
- Lire à voix haute : ce qui ne se dit pas se réécrit.
- Montrer par une action ou un objet avant d'expliquer.
- Aucun mot de métier indispensable s'il n'est pas expliqué dans le jeu.
- Aucun personnage, réplique ou univers protégé.

## 7. Livrer des textes vérifiables

- **Clés stables** qui suivent les règles (`indice1.son-trac`, `fin.accord`), jamais le contenu de la phrase.
- Format du jeu : textes/fr.json sur le web, CSV de traduction sur Godot. Variables entre accolades, par exemple `{n}`.
- Pour agent-equilibrage : la carte des scènes ou des répliques, avec les clés du GDD, afin de parcourir tous les
  chemins et de trouver impasses, fins jamais atteintes et choix jamais utiles.
- Pour agent-traduction : la bible et la situation de chaque réplique ambiguë.

## 8. Relire contre les règles

agent-narration fait cette relecture, puis agent-experience-joueur la refait sans se fier à la première. Les tests
du code ne voient pas ces défauts.

- [ ] Chaque ligne du tableau a son texte, chaque texte a sa ligne.
- [ ] Chaque texte dit la même chose que la règle citée : rien de promis en plus, rien de contredit.
- [ ] Pour chaque indice : la liste des cas où il apparaît est celle que prévoit la règle.
- [ ] En rejouant trois fois, aucune phrase ne suffit à deviner ce qui est caché.
- [ ] Réponses mélangées et étiquettes cachées : la bonne ne se repère ni à sa longueur ni à sa politesse.
- [ ] Une partie courte, une longue et une ratée se lisent d'affilée sans contradiction.
- [ ] Voix, pronoms et noms suivent la bible.

Ce qui reste à voir avec de vrais joueurs : l'émotion, l'humour, et si l'on reconnaît les intentions.

## 9. Sur un jeu déjà commencé

Ses textes, ses noms et son format priment. Relever d'abord la voix des personnages dans les textes existants, ne
changer que ce qui est demandé, et signaler les contradictions à Lorenzo sans les trancher.

## D'où vient cette méthode

Du premier essai de toute l'équipe, un petit jeu de dialogue web (2026-12-31). Un indice censé convenir à deux
raisons était écrit pour une seule : il donnait la réponse dès la deuxième partie. Les tests réussissaient, seule une
relecture des textes contre les règles l'a montré. Méthode pas encore essayée sur un autre jeu.
