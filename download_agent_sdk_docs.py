#!/usr/bin/env python3
"""Download Anthropic Agent SDK documentation."""

import os
import requests
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor, as_completed

BASE_URL = "https://platform.claude.com"

# (remote_path, local_path) - local_path is relative to output_dir
DOCS = [
    ("/docs/en/agent-sdk/overview", "docs/en/agent-sdk/overview.md"),
    ("/docs/en/agent-sdk/quickstart", "docs/en/agent-sdk/quickstart.md"),
    ("/docs/en/agent-sdk/typescript", "docs/en/agent-sdk/typescript.md"),
    ("/docs/en/agent-sdk/typescript-v2-preview", "docs/en/agent-sdk/typescript-v2-preview.md"),
    ("/docs/en/agent-sdk/python", "docs/en/agent-sdk/python.md"),
    ("/docs/en/agent-sdk/migration-guide", "docs/en/agent-sdk/migration-guide.md"),
    # Guides -> goes into guides/ subdirectory
    ("/docs/en/agent-sdk/streaming-vs-single-mode", "docs/en/agent-sdk/guides/streaming-vs-single-mode.md"),
    ("/docs/en/agent-sdk/permissions", "docs/en/agent-sdk/guides/permissions.md"),
    ("/docs/en/agent-sdk/hooks", "docs/en/agent-sdk/guides/hooks.md"),
    ("/docs/en/agent-sdk/sessions", "docs/en/agent-sdk/guides/sessions.md"),
    ("/docs/en/agent-sdk/file-checkpointing", "docs/en/agent-sdk/guides/file-checkpointing.md"),
    ("/docs/en/agent-sdk/structured-outputs", "docs/en/agent-sdk/guides/structured-outputs.md"),
    ("/docs/en/agent-sdk/hosting", "docs/en/agent-sdk/guides/hosting.md"),
    ("/docs/en/agent-sdk/secure-deployment", "docs/en/agent-sdk/guides/secure-deployment.md"),
    ("/docs/en/agent-sdk/modifying-system-prompts", "docs/en/agent-sdk/guides/modifying-system-prompts.md"),
    ("/docs/en/agent-sdk/mcp", "docs/en/agent-sdk/guides/mcp.md"),
    ("/docs/en/agent-sdk/custom-tools", "docs/en/agent-sdk/guides/custom-tools.md"),
    ("/docs/en/agent-sdk/subagents", "docs/en/agent-sdk/guides/subagents.md"),
    ("/docs/en/agent-sdk/slash-commands", "docs/en/agent-sdk/guides/slash-commands.md"),
    ("/docs/en/agent-sdk/skills", "docs/en/agent-sdk/guides/skills.md"),
    ("/docs/en/agent-sdk/cost-tracking", "docs/en/agent-sdk/guides/cost-tracking.md"),
    ("/docs/en/agent-sdk/todo-tracking", "docs/en/agent-sdk/guides/todo-tracking.md"),
    ("/docs/en/agent-sdk/plugins", "docs/en/agent-sdk/guides/plugins.md"),
]


def download_doc(doc: tuple[str, str], output_dir: Path) -> tuple[str, bool, str]:
    """Download a single doc. Returns (path, success, message)."""
    remote_path, local_rel_path = doc
    url = f"{BASE_URL}{remote_path}.md"
    local_path = output_dir / local_rel_path
    
    try:
        resp = requests.get(url, timeout=30)
        resp.raise_for_status()
        
        local_path.parent.mkdir(parents=True, exist_ok=True)
        local_path.write_text(resp.text, encoding="utf-8")
        return (remote_path, True, f"✓ {local_path}")
    except Exception as e:
        return (remote_path, False, f"✗ {remote_path}: {e}")


def main():
    output_dir = Path("agent-sdk-docs")
    print(f"Downloading {len(DOCS)} docs to {output_dir}/\n")
    
    with ThreadPoolExecutor(max_workers=5) as executor:
        futures = {executor.submit(download_doc, doc, output_dir): doc for doc in DOCS}
        
        success = 0
        for future in as_completed(futures):
            path, ok, msg = future.result()
            print(msg)
            if ok:
                success += 1
    
    print(f"\nDone: {success}/{len(DOCS)} downloaded")


if __name__ == "__main__":
    main()
