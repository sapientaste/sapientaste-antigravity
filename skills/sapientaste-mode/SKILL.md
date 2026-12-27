---
name: sapientaste-mode
description: Switch Sapientaste between auto (it runs on design tasks by itself) and on-demand (it runs only when the person calls Sapientaste by name or with a Sapientaste command), or show which mode is on.
---

# Sapientaste mode

- **auto** (recommended for app builders): Sapientaste runs on every design task by itself.
- **on-demand**: Sapientaste's own reminders stop. Use it only when the person calls it by name or with a command.

## Steps
1. Read what the person asked for: `on-demand`, `auto`, or nothing (then only show the mode).
2. Only asked which mode is on → say the saved mode from the note at the start of this conversation, and stop. Else run
   `sh $S/set-mode.sh <mode>` outside the sandbox (it saves in the home folder; Antigravity may ask the person). `$S` = the `scripts` folder two levels above this file. It saves the
   choice in `~/.sapientaste/mode`, which the hooks read. Other agents on this computer follow the same file. Its lines
   about Codex or Claude Code do not matter here.
3. Say the result in one line: the mode now, and that it applies from the next conversation. The Sapientaste server is not
   told the mode here, so in on-demand mode follow this file over the server's "use without being asked".

CHECK: the script's first line names the mode the person asked for.
