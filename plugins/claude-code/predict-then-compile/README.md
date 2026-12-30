# Predict-then-Compile for Claude

Two read-only skills from [predict-then-compile](https://github.com/sudheervallandas/predict-then-compile), an open-source project that turns a readable YAML policy into decisions about what an AI agent may do. The plugin is made of plain text files only: Markdown, YAML, and JSON. It ships no scripts, installs nothing, and makes no network requests. Claude reads the instructions in each skill and reviews the config or command you give it.

**`/predict-then-compile:audit-mcp`** goes through an MCP server configuration and points out the servers worth a second look. It checks for:

- tokens, keys, and passwords written in plain text under `env` or `headers` (it names the key and never repeats the value)
- `npx`, `uvx`, and `pipx` packages with no pinned version, so whatever is newest runs at startup
- folder access as broad as the filesystem root or your home folder
- remote servers reached over unencrypted plain HTTP, other than local loopback addresses
- servers started through a shell command string, such as `sh -c`, `cmd /c`, or `powershell -c`
- launch arguments that download a remote script and hand it straight to a shell

It works with the config files of Claude Code (a project's `.mcp.json` and the user-level config), Claude Desktop (`claude_desktop_config.json`), and Cursor (`.cursor/mcp.json`), or with config text you paste into the chat.

**`/predict-then-compile:policy-check <action>`** reads a proposed command, file access, or MCP tool call and tells you what a YAML policy would decide: `proceed`, `ask-for-approval`, or `block`. It uses your own policy file if you name one, otherwise the bundled `skills/policy-check/starter-policy.yaml`. It never runs the action. When the action is unclear or matches a deny rule, it fails closed and does not say `proceed`. The same skill can help you write or adjust a policy.

## Example prompts

- "Audit my MCP config."
- "Here's my Claude Desktop config. Which servers should I fix, and how?"
- "Would `git push --force origin main` be allowed under the starter policy?"
- "Add a rule to the starter policy that asks me before any database migration."

To see the audit on a made-up config, ask "Run the MCP audit on the sample config." The sample is in `skills/audit-mcp/examples/SAMPLE.md`.

## Install

From the GitHub marketplace:

```text
/plugin marketplace add sudheervallandas/predict-then-compile
/plugin install predict-then-compile@predict-then-compile
```

To try a local copy, start Claude Code with `claude --plugin-dir ./predict-then-compile`.

## Deterministic checks

These skills are a careful reading by Claude, guided by written rules. They are good for review and explanation, but the result can vary slightly between runs. For repeatable, machine-checked enforcement, use [predict-then-compile](https://github.com/sudheervallandas/predict-then-compile) itself, available on [PyPI](https://pypi.org/project/predict-then-compile/). It includes a command-line MCP config audit, a pre-commit hook, and a MegaLinter plugin. If you want Claude Code to apply a policy automatically before each tool call, the separate `predict-then-compile-hook` plugin in the same GitHub marketplace does that.

## What runs and what data it uses

- The plugin contains only Markdown, YAML, JSON, a license file, and an icon. There is no executable code, so nothing from the plugin runs as a program.
- Claude reads the skill instructions and the config, policy, or action you provide. If you ask it to audit a file, it reads that file.
- The audit names a secret by its key only. It does not repeat the value, and it will not ask you to paste a real key into the chat.
- The skills do not edit config or policy files unless you ask them to.
- The plugin makes no network connections, has no telemetry, and stores nothing. It does not change Claude's settings or permissions.

## Troubleshooting

- **The skill doesn't show up.** Run `/plugin` and check that Predict-then-Compile is enabled, then start a new session.
- **Claude can't find your config.** Give the path, or paste the config text into the chat. In chat on claude.ai, Claude can't see files on your computer, so paste or upload the config.
- **A secret appears in the report.** It shouldn't. Ask Claude to redo the report with key names only, and consider rotating that secret if the chat is shared.
- **A server you trust is flagged.** Read the reason in the table. If the finding doesn't matter in your setup, note it and move on, or write a policy that reflects your own rules.
- **A policy decision looks wrong.** Ask which rule fired. If no rule clearly fits, the skill answers `ask-for-approval` rather than guessing.

## Limits

- The audit looks at how each MCP server is configured and launched, not at what its tools do once it is running.
- A review by Claude is not a full security assessment. Treat the findings as a checklist to work through.

## Files

- `.claude-plugin/plugin.json`: plugin manifest
- `.claude-plugin/icon.png`: plugin icon
- `skills/audit-mcp/SKILL.md`: instructions for the MCP config audit
- `skills/audit-mcp/examples/SAMPLE.md`: sample config for trying the audit
- `skills/policy-check/SKILL.md`: instructions for checking an action against a policy
- `skills/policy-check/starter-policy.yaml`: the bundled starter policy

## Support

Questions and bugs: [GitHub issues](https://github.com/sudheervallandas/predict-then-compile/issues). Security problems: see the [security policy](https://github.com/sudheervallandas/predict-then-compile/security/policy).

## License

Apache-2.0. See [LICENSE](LICENSE).
