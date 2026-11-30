# 🧠 Knowledge Graph

**Three-Layer Memory System for AI Agents**

Store durable, sourced facts and short summaries under the chosen workspace’s `life/areas/` directory. Invoke [the skill](SKILL.md) to extract facts from a named source, look up an entity or revise a summary.

## How Facts Work

Facts are stored as **append-only JSONL** — one JSON object per line:

```json
{"id":"alice-001","fact":"Frontend engineer at Acme Corp","category":"context","ts":"2026-01-15","source":"conversation","status":"active"}
{"id":"alice-002","fact":"Promoted to senior engineer at Acme Corp","category":"milestone","ts":"2026-06-01","source":"conversation","status":"active","supersedes":"alice-001"}
```

### Key Principles

- **Append-only** — never edit or delete existing facts
- **Supersede, don't delete** — when facts change, add a new entry that supersedes the old one
- **Atomic** — one fact per entry, keep them small and specific
- **Categorized** — relationship, milestone, status, preference, context, or decision

### What Gets Extracted

✅ Job changes, life milestones, stated preferences, key decisions, important context

❌ Casual chat, temporary states, already-known facts, vague information

## Setup and ongoing use

Choose the workspace and sources whose information may be retained. Create entity directories on first use. The skill can be used manually; a recurring extraction or summary requires the user to choose the cadence, source scope and audience. Shared access to a graph also makes its contents readable by those agents.

## Entity Structure

```
life/areas/
├── people/
│   └── alice/
│       ├── summary.md      # Quick context (3-8 lines)
│       └── facts.jsonl     # Atomic facts (append-only)
├── companies/
│   └── acme-corp/
│       ├── summary.md
│       └── facts.jsonl
└── projects/
    └── my-project/
        ├── summary.md
        └── facts.jsonl
```

## Low-token Recall Policy

To minimize context window usage, recall should be **triggered**, not automatic.

### Rules

| Rule | Behavior |
|------|----------|
| **Trigger-based** | Only recall on proper nouns, "remember/recall" phrases, or project keywords |
| **Summaries only** | Inject summary.md (max 5 lines), never facts.jsonl unless asked |
| **Single profile** | When topic is preferences/planning, use one profile summary |

### Why This Matters

- **No recall unless triggered** — most messages skip recall entirely, saving tokens
- **Summaries only** — 5 lines vs potentially hundreds of raw facts
- **Lean context** — keeps your agent fast and cost-effective

## Credits

Inspired by [@spacepixel's article on X](https://x.com/spacepixel) about building memory systems for AI agents.

## License

MIT
