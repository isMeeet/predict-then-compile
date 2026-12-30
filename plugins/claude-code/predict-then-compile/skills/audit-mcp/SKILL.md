---
name: audit-mcp
description: Audit MCP server config files (Claude Code .mcp.json and its user config file, Claude Desktop claude_desktop_config.json, Cursor mcp.json) for plain-text secrets, unpinned npx/uvx/pipx packages, broad folder access, plain-http remote servers, and servers started through a shell. Use when the user asks to audit, check, or review their MCP config or MCP server setup.
argument-hint: "[config file ...]"
---

# Audit MCP configs

Run the bundled `audit-mcp` checker and explain what it found. It only reads config files. It never starts a server, never uses the network, and never prints secret values.

The checker is `scripts/ptc_plugin.py` in this skill's folder. In Claude Code and Cowork, that's `${CLAUDE_SKILL_DIR}/scripts/ptc_plugin.py`. If `${CLAUDE_SKILL_DIR}` isn't filled in, as in chat on claude.ai, use `scripts/ptc_plugin.py` relative to this file.

## Steps

1. Work out which files to check.
   - If the user named one or more config files (arguments: `$ARGUMENTS`), use those.
   - If the user pasted config contents instead of a path, save them to a temporary file such as `mcp-config-to-audit.json` in the working folder, audit that file, and tell the user you did.
   - If the user asked to see an example, use the bundled sample in `${CLAUDE_SKILL_DIR}/examples/SAMPLE.md`. Copy the JSON block from that file into a temporary file such as `sample-config.json` in the working folder, and audit that file.
   - Otherwise list the usual locations:

     ```bash
     python3 "${CLAUDE_SKILL_DIR}/scripts/ptc_plugin.py" discover
     ```

     If `python3` isn't found, try `python` or `py -3`. Python 3.9 or newer is required.

2. Run the audit on the files that exist:

   ```bash
   python3 "${CLAUDE_SKILL_DIR}/scripts/ptc_plugin.py" audit-mcp <file> [<file> ...]
   ```

   If no config files were found, say so and ask for a path. In chat on claude.ai the sandbox can't see the user's machine, so ask them to upload or paste the config.

3. Show the output as printed, then summarize in plain words:
   - which servers came back `Abstain / Block` or `Request Human Approval`, and why (the notes under each server);
   - a concrete fix for each finding, such as pinning an `npx` package to an exact version, moving a token out of the file into an environment variable reference, narrowing a folder from `/home/dev` to the project folder, or switching a remote server to `https://`.

## Rules

- Don't edit any config file unless the user asks you to.
- Don't print the value of a secret you see in a config. Refer to it by its key name only.
- The audit looks at how each server is set up and launched, not at what its tools do at runtime. Say so if the user asks whether a server is safe.
- To audit against another policy, add `--policy <bundled name or path>`. To save an editable copy of the starter policy, run `python3 "${CLAUDE_SKILL_DIR}/scripts/ptc_plugin.py" audit-mcp --write-starter-policy my-policy.yaml`. It won't overwrite an existing file.
