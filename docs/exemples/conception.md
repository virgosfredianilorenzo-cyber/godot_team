# Exemples de conception

Trois essais de docs/methode-conception.md : un jeu pédagogique, un jeu ludique, un jeu déjà écrit par d'autres.
Ce sont des démonstrations sur papier et en simulation : aucun n'a été testé avec de vrais joueurs. Les cibles y
sont fixées pour l'exemple ; dans un vrai projet, Lorenzo les choisit.

Refaire les mesures (200 graines) :

```bash
python3 docs/exemples/simuler_exemples.py boite > /tmp/boite.csv
python3 tools/bilan_equilibrage.py /tmp/boite.csv --reference base
python3 docs/exemples/simuler_exemples.py solo > /tmp/solo.csv
python3 tools/bilan_equilibrage.py /tmp/solo.csv --reference base --cible 40-60
```

## 1. Boîte de réception (pédagogique)

**Objectif** : face à un message douteux, vérifier par un autre canal avant d'agir.

| Étape | Réponse |
|---|---|
| Situation | Une journée chargée, douze messages, dont certains piégés |
| Décision | Repérer un doute et payer le prix d'une vérification |
| Erreurs typiques | Tout traiter (gagner du temps) ; tout bloquer (ne prendre aucun risque) ; se fier à un seul indice |
| Mécanique | Le temps manque pour tout vérifier : il faut choisir où le dépenser |
| Conséquence | L'incident arrive plus tard dans la journée ; un client bloqué à tort se plaint |
| Preuve | Les messages vérifiés sont ceux qui portaient un indice |
| Transfert | Dans la réalité, les indices sont moins nets et personne n'annonce le nombre de pièges |

**Règles.** R1 : la journée compte 12 messages, traités un par un, et `temps` unités. R2 : traiter coûte 1 ; un message
piégé traité cause un incident. R3 : vérifier par un autre canal coûte 3 et règle le message sans erreur. R4 : signaler
coûte 1 ; signaler un message normal est un abus. R5 : la journée est réussie si le temps suffit, avec un incident et
un abus au plus. Tous les messages piégés portent un indice de doute ; quelques messages normaux aussi (`trompeurs`).

**Première version** : 4 pièges, 2 trompeurs, 24 unités de temps. L'épreuve « gagner sans savoir » fait imaginer un
raccourci : signaler tout ce qui paraît louche, sans jamais vérifier. Le pari : seul le joueur attentif réussit
(plus de 80 %), les autres restent sous 20 %.

| Profil | Première version | Version corrigée |
|---|---|---|
| Attentif : vérifie s'il voit un indice | 94 % [90 à 97] | 92 % [87 à 95] |
| Raccourci : signale s'il voit un indice | **18 % [13 à 24]** | 0 % [0 à 3] |
| Hasard | 10 % [7 à 15] | 12 % [8 à 17] |
| Pressé : traite tout | 0 % [0 à 2] | 0 % [0 à 2] |
| Méfiant : vérifie tout | 0 % [0 à 2] | 0 % [0 à 2] |

Le raccourci réussissait presque une journée sur cinq, avec un intervalle à cheval sur la limite. Correction : 4
trompeurs au lieu de 2, et 28 unités de temps pour que l'attentif garde sa marge. Un doute ne suffit plus : il faut
vérifier, ce qui est exactement l'objectif.

**Limites** : le profil attentif est supposé voir neuf indices sur dix ; un vrai débutant en verra moins. Le hasard passe
encore une fois sur huit environ : une seule journée réussie ne prouve donc rien, il en faut plusieurs.

## 2. Le solo (ludique)

**Ressenti** : hésiter entre assurer et tenter. **Décision centrale** : prolonger son solo ou s'arrêter à temps.
Aucune partie pédagogique, et rien à y ajouter.

**Règles.** R1 : deux musiciens jouent à tour de rôle ; le premier à `but` (60) gagne. R2 : à son tour, on lance un dé
autant de fois que l'on veut ; chaque résultat s'ajoute au solo, que l'on encaisse en s'arrêtant. R3 : un 1 est une
fausse note, le solo est perdu et le tour finit. C'est la base de Pig, un jeu de dés traditionnel.
R4, proposée pour la varier : **la reprise**. Le solo perdu reste en l'air ; le prochain qui encaisse le récupère en plus.

**Pari** : aucun style ne domine, chacun gagne entre 40 et 60 %.

| Style (s'arrête à) | Sans la reprise | Avec la reprise |
|---|---|---|
| Prudent (8) | **31 % [26 à 36]** | 52 % [47 à 57] |
| Mesuré (18) | 59 % [56 à 63] | 56 % [52 à 60] |
| Audacieux (32) | 60 % [55 à 64] | 42 % [37 à 47] |

Sans la reprise, jouer prudent est une erreur. Avec elle, le prudent profite des fausses notes des autres et les trois
styles se rapprochent. Seul le prudent est nettement dans la cible ; les deux autres restent « pas nets » avec 200
graines. **Limites** : ces styles ne changent jamais d'avis selon le score, et rien ici ne dit si le jeu est amusant.

## 3. Un jeu déjà écrit : 2048

Relevé de quelques règles de [2048](https://github.com/gabrielecirulli/2048) (licence MIT), comme si l'on demandait
d'en changer le rythme. Il n'y a pas de document de règles, seulement deux phrases sur la page du jeu.

| Règle | Page | Code (js/game_manager.js) | État |
|---|---|---|---|
| Deux tuiles égales fusionnent | « when two tiles with the same number touch » | move : seulement si le coup pousse l'une contre l'autre | contradictoire : se toucher ne suffit pas |
| Une fusion rapporte la valeur obtenue | rien | move, `score` | seulement dans le code |
| Une tuile née d'une fusion ne refusionne pas dans le même coup | rien | move, `mergedFrom` | seulement dans le code |
| Une nouvelle tuile vaut 2 (90 %) ou 4 (10 %) | rien | addRandomTile | seulement dans le code |
| Atteindre 2048 gagne | « get to the 2048 tile » | move, `won` | d'accord |

Ce que le relevé apporte avant toute proposition : la part de 4 est la valeur la plus simple à régler, mais elle n'a pas
de nom et le tirage utilise `Math.random()`, donc une partie ne peut pas être rejouée à l'identique. Pour mesurer un
changement, il faut d'abord un hasard à graine. Rien n'a été modifié ni renommé.
