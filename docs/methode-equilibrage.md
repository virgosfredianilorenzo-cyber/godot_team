# Méthode d'équilibrage

Méthode suivie par agent-equilibrage, pour un jeu ludique ou pédagogique, Godot ou web.
Équilibrer ne veut pas dire tout égaliser : on compare le jeu à la cible choisie par Lorenzo.

## 1. Choisir quoi mesurer

Partir d'une question (« ce niveau est-il trop dur ? ») et fixer la cible avec Lorenzo avant la première mesure.
Le tableau « Paris à vérifier » du GDD, s'il existe, donne la question, les profils et la cible
(docs/methode-conception.md, partie 7).

| Type de jeu | Ce que l'on compare | Mesures utiles | Comment les obtenir |
|---|---|---|---|
| Affrontement, stratégie, cartes | camps, decks, unités | victoires, écart de score, durée, effet de la place | IA contre IA |
| Solo à niveaux, réflexion | niveaux, dans l'ordre | réussite, essais, durée | solveur ou IA, puis joueurs |
| Action, plateforme | niveaux, ennemis, armes | échecs par endroit, durée, vie restante | joueurs ; un robot vérifie seulement ce qui est faisable |
| Gestion, jeu incrémental | stratégies d'achat | ressources dans le temps, attente, blocages | simulation de plusieurs stratégies |
| Hasard, butin, roguelike | objets, combinaisons | dispersion des résultats, pire série, usage | grand nombre de tirages |
| Narratif à choix | chemins, fins | fins atteintes, impasses, choix jamais pris | parcours de tous les chemins |
| Pédagogique | questions, situations, aides | réussite au premier essai, progrès, aide demandée | vrais apprenants |
| Coopératif, multijoueur | rôles, tailles d'équipe | réussite par taille, contribution de chaque rôle | IA, puis groupes de joueurs |

Trois questions valent pour tous les jeux :
- Une option domine-t-elle toutes les autres ?
- Une option ne sert-elle jamais ? Mesurer son usage autant que son résultat.
- La difficulté progresse-t-elle comme prévu, pour chaque profil de joueur ?

**Jeu pédagogique :** réussir la partie ne prouve pas l'apprentissage. Vérifier avec agent-pedagogie que la
stratégie gagnante est bien le comportement à apprendre : simuler un joueur qui répond au hasard ou clique
vite, il ne doit pas réussir. Il n'existe pas de taux de réussite idéal valable partout. La « règle des
85 % » vient de tâches à deux réponses et de modèles d'apprentissage précis ([Wilson et al., 2019](https://pmc.ncbi.nlm.nih.gov/articles/PMC6831579/)).

## 2. Préparer la mesure

1. **Travailler sur une copie**, à une version notée (commit). Le jeu n'est pas modifié. Sur un jeu existant,
   suivre ses règles.
2. **Appeler les vraies règles du jeu**, sans interface. Ne jamais les réécrire dans la simulation :
   script `--headless` pour Godot, moteur sans DOM lancé par Node pour le web.
3. **Fixer la graine du hasard**, puis vérifier que la même graine redonne la même partie.
4. **Choisir les profils** : au hasard (plancher), débutant, prudent, optimisé. Un réglage bon pour l'un
   peut être mauvais pour l'autre.
5. **Écrire ce que l'IA ne sait pas jouer.** Une option que l'IA ignore paraît faible sans l'être.
   Ces limites figurent dans le rapport.
6. **Prévoir un arrêt** (tours ou durée maximum) et compter à part les parties qui l'atteignent.

Si les règles ne se lancent pas sans interface, demander cette séparation à agent-gameplay-system ou
agent-jeu-web, ou passer directement au test avec des joueurs (partie 6).

## 3. Mesurer sans se tromper

1. **Commencer petit** : une ou deux graines pour vérifier le script, puis une dizaine.
2. **Échanger les places.** Jouer chaque affiche dans les deux sens, sur la même graine : commencer, finir
   ou tenir le rôle du rival peut peser plus que l'option comparée. À trois joueurs ou plus, faire tourner
   toutes les places. Ajouter quelques parties entre options identiques : elles isolent l'effet de la place.
3. **Relever un écart, pas seulement gagné ou perdu** : score, vie, ressources, temps. Il montre plus tôt une
   différence et dit si la victoire est courte ou écrasante.
4. **Garder les mêmes graines** pour toutes les variantes, afin de comparer des situations identiques.
5. **Regarder l'incertitude.** Répéter une graine n'apporte pas autant qu'en ajouter une nouvelle.
   - Intervalle entièrement dans la cible ou hors d'elle : on peut conclure.
   - Intervalle à cheval : dire « pas net » et doubler les graines, seulement si la décision en dépend.
   - Toujours pas net après deux doublements : s'arrêter et le dire, l'écart est sans doute petit.

## 4. Chercher la cause

1. Repérer dans les parties **quand** l'écart se creuse, puis formuler une cause possible.
2. **Changer une seule chose à la fois**, sur la copie. Pour vérifier une cause, retirer complètement
   l'avantage soupçonné : si l'écart disparaît, la cause est trouvée.
3. Essayer ensuite deux à quatre réglages plus doux, qui gardent le caractère de l'option.
4. Regarder l'effet sur **toutes** les options : corriger l'une peut en rendre une autre dominante.
5. **Confirmer le réglage retenu sur des graines nouvelles.** Le meilleur de plusieurs essais paraît
   toujours un peu meilleur qu'il n'est.

Une règle modifiée sur la copie sert à comprendre. Si la meilleure solution est une règle et non une valeur,
la transmettre à agent-game-design et le dire clairement à Lorenzo.

## 5. Outil de bilan

Le script de simulation du jeu écrit un CSV, avec une ligne par option évaluée et par partie :

```csv
variante,graine,partie,profil,option,place,reussite,mesure
base,1,1,prudent,rouge,premier,1,12
base,1,1,prudent,bleu,second,0,-12
base,1,2,prudent,bleu,premier,1,3
base,1,2,prudent,rouge,second,0,-3
```

- `profil`, `place` et `mesure` sont facultatifs. `partie` est unique pour une graine donnée.
- En solo, une ligne par partie : `option` est le niveau ou la question, `reussite` vaut 1 si c'est réussi.
- Pour l'usage, une ligne par option disponible : `reussite` vaut 1 si elle a été choisie.
- Avec de vrais joueurs, `graine` est un numéro anonyme de joueur.

```bash
python3 tools/bilan_equilibrage.py resultats.csv --cible 40-60 --reference base
```

Le bilan donne, par variante et par profil, la réussite et la mesure de chaque option avec leur intervalle
à 95 %, l'effet de la place, l'écart avec la référence et la position par rapport à la cible.

## 6. Quand il faut de vrais joueurs

L'action, l'apprentissage et le plaisir ne se mesurent pas par simulation. Préparer un protocole court :
la question, le public, ce que l'on observe, la consigne identique pour tous et la grille à remplir.
Avec peu de joueurs, chercher les blocages et ne pas conclure sur des pourcentages. Pas de donnée
personnelle : un numéro suffit. agent-experience-joueur juge le plaisir et la compréhension.

## 7. Rendre compte

Une page dans le dépôt du jeu, avec dans l'ordre :
1. **La réponse** à la question posée, en une phrase.
2. **Les mesures** : version du jeu, nombre de graines et de parties, tableau avec intervalles.
3. **La cause**, et l'essai qui la montre.
4. **Deux ou trois réglages** avant et après, avec une recommandation. Lorenzo choisit.
5. **Les limites** : ce que l'IA ne joue pas, ce qui reste « pas net ».
6. **De quoi relancer** : script, commande, graines, résultats bruts.

Une mesure ne vaut que pour la version mesurée. **Si une règle change, remesurer** avant de réutiliser les
chiffres ; la cause trouvée reste seulement une piste.
