#!/usr/bin/env python3
"""Launcher for the predict-then-compile Claude plugins.

Runs the copy of predict-then-compile in the vendor/ folder next to this file,
so it needs Python 3.9 or newer and nothing else: no pip install, no network.

    python3 ptc_plugin.py audit-mcp [config ...] [--json] [--policy NAME_OR_PATH]
    python3 ptc_plugin.py hook --host claude          (hook event on stdin)
    python3 ptc_plugin.py discover [--json]          (find local MCP config files)

In hook mode, an optional policy path is read from
CLAUDE_PLUGIN_OPTION_POLICY_FILE, which Claude Code sets from the hook plugin's
"policy_file" option.
"""

from __future__ import annotations

import json
import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
VENDOR = HERE / "vendor"

if sys.version_info < (3, 9):
    sys.stderr.write("predict-then-compile plugin: Python 3.9 or newer is required.\n")
    sys.exit(1)

# The bundled pure-Python PyYAML comes first so behaviour doesn't depend on
# whatever happens to be installed on the machine.
# Don't leave __pycache__ folders in the installed plugin.
sys.dont_write_bytecode = True
sys.path.insert(0, str(VENDOR))


def _project_dir() -> Path:
    value = os.environ.get("CLAUDE_PROJECT_DIR")
    return Path(value) if value else Path.cwd()


def discover() -> list[dict[str, str]]:
    """Return MCP config files that exist, without reading their contents."""
    project = _project_dir()
    home = Path.home()
    candidates = [
        (project / ".mcp.json", "project MCP servers (Claude Code)"),
        (project / ".cursor" / "mcp.json", "project MCP servers (Cursor)"),
        (home / ".claude.json", "user and per-project MCP servers (Claude Code)"),
        (home / ".cursor" / "mcp.json", "user MCP servers (Cursor)"),
        (home / "Library" / "Application Support" / "Claude" / "claude_desktop_config.json",
         "Claude Desktop (macOS)"),
        (home / ".config" / "Claude" / "claude_desktop_config.json", "Claude Desktop (Linux)"),
    ]
    appdata = os.environ.get("APPDATA")
    if appdata:
        candidates.append((Path(appdata) / "Claude" / "claude_desktop_config.json",
                           "Claude Desktop (Windows)"))
    found = []
    seen = set()
    for path, label in candidates:
        try:
            if path.is_file():
                key = str(path.resolve())
                if key in seen:
                    continue
                seen.add(key)
                found.append({"path": str(path), "what": label})
        except OSError:
            continue
    return found


def run_discover(argv: list[str]) -> int:
    found = discover()
    if "--json" in argv:
        json.dump({"configs": found}, sys.stdout, indent=2)
        sys.stdout.write("\n")
        return 0
    if not found:
        print("No MCP config files found in this project or in the usual user locations.")
        return 0
    print("MCP config files found:")
    for item in found:
        print(f"- {item['path']}  ({item['what']})")
    return 0


def run_hook(argv: list[str]) -> int:
    from predict_then_compile.hooks import main as hook_main

    args = list(argv)
    policy = os.environ.get("CLAUDE_PLUGIN_OPTION_POLICY_FILE", "").strip()
    if policy and "--policy" not in args and not any(a.startswith("--policy=") for a in args):
        args += ["--policy", os.path.expanduser(policy)]
    if "--host" not in args and not any(a.startswith("--host=") for a in args):
        args += ["--host", "claude"]
    return hook_main(args)


def main(argv: list[str]) -> int:
    if not argv or argv[0] in ("-h", "--help"):
        print(__doc__.strip())
        return 0
    command, rest = argv[0], argv[1:]
    if command == "discover":
        return run_discover(rest)
    if command == "hook":
        return run_hook(rest)
    if command == "audit-mcp":
        from predict_then_compile.audit_mcp import main as audit_main

        return audit_main(rest)
    sys.stderr.write(f"predict-then-compile plugin: unknown command {command!r}. "
                     "Use audit-mcp, hook, or discover.\n")
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
