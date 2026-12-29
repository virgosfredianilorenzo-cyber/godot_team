# Vérificateur mécanique (à brancher en CI ou après chaque agent)

Le modèle peut se tromper, ces vérifications, non. L'orchestrateur les lance après chaque livrable.

```bash
# 1. Le projet s'ouvre et les scripts compilent
godot --headless --check-only --script scripts/<fichier>.gd

# 2. Format
gdformat --check scripts/

# 3. Tests
godot --headless -s addons/gdUnit4/bin/GdUnitCmdTool.gd -a tests/

# 4. Imports valides (répertoire du projet)
godot --headless --import --path .
```

## Critères de rejet automatique
- Un fichier listé dans deliverables qui n'existe pas.
- Un script .gd qui ne compile pas.
- Un échec de test gdUnit.
- Un asset référencé mais absent du dépôt.

En cas d'échec, l'orchestrateur renvoie à l'agent le message d'erreur exact, sans le résumer.
