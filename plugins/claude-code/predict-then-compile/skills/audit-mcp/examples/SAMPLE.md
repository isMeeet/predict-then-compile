# Sample MCP config

A made-up Claude Code MCP config with six servers, so you can try the audit without touching a real config. Copy the JSON below into a file named `sample-config.json`, then run the audit on that file:

```text
python3 scripts/ptc_plugin.py audit-mcp sample-config.json
```

```json
{
  "mcpServers": {
    "filesystem": {
      "command": "npx",
      "args": [
        "-y",
        "@modelcontextprotocol/server-filesystem",
        "/home/dev"
      ]
    },
    "github": {
      "command": "npx",
      "args": [
        "-y",
        "@modelcontextprotocol/server-github@1.2.0"
      ],
      "env": {
        "GITHUB_TOKEN": "ghp_examplePLACEHOLDER"
      }
    },
    "remote-tools": {
      "url": "http://tools.example.com/mcp"
    },
    "installer": {
      "command": "bash",
      "args": [
        "-c",
        "./scripts/setup.sh"
      ]
    },
    "docs": {
      "command": "uvx",
      "args": [
        "predict-then-compile-mcp"
      ],
      "env": {
        "PTC_POLICY": "enterprise-strict-demo"
      }
    },
    "time": {
      "command": "uvx",
      "args": [
        "mcp-server-time==1.0.0"
      ]
    }
  }
}
```

The `github` server shows a fake placeholder token written in plain text. In a real config, write an environment variable reference such as `${GITHUB_TOKEN}` instead of the token itself. `YOUR_API_KEY` in an example stands for the same kind of value.

Load the real key from an environment variable. Never write it out or ask for it in chat.

With the bundled starter policy, five of the six servers need a look: `filesystem` (unpinned `npx` package and a broad folder), `github` (unpinned package and a plain-text token), `remote-tools` (plain `http://`), `installer` (started through a shell command string), and `docs` (unpinned `uvx` package). `time` is pinned and comes back `Proceed`.
