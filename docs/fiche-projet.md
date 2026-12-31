# Fiche projet (modèle)

Seul document de démarrage d'un jeu, Godot ou web. À copier dans docs/fiche-projet.md du dépôt du jeu et à remplir
avec Lorenzo avant tout développement. L'orchestrateur s'en sert pour choisir les agents et les conventions.
Laisser « à décider » plutôt que d'inventer ; une ligne sans objet se remplit par « aucun ».

## Le jeu
| Rubrique | Réponse |
|---|---|
| Titre provisoire | |
| Type | ludique / pédagogique / les deux |
| Public | |
| Ce que le joueur doit ressentir | |
| Ce que le joueur doit apprendre (si pédagogique) | |
| Genre et boucle de jeu en une phrase | |
| Durée d'une partie | |
| Taille du projet | essai / petit / moyen / ambitieux |
| Jeux de référence (3 au plus) | |
| Hors périmètre | |

## L'univers et le style
| Rubrique | Réponse |
|---|---|
| Univers et ton | |
| Place de l'histoire | aucune / ambiance / linéaire / à choix / dialogue comme mécanique |
| Rendu | 2D / 3D / mixte |
| Style visuel | |
| Musique et son | aucun / minimal / standard / riche, et ce que Lorenzo veut composer |

## La technique
| Rubrique | Réponse |
|---|---|
| Moteur | Godot / web, avec la raison |
| Plateformes | Linux / Windows / web / Android / LMS |
| Diffusion | privée / itch.io / LMS / autre |
| Suivi LMS | aucun / SCORM 1.2 / SCORM 2004 / xAPI |
| Langues | |
| Accessibilité | niveau attendu, besoins particuliers |
| Contraintes | temps, budget, interdits |

## Étapes
- [ ] Conception validée
- [ ] Prototype jouable, jugé
- [ ] Une partie complète et soignée
- [ ] Contenu complet
- [ ] Version prête à diffuser

Un petit jeu peut passer directement du prototype à la version complète.

## Choisir le moteur
- **Web** : module léger, accès immédiat dans un navigateur ou un LMS, interface surtout faite de textes, cartes ou choix.
- **Godot** : 3D riche, physique, animation, action en temps réel, version à installer.
- En cas de doute, prototyper la boucle de jeu dans le moteur le plus rapide à essayer.
Le choix est validé par Lorenzo et noté dans docs/decisions.md.
