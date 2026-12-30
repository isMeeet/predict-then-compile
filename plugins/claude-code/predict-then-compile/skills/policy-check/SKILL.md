---
name: policy-check
description: Check a shell command, file path, or MCP tool call against the predict-then-compile coding-agent policy without running it, and explain the decision (proceed, ask a human, or block) and the rules that fired. Use when the user asks whether an action would be blocked or need approval under that policy.
argument-hint: "<command, file path, or MCP tool call>"
---

# Check an action against the policy

Explain what the `coding-agent-starter` policy (or the user's own policy) would decide for an action. Never run the action itself.

The checker is `scripts/ptc_plugin.py` in this skill's folder. In Claude Code and Cowork, that's `${CLAUDE_SKILL_DIR}/scripts/ptc_plugin.py`. If `${CLAUDE_SKILL_DIR}` isn't filled in, as in chat on claude.ai, use `scripts/ptc_plugin.py` relative to this file.

## Steps

1. Take the action from the arguments (`$ARGUMENTS`). If none was given, ask for one.
2. Build a Claude Code `PreToolUse` event for it. For a shell command:

   ```json
   {"hook_event_name": "PreToolUse", "tool_name": "Bash", "tool_input": {"command": "<command>"}}
   ```

   For a file, use `"tool_name": "Read"` and `"tool_input": {"file_path": "<path>"}`. For an MCP tool, use its full name, such as `"mcp__server__tool"`, and its arguments.
3. Pass the event on stdin with `--explain`:

   ```bash
   python3 "${CLAUDE_SKILL_DIR}/scripts/ptc_plugin.py" hook --host claude --explain <<'PTC_EVENT'
   <event json>
   PTC_EVENT
   ```

   The quoted heredoc passes the event unchanged, even when the command contains quotes. If the shell has no heredocs (PowerShell), write the event to a temporary file and pipe it in instead. If `python3` isn't found, try `python` or `py -3`. If the user wants their own policy file, add `--policy <path>`.
4. Report the `intervention` (`Proceed`, `Request Human Approval`, or `Abstain / Block`), the `fired_rules`, and what was `matched`.

## Rules

- Never run the command being checked.
- The rule table matches command text, file paths, and MCP tool names with simple patterns. It can miss an unusual way of writing a command, and it can flag a harmless command that contains a matching word. Don't describe it as a complete security check.
