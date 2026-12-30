---
name: audit-mcp
description: Review an MCP server configuration (Claude Code .mcp.json or user config, Claude Desktop claude_desktop_config.json, Cursor mcp.json, or pasted JSON) for plain-text secrets, unpinned npx/uvx/pipx packages, broad folder access, unencrypted remote endpoints, shell launchers, and remote script fetch-and-run arguments. Read-only, no scripts. Use when the user asks to audit, check, or review an MCP config or MCP server setup.
argument-hint: "[config file or pasted config]"
---

# Audit MCP configs

Review the MCP server configuration the user gives you and explain which servers deserve a second look. Do the review yourself by reading the config against the six checks below. This skill has no scripts and needs no commands, installs, or network access.

## Getting the config

1. If the user named a file (arguments: `$ARGUMENTS`), read that file.
2. If the user pasted config text, use the pasted text.
3. If the user asked for the sample, read `examples/SAMPLE.md` in this skill's folder and use the JSON block in it.
4. Otherwise, if you can read files, look for the usual config files in the current project: `.mcp.json` and `.cursor/mcp.json`. If you find one, tell the user which file you read. If you find none, or you can't read files (for example in chat on claude.ai), ask the user to paste or upload the config.

Read only the config. Do not start any server, and do not open other files to "verify" a server.

The servers are usually under `mcpServers`. Some configs also list servers per project; review those too and say which project each belongs to. If the text isn't valid JSON, say where it breaks and ask for a corrected copy instead of guessing.

## The six checks

Go through every server and apply each check.

1. **Plain-text secrets.** Look at `env` and `headers` (and any other field that holds credentials, such as a token in a URL query). Flag a value that is a literal secret: a key, token, password, or connection string written out in full. A reference to an environment variable, or an obvious placeholder such as `YOUR_API_KEY` or `<your key>`, is fine. Report the server and the key name only. Never repeat, quote, or partially show the secret value, even if the user asks.

2. **Unpinned package launchers.** For servers started with `npx`, `uvx`, `pipx run`, or a similar package runner, flag the server when the package has no exact version. `npx -y some-package` is unpinned; `some-package@1.2.3` or `some-package==1.2.3` is pinned. A tag such as `latest` is not a pin.

3. **Broad filesystem roots.** Flag a server that is given the filesystem root (`/`), the home folder (`~` or `$HOME`), or a whole drive such as `C:\`, as a folder it may access. A project folder or a specific subfolder is fine.

4. **Unencrypted remote endpoints.** Flag a remote server whose `url` uses plain HTTP rather than HTTPS, unless the host is a loopback address (`localhost`, `127.0.0.1`, or `::1`). Plain HTTP to another machine sends traffic, and possibly credentials, unencrypted.

5. **Shell wrapper launchers.** Flag a server whose `command` is a shell that runs a command string: `sh -c`, `zsh -c`, `cmd /c`, `powershell -c`, or similar. What actually starts is hidden inside the string, and the string can chain extra commands.

6. **Remote script fetch-and-run.** Flag launch arguments that download a script from the network and pass it directly to a shell or interpreter to run, for example a download tool whose output is piped into a shell, or a shell string that fetches a remote file and executes it. The code that runs can change at any time without the config changing.

## Severity

- **High:** a plain-text secret, an unencrypted remote endpoint that is not loopback, or a remote script fetch-and-run.
- **Medium:** a shell wrapper launcher, or broad filesystem roots.
- **Low:** an unpinned package launcher.

If a server trips several checks, give it the highest severity among them. A server with no findings is **OK**.

## Output format

Start with a one-line summary: how many servers you reviewed, and how many are High, Medium, Low, and OK.

Then a table with one row per server:

| Server | Severity | Findings | Suggested fix |
| --- | --- | --- | --- |

In the Findings column, name the checks that fired in a few words. For a secret, write the key name only, for example "plain-text secret in env key SERVICE_TOKEN".

Then list concrete remediation steps, grouped by server, for every server that isn't OK. Examples of good fixes:

- Move a literal secret out of the file and supply it through an environment variable reference instead, then rotate the exposed secret.
- Pin the package to an exact version that you have reviewed.
- Narrow the folder to the project directory the server actually needs.
- Switch the remote URL to HTTPS, or ask the server's owner whether HTTPS is available.
- Replace a shell wrapper with the program and its arguments listed directly in `command` and `args`.
- Install the tool from a pinned package instead of running a script downloaded at startup.

Finish with one sentence on scope: the review covers how each server is configured and launched, not what its tools do at runtime.

## Rules

- Do not edit any config file unless the user asks.
- Never print a secret value. Refer to it by key name only.
- Do not claim a server is safe. Say that no check fired, which is not the same thing.
- If something is unclear, such as whether a value is a placeholder, say so and mark it for the user to confirm rather than assuming.
