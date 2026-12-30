# Sample MCP config

A made-up MCP config with five servers, for trying the audit without touching a real config. Paste the JSON below into the chat and ask Claude to audit it, or save it as a file and point the audit at that file.

```json
{
  "mcpServers": {
    "filesystem": {
      "command": "npx",
      "args": [
        "-y",
        "@modelcontextprotocol/server-filesystem",
        "/"
      ]
    },
    "notes": {
      "command": "npx",
      "args": [
        "-y",
        "@modelcontextprotocol/server-notes@1.4.2"
      ],
      "env": {
        "NOTES_SERVICE_KEY": "YOUR_API_KEY"
      }
    },
    "remote-docs": {
      "url": "https://mcp.example.com/sse"
    },
    "helper": {
      "command": "sh",
      "args": [
        "-c",
        "start-helper --verbose"
      ]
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

Load the real key from an environment variable. Never write it out or ask for it in chat.

What the audit should find:

- `filesystem`: the package is not pinned to a version, and the server is given the filesystem root.
- `notes`: `YOUR_API_KEY` is a placeholder, not a real key, so it isn't a finding by itself. If a real config has an actual key written out under `NOTES_SERVICE_KEY`, that is a plain-text secret.
- `helper`: the server is started through a shell command string.
- `remote-docs` and `time`: no findings. The remote server uses HTTPS, and the `time` package is pinned.
