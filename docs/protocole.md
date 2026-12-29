# Protocole d'échange orchestrateur <-> agent

Tout échange passe par deux messages JSON. Aucun agent ne dépend d'un modèle ou d'un framework.

## Requête de l'orchestrateur vers l'agent

```json
{
  "task_id": "t-2027-001",
  "agent": "agent-gameplay-system",
  "task": "Ajouter un système de sauvegarde JSON des positions et de l'inventaire",
  "context_files": ["docs/conventions.md", "scripts/player/player.gd"],
  "constraints": [
    "GDScript 4, typé",
    "Un autoload SaveManager, pas de singleton custom",
    "Ne pas modifier la scène player.tscn"
  ],
  "output_dir": "scripts/save/"
}
```

## Réponse de l'agent

```json
{
  "task_id": "t-2027-001",
  "status": "done | blocked | needs_input",
  "deliverables": ["scripts/save/save_manager.gd", "tests/save_test.gd"],
  "files_modified": ["scripts/save/save_manager.gd", "project.godot"],
  "summary": "Sauvegarde JSON en autoload, slot unique, test gdUnit fourni.",
  "questions": [],
  "risks": ["La sauvegarde ne couvre pas encore les ennemis."]
}
```

## Règles

1. status needs_input : l'agent pose ses questions AVANT de travailler, jamais après.
2. L'orchestrateur ne fait pas confiance au summary : il lit les deliverables réels
   et lance le vérificateur (validators/).
3. En cas d'échec de validation, l'orchestrateur renvoie à l'agent le message d'erreur exact.
4. Les fichiers de contexte sont toujours minimaux : conventions + fichiers concernés seulement.
