# Méthode de conception : game design et pédagogie

Méthode suivie par agent-game-design et agent-pedagogie, pour Godot comme pour le web. Elle mène d'une idée ou
d'un objectif d'apprentissage à des règles que l'on peut jouer, puis mesurer avec docs/methode-equilibrage.md.
Lorenzo et l'agent proposent tous les deux ; rien n'est retenu sans la validation de Lorenzo.

Exemples complets, avec leurs mesures : docs/exemples/conception.md.

## 1. Choisir le point de départ

| Départ | Chemin | Agents |
|---|---|---|
| Une idée, une envie, un thème (jeu ludique) | parties 2, 4, 5, 6, 7 | agent-game-design seul |
| Un objectif d'apprentissage | parties 3, 4, 5, 6, 7 | les deux, ensemble |
| Un jeu déjà commencé | partie 8 d'abord, puis seulement les parties utiles | selon le jeu |

Un jeu ludique ne reçoit ni objectif, ni débrief, ni message éducatif. S'il paraît utile d'en ajouter,
le proposer à Lorenzo au lieu de le glisser dans les règles.

## 2. Partir d'une idée

On conçoit à l'envers de ce que vit le joueur : il ressent d'abord, alors que l'on n'écrit que des règles
([modèle MDA](https://users.cs.northwestern.edu/%7Ehunicke/MDA.pdf)). Remplir donc dans cet ordre :

1. **Ressenti** : ce que le joueur doit éprouver, en termes précis (« hésiter entre assurer et tenter », pas « s'amuser »).
2. **Comportement** : ce qu'on le verrait faire s'il l'éprouvait (« il s'arrête, compte, puis relance quand même »).
3. **Décision centrale** : le choix qui revient sans cesse, avec ce que l'on gagne et ce que l'on risque.
4. **Règles** : le moins possible, juste assez pour provoquer ce comportement.
5. **Boucle** : ce que le joueur voit, décide, obtient, et ce qui lui donne envie de recommencer.

Une décision est intéressante si deux joueurs sensés peuvent choisir différemment, si l'on dispose d'assez
d'informations pour hésiter et si la suite change vraiment. Dans un jeu d'adresse, l'intérêt peut venir du geste :
la décision porte alors sur le moment, la trajectoire ou le risque.
Un jeu contemplatif ou narratif peut se passer de victoire : écrire alors ce qui fait avancer et ce qui clôt.

## 3. Partir d'un objectif d'apprentissage

### Du métier à la règle

Pour chaque objectif validé, remplir la chaîne complète. Une case vide signale un problème de conception.

1. **Situation** réelle où la compétence sert.
2. **Décision ou geste** que la personne compétente fait et que le débutant ne fait pas.
3. **Erreurs typiques**, et la raison pour laquelle elles tentent. C'est la matière première du jeu :
   chaque erreur doit être possible, crédible et attirante pendant la partie.
4. **Mécanique** qui oblige à prendre cette décision, encore et encore, dans des cas variés.
5. **Conséquence** visible dans le jeu, qui montre pourquoi l'erreur en est une. L'explication vient après.
6. **Preuve** : l'action observée qui permet de dire « acquis », et ce qui pourrait la fausser.
7. **Transfert** : ce qui change entre le jeu et le terrain, à reprendre au débrief.

Les points 4 et 6 reprennent l'idée de
l'[evidence-centered design](https://myweb.fsu.edu/vshute/pdf/TICL2010.pdf) : décider ce que l'on veut affirmer,
la preuve qu'il faut, puis la situation qui la fait apparaître.

### Choisir une famille de mécaniques

Points de départ à discuter, pas des recettes.

| Ce qu'il faut apprendre | Mécaniques qui le font pratiquer | Piège fréquent |
|---|---|---|
| Distinguer, diagnostiquer | enquête, tri sous contrainte, indices trompeurs | un indice suffit toujours |
| Arbitrer, prioriser | ressources rares, plusieurs demandes à la fois | tout peut être fait |
| Appliquer une procédure | ordre des actions, incident, simulation | suivre des flèches sans réfléchir |
| Comprendre un système | gestion, effets retardés, bac à sable | l'interface donne la réponse |
| Communiquer, négocier | dialogue à conséquences, rôles, coopération | la bonne réponse est la plus polie |
| Mémoriser, automatiser | rappel espacé, rythme, variation | le décor ralentit la répétition |

Pour chercher d'autres correspondances : le
[modèle LM-GM](https://researchportal.hw.ac.uk/en/publications/mapping-learning-and-game-mechanics-for-serious-games-analysis/).

### Vérifier que ce n'est pas un quiz habillé en jeu

Quatre épreuves à passer sur le papier, avant tout développement :

1. **Changer de contenu.** Remplacer le sujet par un autre sans toucher aux règles. Si rien ne casse,
   les règles n'enseignent rien par elles-mêmes.
2. **Gagner sans savoir.** Chercher comment réussir en cliquant au hasard, vite, ou en prenant toujours la
   même option. Un raccourci gagnant est un défaut de règle, pas un détail.
3. **Savoir et perdre.** Imaginer un expert du sujet, peu joueur. S'il échoue pour une raison étrangère à
   l'objectif (réflexes, vocabulaire du jeu), le jeu mesure autre chose.
4. **Retirer la leçon.** Sans explications ni débrief, la décision reste-t-elle intéressante à prendre ?
   Sinon, revenir à la partie 2.

Le but est que mieux comprendre fasse mieux jouer, et que vouloir mieux jouer pousse à comprendre.
Dans deux études sur un jeu de calcul pour des enfants de 7 à 11 ans, la version où l'apprentissage est dans la
mécanique a fait davantage apprendre, à temps égal, et a été bien plus jouée en temps libre
([Habgood et Ainsworth, 2011](https://doi.org/10.1080/10508406.2010.508029)). C'est un argument fort, pas une
garantie pour un public adulte ou un autre sujet.

Un quiz reste le bon choix quand l'objectif est de se rappeler une information. Le dire simplement, et mettre
le jeu ailleurs (rythme, reprise des erreurs, progression).

### Placer feedback, aide et débrief

- **Pendant l'action** : montrer la conséquence, sans couper le jeu par un texte.
- **Après une erreur répétée** : une aide graduée, qui oriente le regard avant de donner la réponse.
- **Après la partie** : un débrief qui part des décisions réelles du joueur, puis du terrain.
- **Plusieurs séances courtes** plutôt qu'une seule quand c'est possible. Dans la méta-analyse de
  [Clark et al., 2016](https://pmc.ncbi.nlm.nih.gov/articles/PMC4748544), l'avantage du jeu sur une situation
  sans jeu apparaît avec plusieurs séances et n'est pas démontré avec une seule.
- **Droit à l'erreur** : séparer les parties où l'on s'entraîne de celle qui évalue, s'il y en a une.

## 4. Proposer et choisir

Présenter deux ou trois pistes **qui ne reposent pas sur la même décision centrale** : changer seulement le décor
ne fait pas une autre piste. Reformuler l'idée de Lorenzo comme l'une d'elles, sans la déformer.

Pour chacune, en quelques lignes : la décision centrale, dix secondes de partie racontées, l'effet attendu, le coût,
le plus gros risque et le moyen le moins cher de le vérifier. Terminer par une recommandation.
Dans la réponse JSON, une piste est une entrée de proposals, avec son origine.
Les pistes écartées restent dans le journal du jeu avec leur raison, pour ne pas les reproposer.

## 5. Écrire des règles jouables et mesurables

Modèles à copier dans le jeu : docs/modele-gdd.md et, pour un jeu pédagogique, docs/modele-pedagogie.md.

- **Un numéro stable par règle** (R1, R2…). Le code, les tests et les mesures peuvent alors la citer.
- **Une règle dit** quand elle s'applique, ce que fait le joueur, l'effet exact et la limite.
- **Les nombres ont un nom** et vivent dans un seul tableau, marqués « à mesurer ». Ce sont les valeurs
  qu'agent-equilibrage pourra changer sans toucher aux règles.
- **Les cas limites sont écrits** : égalité, zéro, plus rien à jouer, deux effets en même temps, abandon.
- **Le hasard est décrit** : ce qui est tiré, quand, avec quelles chances, et ce que le joueur en sait.
- **Ce qui est aussi de l'histoire** (raison cachée, camp, secret) : écrire ici les cas, leur clé et leur effet ;
  agent-narration leur donne un contenu sous la même clé (docs/methode-narration.md, partie 2).
- **Contrôle** : quelqu'un qui n'a que le document doit pouvoir jouer un tour. Jouer soi-même deux ou trois tours
  à la main, dont un qui commence par l'erreur la plus tentante, et noter chaque question restée sans réponse.

## 6. Prototyper pour répondre à une question

Un prototype répond à une question précise, la plus risquée d'abord. Prendre le moyen le moins cher : papier et dés
pour une décision, formes grises pour un geste, texte seul pour une histoire à choix.
Fixer avant de commencer ce qui fera **continuer, changer ou abandonner**. Le plaisir et la compréhension se jugent
avec agent-experience-joueur et de vrais joueurs, à part de la relecture du code.

## 7. Transmettre à l'équilibrage

Chaque règle repose sur un pari. L'écrire pour qu'il puisse être démenti :

| Pari | Règles | Options ou profils comparés | Ce que l'on mesure | Cible (Lorenzo) | Si c'est faux |
|---|---|---|---|---|---|
| Aucun style de jeu ne domine | R2, R3 | prudent, mesuré, audacieux | victoires | 40-60 % chacun | revoir R3 |
| On ne gagne pas sans vérifier | R2 à R5 | attentif, pressé, raccourci, hasard | journées réussies | attentif au-dessus de 80 %, autres sous 20 % | revoir la règle qui laisse passer |

- Les options ou les profils deviennent la colonne `option` du fichier de mesures, le résultat devient `reussite`
  (format dans docs/methode-equilibrage.md, partie 5).
- Demander dès la conception que les règles tournent **sans interface** et avec un **hasard rejouable**. L'ajouter
  après coup coûte bien plus cher.
- Jeu pédagogique : les raccourcis trouvés à la partie 3 deviennent des profils à simuler. La simulation montre
  que le jeu récompense le bon comportement ; elle ne montre pas que quelqu'un a appris. Cela demande de vrais
  apprenants, si possible avec un cas nouveau après la partie.
- agent-equilibrage règle les valeurs. Si aucune valeur ne tient le pari, la règle revient ici.

## 8. Travailler sur un jeu déjà commencé

Les conventions du jeu priment : ses documents, ses noms, son format et son emplacement. Ne pas créer docs/gdd.md
à côté d'un document qui joue déjà ce rôle, ne pas renuméroter ni réécrire ce qui existe.

1. **Lire** les documents et les décisions du jeu, puis les règles réellement codées.
2. **Relever les règles touchées par la demande**, pas tout le jeu : ce que dit le document, ce que fait le code
   (fichier et ligne), et l'état : d'accord, seulement dans le code, seulement dans le document, contradictoire.
3. **Ne pas trancher une contradiction** : demander à Lorenzo quelle version est la bonne.
4. **Retrouver l'intention** avant de proposer. Une règle étrange a peut-être une raison : la chercher dans le
   journal ou l'historique, sinon demander.
5. **Proposer un changement à la fois** : règle actuelle, règle proposée, raison, règles voisines touchées, parties
   sauvegardées, textes et tests à revoir, mesure à refaire.
6. **Garder ce qui fait le jeu** : noter en une phrase ce que le changement ne doit pas abîmer.

Rendre pédagogique un jeu ludique, ou l'inverse, change son but : c'est une décision de Lorenzo. Partir alors de
la décision centrale du jeu et chercher quel apprentissage elle porte déjà, plutôt que d'ajouter des questions.

## 9. Avant de passer au développement

- [ ] L'intention et la décision centrale tiennent chacune en une phrase, validées par Lorenzo.
- [ ] Chaque règle a un numéro, un effet exact et ses cas limites ; deux ou trois tours ont été joués à la main.
- [ ] Les valeurs sont nommées, regroupées et marquées « à mesurer ».
- [ ] Chaque pari a une mesure et une cible, ou est noté « à voir avec des joueurs ».
- [ ] Le hors périmètre est écrit.
- [ ] Jeu pédagogique : chaque objectif a sa chaîne complète et les quatre épreuves sont passées.
- [ ] Jeu existant : contradictions tranchées, mesures à refaire listées.
