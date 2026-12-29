# Adaptateurs par modèle

L'écosystème est indépendant du modèle : un agent = un prompt + le protocole JSON.
L'adaptateur est la seule pièce à changer selon l'outil utilisé.

| Environnement | Adaptateur |
|---|---|
| Vibe (ce chat) | Ouvrir une conversation par agent, coller son prompt système, donner les fichiers de contexte. L'orchestrateur est la conversation principale. |
| Claude Code | CLAUDE.md renvoie à l'orchestrateur ; .claude/agents est un lien vers agents/, donc chaque agent est un sous-agent sans copie à maintenir. |
| Gemini / GPT | Coller le prompt système de l'agent dans une GEM (Gemini) ou un GPT custom, avec docs/conventions.md en connaissance jointe. |
| Automatique (script) | Un petit script Python/TS : fonction run(agent_prompt, message_json, tools) -> réponse, un module par API. |

## Règles pour rester portable

1. Ne jamais mettre d'instructions spécifiques à un modèle dans les prompts d'agents.
   L'en-tête name / description de chaque agent est une simple fiche d'identité ; les autres outils peuvent l'ignorer.
2. Le protocole JSON est la seule interface : toute sortie non conforme est rejetée par l'orchestrateur.
3. La mémoire projet vit dans le dépôt (docs/), jamais dans l'historique d'un chat.
4. Les modèles puissants pour l'architecture et la review ; un modèle économique suffit pour les tâches répétitives (import, tickets).
