"""Community policy packs in policies/community/ must be well formed and pass strict validation."""

from __future__ import annotations

import json
import re
from pathlib import Path

import pytest
import yaml

from predict_then_compile import PolicyCompiler

COMMUNITY_DIR = Path(__file__).resolve().parents[1] / "policies" / "community"
NOT_PACKS = {"README.md", "TEMPLATE.md", "CATALOG.md"}
YAML_BLOCK = re.compile(r"^```yaml\n(.*?)^```", re.S | re.M)
AUTHOR_LINE = re.compile(r"^\*\*Author:\*\*\s*(.+?)\s*$", re.M)
CATALOG_JSON = COMMUNITY_DIR / "catalog.json"


def _packs() -> list[Path]:
    if not COMMUNITY_DIR.is_dir():
        return []
    return sorted(p for p in COMMUNITY_DIR.glob("*.md") if p.name not in NOT_PACKS)


def test_community_folder_has_an_example_pack():
    assert _packs(), "policies/community/ should contain at least one policy pack"


@pytest.mark.parametrize("pack", _packs(), ids=lambda p: p.name)
def test_community_policy_pack_loads_strictly(pack: Path):
    text = pack.read_text(encoding="utf-8")
    blocks = YAML_BLOCK.findall(text)
    assert len(blocks) == 1, f"{pack.name}: expected exactly one ```yaml block, found {len(blocks)}"
    policy = yaml.safe_load(blocks[0])
    assert isinstance(policy, dict), f"{pack.name}: the yaml block must be a mapping"
    compiler = PolicyCompiler(policy)  # strict validation is on by default
    rules = policy.get("rules") or []
    assert rules, f"{pack.name}: a policy pack should have at least one rule"
    missing = [i for i, rule in enumerate(rules, 1) if not rule.get("id")]
    assert not missing, f"{pack.name}: rules without an id: {missing}"
    # The pack compiles a plain record without error.
    result = compiler.compile(1, ["No Material Harm"], ["No Material Risk"])
    assert result.policy_id == compiler.policy_id


def _catalog() -> dict:
    return json.loads(CATALOG_JSON.read_text(encoding="utf-8"))


def test_catalog_lists_exactly_the_packs_in_the_folder():
    listed = [entry["file"] for entry in _catalog()["packs"]]
    assert len(listed) == len(set(listed)), f"catalog.json lists a pack twice: {listed}"
    assert sorted(listed) == sorted(p.name for p in _packs()), (
        "catalog.json should list exactly the policy packs in policies/community/. "
        "See 'How to add a pack' in policies/community/CATALOG.md."
    )


def test_catalog_entries_match_the_pack_files():
    for entry in _catalog()["packs"]:
        text = (COMMUNITY_DIR / entry["file"]).read_text(encoding="utf-8")
        blocks = YAML_BLOCK.findall(text)
        policy_id = yaml.safe_load(blocks[0])["policy_id"]
        assert entry["policy_id"] == policy_id, f"{entry['file']}: catalog policy_id differs from the pack"
        author = AUTHOR_LINE.search(text)
        assert author, f"{entry['file']}: the pack has no **Author:** line"
        assert entry["author"]["as_written"] == author.group(1), (
            f"{entry['file']}: catalog author differs from the pack's Author line"
        )
        assert entry["name"] == text.splitlines()[0].lstrip("# ").strip(), (
            f"{entry['file']}: catalog name differs from the pack title"
        )


def test_catalog_markdown_links_every_listed_pack():
    catalog_md = (COMMUNITY_DIR / "CATALOG.md").read_text(encoding="utf-8")
    for entry in _catalog()["packs"]:
        assert f"]({entry['file']})" in catalog_md, f"CATALOG.md does not link {entry['file']}"
