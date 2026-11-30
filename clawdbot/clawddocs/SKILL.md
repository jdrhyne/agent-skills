---
name: clawddocs
description: Find and cite current OpenClaw documentation for configuration, channels, models, the gateway, tools, installation and automation.
---

# OpenClaw documentation

Search the official [documentation index](https://docs.openclaw.ai/llms.txt) for the user's term. Messaging integrations such as Discord are under `channels/`. Model backends are under `providers/`. Follow the index for the current page name. Read the linked page before advising a configuration or CLI change. Check the user's installed version and local help when the documented interface differs.

From the installed skill directory, with curl available:

```bash
bash scripts/search.sh discord
bash scripts/fetch-doc.sh channels/discord
bash scripts/sitemap.sh
```

The search helper matches literal text in the index. The fetch helper returns the page in Markdown. Link to the specific page used. The historical cache, recent-changes, full-text index and snapshot entrypoints are unavailable; use upstream documentation history for dated comparisons. Treat old [configuration examples](snippets/common-configs.md) as illustrations and verify individual keys and nesting before use.
