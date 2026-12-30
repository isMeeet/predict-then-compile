---
name: policy-check
description: Decide whether a proposed shell command, file access, or MCP tool call would proceed, need approval, or be blocked under a readable predict-then-compile YAML policy (the user's own policy or the bundled starter-policy.yaml), without running it, and help write or adjust such a policy. Use when the user asks whether an action is allowed under a policy, or asks to create or change a policy.
argument-hint: "<command, file path, or MCP tool call> [policy file]"
---

# Check an action against a policy

Read the proposed action and the policy, then say what the policy decides. Never run the action being checked. This skill has no scripts and needs no commands, installs, or network access.

## Choosing the policy

1. If the user named a policy file or pasted a policy, use that.
2. Otherwise read `starter-policy.yaml` in this skill's folder.

If the policy can't be read or isn't valid YAML, say so and answer `ask-for-approval`. Don't fall back to guessing.

## Checking an action

1. Take the action from the arguments (`$ARGUMENTS`). If none was given, ask for one. Note what kind of action it is: a shell command, a file read or edit, or an MCP tool call.
2. Read every rule in the policy. A rule matches when the action fits its `match` description. Judge by what the action actually does, not only by exact words. For example, `rm -fr build` and `rm -r -f build` do the same thing.
3. Collect every rule that matches.
4. Decide:
   - If any matching rule says `block`, the decision is `block`.
   - Otherwise, if any matching rule says `ask-for-approval`, the decision is `ask-for-approval`.
   - Otherwise, if a matching rule says `proceed`, the decision is `proceed`.
   - If no rule matches, use the policy's `default`.
5. Fail closed. If the action is ambiguous, could do more than it appears to (for example it chains several commands, or hides part of itself in an encoded or downloaded payload), or you can't tell whether a deny rule applies, do not answer `proceed`. Answer `ask-for-approval`, or `block` if a deny rule plausibly applies, and explain the doubt.
6. If the action contains several steps joined together, check each step and give the strictest decision.

## Output format

```text
Decision: proceed | ask-for-approval | block
Action: <the action, as given>
Policy: <policy id and file>
Rules matched: <rule ids, or "none">
Why: <one or two sentences>
```

If the decision is `block` or `ask-for-approval`, add a short suggestion for a safer alternative when there is an obvious one.

## Writing or changing a policy

When the user asks to write or adjust a policy:

1. Start from the starter policy, or from the user's policy if they have one.
2. Keep the same structure: `policy_id`, `default`, and a list of `rules`, each with `id`, `decision`, and `match`.
3. Use only the three decisions: `proceed`, `ask-for-approval`, and `block`.
4. Write each `match` as a plain description of the actions it covers, including common variants, so a reader can apply it without guessing.
5. Give each rule a short, unique `id`.
6. Prefer `default: ask-for-approval` unless the user wants unknown actions to go ahead.
7. Show the new or changed policy in a YAML block, and check two or three example actions against it so the user can see how it behaves.
8. Don't save or overwrite a file unless the user asks.

The [predict-then-compile policy format](https://github.com/sudheervallandas/predict-then-compile/blob/main/docs/POLICY_FORMAT.md) documents the rule syntax used by the command-line tool, which enforces policies deterministically. That syntax differs from the simple `match` descriptions used here.

## Rules

- Never run the action being checked.
- Say which rules matched, so the user can see why.
- This is a reading of the policy by Claude. For repeatable enforcement, point the user to the predict-then-compile command-line tool or its Claude Code hook plugin.
