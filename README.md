# Anthropic Agent SDK Documentation

Unofficial mirror of the [Claude Agent SDK docs](https://platform.claude.com/docs/en/agent-sdk/overview) in markdown format.

Anthropic doesn't offer a clean way to download these, but each doc page has a `.md` version available at the same URL with `.md` appended. This repo just grabs all of them and organizes them properly.

## Structure

```
docs/en/agent-sdk/
├── overview.md
├── quickstart.md
├── typescript.md
├── typescript-v2-preview.md
├── python.md
├── migration-guide.md
└── guides/
    ├── streaming-vs-single-mode.md
    ├── permissions.md
    ├── hooks.md
    ├── sessions.md
    ├── file-checkpointing.md
    ├── structured-outputs.md
    ├── hosting.md
    ├── secure-deployment.md
    ├── modifying-system-prompts.md
    ├── mcp.md
    ├── custom-tools.md
    ├── subagents.md
    ├── slash-commands.md
    ├── skills.md
    ├── cost-tracking.md
    ├── todo-tracking.md
    └── plugins.md
```

## Updating

Run `download_agent_sdk_docs.py` to re-fetch everything. Requires `requests`.

```bash
pip install requests
python download_agent_sdk_docs.py
```

## Why

Useful for:
- Offline reading
- Feeding into LLMs/RAG systems
- Grepping through docs locally
- Version tracking (if Anthropic updates things)

## License

The documentation content belongs to Anthropic. This repo is just a convenience mirror.
