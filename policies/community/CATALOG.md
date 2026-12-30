# Community Policy Pack Catalog

This catalog lists every policy pack in [`policies/community/`](README.md), who wrote it, and where it came from. It's here so each contributor gets credit for their pack and so anyone who reuses a pack can point back to the exact version they used.

**Catalog version:** 1.0.0 (updated December 29, 2026). The same list is available as machine-readable JSON in [`catalog.json`](catalog.json).

The catalog version goes up when the list or its format changes. It is separate from the package version in `pyproject.toml`.

## Packs

| Pack | Purpose | Author | Added in | First release |
| --- | --- | --- | --- | --- |
| [MCP file-access policy](mcp-file-access.md) (`mcp-file-access-demo`) | Agents that read, write or delete files through MCP filesystem tools, or through any tool that touches local files, secrets or source control | Sudheer Kumar Vallandas (@sudheervallandas) | Commit [`c2d9f60`](https://github.com/sudheervallandas/predict-then-compile/commit/c2d9f60), Dec 22, 2026 | [v2.5.0](https://github.com/sudheervallandas/predict-then-compile/releases/tag/v2.5.0) |
| [SQL agent policy](sql-agent.md) (`sql-agent-demo`) | AI agents that query databases, retrieve records, and insert, update or delete data | Sagnik Banerjee (@Sagnik1315) | [#45](https://github.com/sudheervallandas/predict-then-compile/pull/45), Dec 24, 2026 | [v2.5.0](https://github.com/sudheervallandas/predict-then-compile/releases/tag/v2.5.0) |
| [Email and messaging agent policy](email-agent.md) (`email-agent-demo`) | AI agents that draft, send, reply to, forward or archive emails and chat messages on behalf of a user | Shubham Mohite (@Shubham-Mohite7) | [#57](https://github.com/sudheervallandas/predict-then-compile/pull/57), Dec 25, 2026 | [v2.5.0](https://github.com/sudheervallandas/predict-then-compile/releases/tag/v2.5.0) |
| [Calendar and scheduling agent policy](calendar-agent.md) (`calendar-agent-demo`) | AI agents that create, invite attendees to, reschedule, cancel or share details of calendar meetings on behalf of a user | Flávio Martil (@flaviomartil) | [#98](https://github.com/sudheervallandas/predict-then-compile/pull/98), Dec 29, 2026 | [v2.5.0](https://github.com/sudheervallandas/predict-then-compile/releases/tag/v2.5.0) |

Authors are named as on their GitHub profiles, with the handle added. `catalog.json` also keeps each pack's `Author` line exactly as written, in the `as_written` field. The MCP file-access pack came in with the template and validation test in commit `c2d9f60`, not through a pull request.

All four packs first shipped in [v2.5.0](https://github.com/sudheervallandas/predict-then-compile/releases/tag/v2.5.0), released on December 29, 2026.

All packs are demonstrations, not compliance standards. See the [community policy packs README](README.md) for what that means and how to run a pack.

## How to cite

If you use or build on a pack, please credit its author and name the version you used. For example:

> Shubham Mohite, "Email and messaging agent policy", Predict-then-Compile Community Policy Pack Catalog, https://github.com/sudheervallandas/predict-then-compile/blob/main/policies/community/email-agent.md

To point at a fixed snapshot, link the file at a release tag or commit instead of `main`, for example `https://github.com/sudheervallandas/predict-then-compile/blob/<tag-or-commit>/policies/community/email-agent.md`.

If you use the library itself, please also cite it as described in [`CITATION.cff`](../../CITATION.cff).

## How to add a pack

1. Follow [Contribute a pack in 5 minutes](README.md#contribute-a-pack-in-5-minutes) in the community README: copy [`TEMPLATE.md`](TEMPLATE.md), fill it in, and put your own name or handle on the `Author` line.
2. Add your pack to the table in [`README.md`](README.md).
3. Add a row for it at the bottom of the table above, and a matching entry at the end of [`catalog.json`](catalog.json). Leave "First release" as "Not released yet" (`null` in the JSON) until the pack ships in a release.
4. Run `pytest tests/test_community_policies.py`. It checks that every pack loads with strict validation, and that the catalog lists exactly the packs in this folder with the same policy id and author line.
5. Open a pull request. In the "Added in" column, write "This pull request" for now; the number gets filled in once it's merged.

If you'd rather not edit the catalog yourself, say so in the pull request. The catalog test will fail until the entry is added, so it gets added before the pull request is merged.
