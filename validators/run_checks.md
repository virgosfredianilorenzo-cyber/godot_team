# Vérificateur mécanique (à brancher en CI ou après chaque agent)

Le modèle peut se tromper, ces vérifications, non. L'orchestrateur les lance après chaque livrable.

Adapter au moteur de la fiche projet. GODOT désigne l'exécutable Godot de la machine : avec une
installation Steam, donner son chemin complet. Un outil absent est signalé, jamais compté comme réussi.

## Jeu Godot

```bash
# 1. Le projet s'ouvre et les scripts compilent
"$GODOT" --headless --check-only --script scripts/<fichier>.gd

# 2. Format
gdformat --check scripts/

# 3. Tests
"$GODOT" --headless -s addons/gdUnit4/bin/GdUnitCmdTool.gd -a tests/

# 4. Imports valides (répertoire du projet)
"$GODOT" --headless --import --path .
```

## Jeu web

```bash
# 1. Syntaxe (un fichier à la fois)
node --check src/<fichier>.js

# 2. Tests du moteur
node --test
```

## Critères de rejet automatique
- Un fichier listé dans deliverables qui n'existe pas.
- Un script .gd ou .js qui ne compile pas.
- Un échec de test gdUnit ou node --test.
- Un asset référencé mais absent du dépôt.

En cas d'échec, l'orchestrateur renvoie à l'agent le message d'erreur exact, sans le résumer.
