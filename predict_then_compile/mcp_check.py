"""Check MCP client configs and exit 1 when a server needs a look.

    predict-then-compile-mcp-check .mcp.json
    predict-then-compile-mcp-check .mcp.json .cursor/mcp.json --policy my-policy.yaml

This is the command the pre-commit hook and the MegaLinter plugin run. It does
the same audit as `predict-then-compile audit-mcp` and prints the same report,
with one difference: it exits 1 when any server gets a decision other than
Proceed. pre-commit and MegaLinter treat a nonzero exit as a failed check, and
plain `audit-mcp` exits 0 after reporting findings.

Exit codes: 0 when every server is Proceed, 1 when at least one server needs a
look, 2 when a config or policy can't be read. It takes the same options as
`audit-mcp`, plus `--version`.
"""

from __future__ import annotations

import sys

from . import __version__
from .audit_mcp import main as audit_main


def main(argv: list[str] | None = None) -> int:
    argv = list(sys.argv[1:] if argv is None else argv)
    if argv == ["--version"]:
        print(f"predict-then-compile-mcp-check {__version__}")
        return 0
    return audit_main(argv, fail_on_flagged=True, prog="predict-then-compile-mcp-check")


if __name__ == "__main__":
    raise SystemExit(main())
