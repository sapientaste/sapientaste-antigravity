# Sapientaste for Google Antigravity

Design taste for AI-built mobile apps, inside Antigravity. Sapientaste stops the "AI look": every screen is built from the
10–15 real apps that fit yours (231 real iOS apps, 6,555 screens), checked with numbers before you see it (contrast in
light and dark, spacing, tap size, large text), and its interactions use timings measured from 1,203 real ones.

This repo is the plugin: the skills, the automatic checks and the scripts. The design data it reads lives on
sapientaste.com behind sign-in, so you need a Sapientaste plan: [sapientaste.com](https://sapientaste.com).

## Install
```
agy plugin install https://github.com/sapientaste/sapientaste-antigravity
```
Then sign in with the email you bought with. **App:** Plugins → Installed → Sapientaste → Accounts → Sign in.
**Command line:** `/mcp`, pick sapientaste, Authenticate. Your browser opens; copy the code it shows and paste it back.
Start a new conversation and ask for a screen, for example: "Design the onboarding for my habit app".

**Fewer questions:** Antigravity asks before each new tool. Our tools only read design guidance, so you can answer "Yes, and
always allow" the first time each one comes up, or allow them all at once under Settings → Permissions with
`mcp(sapientaste_sapientaste/*)`.

**Using the optional design kit?** Antigravity's sandbox hides it, so the agent runs those few checks outside the sandbox and
Antigravity may ask you. To keep them inside, allow reading that one folder under Settings → Permissions:
`read_file(<your home folder>/.sapientaste)`, with the full path.

Already using a local copy, or our server added by hand? Remove that one first, so nothing runs twice.

## What you get

| Command | Use it for |
|---|---|
| `/sapientaste-brief` | Runs by itself first: turns your sentence (and 1–3 reference images) into a saved brief |
| `/sapientaste-design` | A new screen, flow or app from one sentence |
| `/sapientaste-deslop` | Improve an existing screen, with a before → after table |
| `/sapientaste-animate` | Animation and interaction that feels native |
| `/sapientaste-color` | Palette, accent, button colour, gradients |
| `/sapientaste-assets` | Finds where a picture belongs and gets it made: ChatGPT, then Higgsfield, then code |
| `/sapientaste-check` | Review a screen before you call it done |
| `/sapientaste-ready` | Is the app ready for the App Store? What Apple may reject, with fixes and review notes |
| `/sapientaste-screen` | Fix what is on screen in the running app |
| `/sapientaste-stage` · `calm` · `steady` | Group motion, less motion, no layout jumps |
| `/sapientaste-remember` | Turn your corrections into house rules for the project |
| `/sapientaste-mode` | Switch between auto and on-demand, or show the mode |

## Auto or on demand
Sapientaste runs on every design task by itself. Want it only when you call it? Type `/sapientaste-mode on-demand`; go back
with `/sapientaste-mode auto`. It applies from the next conversation.

## Update
Run the install command again, then start a new conversation.

## What this plugin runs and sends
- **Hooks:** one small Python script (`scripts/agy_hook.py`) and three plain shell scripts. They run when a conversation starts,
  on each new message and after each file edit. They read only your message or the edited file on your computer and add a
  short note for the agent. Python 3 is needed for them; without it everything else still works. They are made for Mac and
  Linux.
- **Network:** only sapientaste.com: the MCP server (`https://sapientaste.com/mcp`, your sign-in and the tool calls) and, at most once a day,
  `https://sapientaste.com/plugin/version` to tell you when a new version is out.
- **Stays on your computer:** your project code, screenshots, recordings and files.
- **Installs nothing:** `scripts/setup-kit.sh --commands` only prints commands for the optional design kit; you run them.

Other agents (Claude Code, Codex, Grok Build): [sapientaste/sapientaste-plugin](https://github.com/sapientaste/sapientaste-plugin)

Privacy: https://sapientaste.com/privacy · Questions: contact@sapientaste.com
