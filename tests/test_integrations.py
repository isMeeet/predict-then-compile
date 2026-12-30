"""pre-commit hook and MegaLinter plugin for audit-mcp."""
from __future__ import annotations

import json
import re
import shutil
import sys
import subprocess
from pathlib import Path

import pytest
import yaml

from predict_then_compile import __version__
from predict_then_compile.mcp_check import main as check_main

ROOT = Path(__file__).resolve().parents[1]
HOOKS_FILE = ROOT / ".pre-commit-hooks.yaml"
DESCRIPTOR = (
    ROOT
    / "mega-linter-plugin-predict-then-compile"
    / "predict-then-compile.megalinter-descriptor.yml"
)

CLEAN = {"mcpServers": {"time": {"command": "uvx", "args": ["mcp-server-time==1.0.0"]}}}
FLAGGED = {
    "mcpServers": {
        "github": {
            "command": "npx",
            "args": ["-y", "@modelcontextprotocol/server-github@1.2.0"],
            "env": {"GITHUB_TOKEN": "ghp_examplePLACEHOLDERVALUE"},
        },
        "time": {"command": "uvx", "args": ["mcp-server-time==1.0.0"]},
    }
}

MCP_CONFIG_NAMES = [".mcp.json", "mcp.json", "claude_desktop_config.json", ".claude.json"]
OTHER_NAMES = ["package.json", "tsconfig.json", "mcp.json.bak", "xmcp.json", "data.json"]


def write(path: Path, data: dict) -> str:
    path.write_text(json.dumps(data), encoding="utf-8")
    return str(path)


@pytest.fixture
def clean(tmp_path):
    return write(tmp_path / "clean.mcp.json", CLEAN)


@pytest.fixture
def flagged(tmp_path):
    return write(tmp_path / ".mcp.json", FLAGGED)


# --- the check command -------------------------------------------------------


def test_check_exits_1_when_a_server_needs_a_look(flagged, capsys):
    assert check_main([flagged]) == 1
    out = capsys.readouterr().out
    assert "github: Abstain / Block" in out
    assert "ghp_examplePLACEHOLDERVALUE" not in out


def test_check_exits_0_when_every_server_proceeds(clean, capsys):
    assert check_main([clean]) == 0
    assert "0 of 1 servers need a look" in capsys.readouterr().out


def test_check_json_output_keeps_the_exit_code(clean, flagged, capsys):
    assert check_main(["--json", flagged]) == 1
    assert json.loads(capsys.readouterr().out)["flagged"] == 1
    assert check_main([clean, "--json"]) == 0
    assert json.loads(capsys.readouterr().out)["flagged"] == 0


def test_check_several_files_fails_if_any_is_flagged(clean, flagged, capsys):
    assert check_main([clean, flagged]) == 1
    assert check_main([clean, clean]) == 0
    capsys.readouterr()


def test_check_keeps_exit_2_on_errors(tmp_path, flagged, capsys):
    bad = tmp_path / "bad.mcp.json"
    bad.write_text("{not json", encoding="utf-8")
    assert check_main([str(tmp_path / "missing.mcp.json")]) == 2
    assert check_main([str(bad)]) == 2
    assert check_main([flagged, "--policy", "no-such-policy.yaml"]) == 2
    assert check_main([]) == 2
    capsys.readouterr()


def test_check_version_and_help_use_its_own_name(capsys):
    assert check_main(["--version"]) == 0
    assert capsys.readouterr().out.strip() == f"predict-then-compile-mcp-check {__version__}"
    with pytest.raises(SystemExit) as exc:
        check_main(["--help"])
    assert exc.value.code == 0
    assert "usage: predict-then-compile-mcp-check" in capsys.readouterr().out


def test_plain_audit_mcp_still_exits_0_when_flagged(flagged, capsys):
    from predict_then_compile.audit_mcp import main as audit_main

    assert audit_main([flagged]) == 0
    capsys.readouterr()


def test_console_script_is_installed():
    # The script sits next to the interpreter when the package is installed in a venv.
    exe = shutil.which("predict-then-compile-mcp-check") or shutil.which(
        "predict-then-compile-mcp-check", path=str(Path(sys.executable).parent)
    )
    if exe is None:
        pytest.skip("package is not installed, so the console script is not available")
    proc = subprocess.run([exe, "--version"], capture_output=True, text=True, check=False)
    assert proc.returncode == 0
    assert proc.stdout.startswith("predict-then-compile-mcp-check ")


# --- pre-commit --------------------------------------------------------------


def load_hook() -> dict:
    hooks = yaml.safe_load(HOOKS_FILE.read_text(encoding="utf-8"))
    assert isinstance(hooks, list) and len(hooks) == 1
    return hooks[0]


def test_pre_commit_hooks_manifest():
    hook = load_hook()
    assert hook["id"] == "audit-mcp"
    assert hook["language"] == "python"
    assert hook["entry"] == "predict-then-compile-mcp-check"
    assert hook.get("pass_filenames", True) is True
    pyproject = (ROOT / "pyproject.toml").read_text(encoding="utf-8")
    assert 'predict-then-compile-mcp-check = "predict_then_compile.mcp_check:main"' in pyproject


def test_pre_commit_file_pattern_matches_mcp_configs_only():
    hook = load_hook()
    pattern = re.compile(hook["files"])
    for name in MCP_CONFIG_NAMES:
        assert pattern.search(name), name
        assert pattern.search(f"configs/nested/{name}"), name
    assert pattern.search(".cursor/mcp.json")
    for name in OTHER_NAMES:
        assert not pattern.search(name), name


def test_pre_commit_entry_exit_codes_on_passed_filenames(clean, flagged, capsys):
    # pre-commit appends the matched file names to the entry.
    entry = load_hook()["entry"].split()
    assert entry == ["predict-then-compile-mcp-check"]
    assert check_main([clean]) == 0
    assert check_main([flagged]) == 1
    assert check_main([clean, flagged]) == 1
    capsys.readouterr()


# --- MegaLinter --------------------------------------------------------------


def load_descriptor() -> dict:
    return yaml.safe_load(DESCRIPTOR.read_text(encoding="utf-8"))


def test_megalinter_descriptor_location_and_name():
    # MegaLinter only loads plugin URLs under a mega-linter-plugin-* folder,
    # from a file ending in .megalinter-descriptor.yml.
    assert DESCRIPTOR.is_file()
    assert DESCRIPTOR.parent.name.startswith("mega-linter-plugin-")
    assert DESCRIPTOR.name.endswith(".megalinter-descriptor.yml")


def test_megalinter_descriptor_required_keys_and_command():
    d = load_descriptor()
    for key in ("descriptor_id", "descriptor_type", "linters"):
        assert key in d, key
    assert d["descriptor_type"] in {"language", "format", "tooling_format", "other"}
    assert d["descriptor_id"] == d["descriptor_id"].upper()
    (linter,) = d["linters"]
    assert linter["linter_name"]
    assert linter["cli_executable"] == "predict-then-compile-mcp-check"
    assert linter["cli_lint_mode"] == "list_of_files"
    assert set(linter["supported_cli_lint_modes"]) <= {"file", "project", "list_of_files"}
    runs = linter["install"]["dockerfile"]
    assert runs and all(line.startswith("RUN ") for line in runs)
    # The installed release must ship the check command.
    pinned = re.search(r"predict-then-compile==(\d+)\.(\d+)\.(\d+)", " ".join(runs))
    assert pinned, runs
    assert tuple(int(x) for x in pinned.groups()) >= (2, 5, 0)


def test_megalinter_file_names_regex_matches_mcp_configs_only():
    d = load_descriptor()
    # MegaLinter joins the patterns with | and uses fullmatch on the base name.
    joined = re.compile("|".join(d["file_names_regex"]))
    for name in MCP_CONFIG_NAMES:
        assert joined.fullmatch(name), name
    for name in OTHER_NAMES + ["foo.mcp.json"]:
        assert not joined.fullmatch(name), name
