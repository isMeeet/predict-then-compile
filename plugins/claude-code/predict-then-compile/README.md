# Predict-then-Compile for Claude

Two read-only checks from [predict-then-compile](https://github.com/sudheervallandas/predict-then-compile), an open-source tool that turns a readable YAML policy into decisions about what an AI agent may do. Both run locally on bundled Python code.

**`/predict-then-compile:audit-mcp`** reads your MCP config files and points out the servers worth a second look. For each server it prints a decision (`Proceed`, `Request Human Approval`, or `Abstain / Block`), the policy rules that fired, and a short note on why. It catches:

- tokens and keys written in plain text under `env` or `headers` (it names the key, never the value)
- `npx`, `uvx`, and `pipx` packages with no pinned version, so whatever is newest runs at startup
- folder access as broad as `/` or your home folder
- remote servers on plain `http://`
- servers started through a shell command string such as `sh -c`, or a downloaded script piped into a shell

It understands the config files of Claude Code (the project's `.mcp.json` and Claude Code's user config file in your home folder), Claude Desktop (`claude_desktop_config.json`), and Cursor (`.cursor/mcp.json` and `~/.cursor/mcp.json`).

**`/predict-then-compile:policy-check <action>`** shows what the bundled `coding-agent-starter` policy would decide for a shell command, a file read, or an MCP tool call, and which rule fired. It never runs the action. The starter policy blocks reads of credential files such as `.env` and SSH keys, destructive deletes, and remote scripts piped into a shell. It asks a person first for pushes, publishes, deploys, `sudo`, and plain outbound network calls.

## Example prompts

- "Audit my MCP config."
- "Check ~/.cursor/mcp.json for anything risky and tell me how to fix it."
- "Would `git push --force origin main` be allowed under the predict-then-compile policy?"
- "Run the MCP audit on the sample config so I can see what it reports."

The sample in `skills/audit-mcp/examples/SAMPLE.md` is a made-up config with six servers and a fake placeholder token. Five of the servers have known problems, so you can try the audit without touching a real config. Copy its JSON block into a `.json` file and run the audit on that file.

## Requirements

- Python 3.9 or newer, available as `python3` (on Windows, `python` or `py -3` works too).
- Nothing else. Each skill folder carries its own copy of predict-then-compile 2.5.0 and the pure-Python part of PyYAML 6.0.4 under `scripts/vendor/`, so the plugin doesn't install packages or download code.

## Install

From the GitHub marketplace:

```text
/plugin marketplace add sudheervallandas/predict-then-compile
/plugin install predict-then-compile@predict-then-compile
```

To try a local copy, run `claude --plugin-dir ./predict-then-compile`.

## Use your own policy

The starter policy is meant to be edited. Save a copy, change the rules, and ask Claude to use it, for example "audit my MCP config with my-policy.yaml":

```bash
python3 skills/audit-mcp/scripts/ptc_plugin.py audit-mcp --write-starter-policy my-policy.yaml
```

The [policy format](https://github.com/sudheervallandas/predict-then-compile/blob/main/docs/POLICY_FORMAT.md) describes the rule syntax.

## Apply the policy automatically

This plugin explains decisions. It doesn't change what Claude Code runs. If you want Claude Code to apply the same policy before every Bash command, file read or edit, and MCP tool call, install the separate hook plugin from the same marketplace:

```text
/plugin install predict-then-compile-hook@predict-then-compile
```

## What runs and what data it uses

- Both skills run `python3` on `scripts/ptc_plugin.py` inside their own skill folder. In Claude Code that's a normal Bash command, so you're asked before it runs unless you've allowed it.
- `discover` checks whether the usual config paths exist. It doesn't open them.
- `audit-mcp` opens only the config files you name or that `discover` found, and only looks at their `mcpServers` entries (in Claude Code's user config file, the top-level and per-project `mcpServers`). It never starts a server, and it reports a secret by its key name without printing the value.
- `policy-check` only looks at the action you give it.
- Nothing leaves your machine. The plugin makes no network connections, has no telemetry, and stores nothing. The only file it writes is a policy copy, and only when you ask for one with `--write-starter-policy`. That never overwrites an existing file.
- It doesn't change Claude Code's settings or permissions.

## Troubleshooting

- **`python3: command not found`**: install Python 3.9 or newer. On Windows, the commands also work with `python` or `py -3`.
- **"No MCP config files found"**: the audit looks in the current project and the usual places in your home folder. Name the file directly, for example `/predict-then-compile:audit-mcp path/to/mcp.json`. In chat on claude.ai the skill runs in Claude's sandbox and can't see your machine, so upload or paste the config instead.
- **`error: cannot read <file>`** (exit code 2): the path is wrong, the file can't be read, or it isn't valid JSON. The message says which.
- **A server you trust is flagged**: read the note under it. If the finding doesn't matter in your setup, copy the starter policy and adjust the rule.

## Limits

- The audit checks how each MCP server is configured and launched, not what its tools do at runtime.
- The policy's rule table matches command text, file paths, and MCP tool names with simple patterns. It can miss a command written in an unusual way, and it can flag a harmless command that contains a matching word. Treat it as a readable baseline, not a complete security review.

## Files

- `.claude-plugin/plugin.json`: plugin manifest
- `skills/audit-mcp/`, `skills/policy-check/`: the two skills, each with its own `scripts/ptc_plugin.py` launcher
- `skills/*/scripts/vendor/predict_then_compile/`: predict-then-compile 2.5.0, the modules the checks need (provenance in `scripts/vendor/SOURCE.md`)
- `skills/*/scripts/vendor/yaml/`: PyYAML 6.0.4, pure-Python modules, MIT license
- `skills/audit-mcp/examples/SAMPLE.md`: sample config for trying the audit

## Support

Questions and bugs: [GitHub issues](https://github.com/sudheervallandas/predict-then-compile/issues). Security problems: see the [security policy](https://github.com/sudheervallandas/predict-then-compile/security/policy).

## License

Apache-2.0. See [LICENSE](LICENSE) and [NOTICE](NOTICE). The bundled PyYAML is MIT-licensed.
