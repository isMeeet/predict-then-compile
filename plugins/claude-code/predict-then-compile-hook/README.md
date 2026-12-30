# Predict-then-Compile Policy Hook for Claude Code

A `PreToolUse` hook that checks what Claude Code is about to do against a readable YAML policy from [predict-then-compile](https://github.com/sudheervallandas/predict-then-compile).

Before Claude Code runs a Bash command, reads or edits a file, or calls an MCP tool, the hook turns the proposed call into a small risk record and compiles it against the bundled `coding-agent-starter` policy:

- Reads of credential files (such as `.env`, SSH keys, and cloud credentials), destructive deletes, and remote scripts piped into a shell are **denied**.
- Pushes, publishes, deploys, `sudo`, and plain outbound network calls **ask you first**.
- For everything else the hook stays quiet, so Claude Code's normal permission prompt still applies. The hook never approves something Claude Code would otherwise have asked you about.

It pairs with the [predict-then-compile](../predict-then-compile) skills plugin, whose `/predict-then-compile:policy-check` command explains a decision without running anything.

## Requirements

- Claude Code.
- Python 3.9 or newer, available as `python3` on your `PATH`. The hook runs `python3` directly.
- Nothing else. The plugin carries predict-then-compile 2.5.0 and the pure-Python part of PyYAML 6.0.4 under `scripts/vendor/`.

On Windows, `python3` is often missing even when Python is installed. If the hook reports that it can't start, install Python from python.org, or set the hook up by hand as described in the [coding-agent hooks example](https://github.com/sudheervallandas/predict-then-compile/tree/main/examples/coding-agent-hooks).

## Install

```text
/plugin marketplace add sudheervallandas/predict-then-compile
/plugin install predict-then-compile-hook@predict-then-compile
```

## Use your own policy

Save a copy of the starter policy, edit it, and set the plugin option `policy_file` to its path. Claude Code asks for plugin options when you enable the plugin.

```bash
python3 scripts/ptc_plugin.py audit-mcp --write-starter-policy my-policy.yaml
```

The [policy format](https://github.com/sudheervallandas/predict-then-compile/blob/main/docs/POLICY_FORMAT.md) describes the rule syntax.

## What runs and what data it uses

- On `PreToolUse` for `Bash`, `Read`, `Edit`, `Write`, `MultiEdit`, and MCP tools, Claude Code runs `python3 scripts/ptc_plugin.py hook --host claude`. The hook reads the proposed tool call from stdin and writes a decision to stdout.
- It reads your policy file if you set one. It reads nothing else.
- Nothing leaves your machine. No network connections, no telemetry, nothing stored or logged.
- It doesn't change Claude Code's settings or permission rules. It only answers for the call in front of it.

## Troubleshooting

- **Every call asks for confirmation**: the hook couldn't read its input or your policy, so it fails safe by asking. Check that `policy_file` points to a valid YAML or JSON policy.
- **The hook reports that it can't start**: `python3` isn't on your `PATH`. See Requirements.
- **A harmless command was denied or asked about**: the rule table matches text patterns. Copy the starter policy and adjust the rule, or approve the call when asked.

## Limits

The hook matches command text, file paths, and MCP tool names with simple patterns. It can miss a command written in an unusual way, and it can flag a harmless command that contains a matching word. Treat it as a readable baseline next to Claude Code's own permission prompts, not as a replacement for them.

## Support

Questions and bugs: [GitHub issues](https://github.com/sudheervallandas/predict-then-compile/issues). Security problems: see the [security policy](https://github.com/sudheervallandas/predict-then-compile/security/policy).

## License

Apache-2.0. See [LICENSE](LICENSE) and [NOTICE](NOTICE). The bundled PyYAML is MIT-licensed.
