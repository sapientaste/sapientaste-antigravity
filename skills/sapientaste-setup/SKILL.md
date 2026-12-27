---
name: sapientaste-setup
description: Connect or repair Sapientaste — run when the sapientaste MCP tools (find_by_category, get_rules…) are missing or answer Unauthorized, when the person needs to sign in again, or wants to update Sapientaste. Also holds the list of tools (Xcode, simulator, Bold Text, tracing tools, a browser) to offer ONLY after the first design is shown, each with its exact reason.
---

# Sapientaste · setup

Sign-in is in the browser with your email. There is no key to keep or paste.

## Procedure

### Step 1 — Find the case.
| What you see | Case |
|---|---|
| The `sapientaste` MCP tools are missing | not installed, or turned off → step 2 |
| A tool answers `Unauthorized` or "needs authentication" | not signed in, or signed out → step 3 |
| The person wants the newest version | update → step 4 |

### Step 2 — Add it (the person runs this in THEIR terminal).
`agy plugin install https://github.com/sapientaste/sapientaste-antigravity`. Then a new conversation. Installed but no tools → Plugins → Installed → Sapientaste must be on
(command line: `agy plugin enable sapientaste`).

### Step 3 — Sign in (the person does it).
- App: Plugins → Installed → Sapientaste → Accounts → Sign in. The browser opens: enter the email of the
  Sapientaste plan, open the link in the email, copy the code the page shows, paste it into Antigravity, Submit.
- Command line: `/mcp`, pick sapientaste, Authenticate, then paste the code.
Never ask for or handle a password, a code or a link for the person: they paste the code themselves.

### Step 4 — Update.
From the Antigravity Marketplace: it updates by itself. From GitHub: run the install command from step 2 again. Then a
new conversation.

### Step 5 — Check that it works.
Call `get_rules` with part `taste`.
- IF it returns a short list of rules → working. Say so in one line.
- IF it answers `Unauthorized` → step 3 once. IF it fails again → the email may not be on a plan: tell the person to
  check https://sapientaste.com and stop.

## After the first design — offer what to install, never before
Rule (T1, every client): design first. Never ask for installs or settings before the first design is shown (one
exception: the design-kit tip line below, shown on the first request, never blocking) — not
Xcode, not a simulator, not Bold Text, not tracing tools, not a browser extension, not an image tool account. Code-made
screens and code-made art need none of them. The Sapientaste connection itself (steps 1–5 above) is the only setup that
may come first, and only when the tools are missing or answer `Unauthorized`.

**Design-kit nudge.**
WHEN a person asks for design, illustration or animation work AND `sh $S/setup-kit.sh --check` reports anything
missing → DO add ONE short line (a tip, never a question, never blocking the design), in plain words:
`Tip: install the Sapientaste design kit for detailed SVG art, proper colours, shadows and animation checks — the
commands are printed by: sh <plugin>/scripts/setup-kit.sh --commands` (the plugin installs nothing itself: the person
runs the printed commands in their Terminal, or asks you to run them). Show it on the person's FIRST design request, right away, and again at each illustration or animation job while anything is missing. The kit is the one exception to "never ask
again". The first design is never held back for it. CHECK: the line appears on every design / illustration /
animation job while the kit is incomplete; 0 designs delayed by it.

WHEN the first design (the key screen) has been shown AND one of the tools below is missing → DO add ONE line under
Next: "To make it better I can set up: <tool> — <its reason, written for THIS app>". At most 3 tools in that line,
in this table's order. IF the person says yes → give them the exact commands (`--commands` prints them) to run in their own Terminal, or run them in this session if they ask you to; the plugin's scripts never install anything themselves. IF
no or no answer → go on without it and never ask again in this project; write `Setup declined: <tool>` in the profile.

| Tool | How to see it is missing | The exact reason to give | How to set it up |
|---|---|---|---|
| Xcode + an iOS Simulator (SwiftUI projects) | `xcode-select -p` fails, or `xcrun simctl list devices booted` is empty and no runtime is installed | "so I can run the screen, tap the interactions and check it in light and dark instead of judging code" | the person installs Xcode from the App Store; then `xcrun simctl boot "<device>"` |
| Bold Text on the simulator | `sh $S/sim-bold.sh status` says off | "many people use Bold Text; I check that nothing wraps or clips with it on" | `sh $S/sim-bold.sh on` (no install; ask once) |
| Image tools for tracing and cut-outs | `sh $S/setup-visuals.sh --check` lists anything missing | "to cut out and trace the picture you saved into .sapientaste/drops/" | the commands `sh $S/setup-visuals.sh --commands` prints |
| Detail kit for code-drawn illustrations (skia-pathops, shapely) | `sh $S/setup-visuals.sh --check --detail` lists it, and the person picked code for art with shadows and highlights | "for this level of detail I can draw it in code with two free open-source tools" | the commands `sh $S/setup-visuals.sh --commands --detail` prints (asked through `sapientaste-assets` §0b) |
| A browser the agent can drive | no browser tool in your tool list | "<screen> has fewer than 3 close references; I want to look at real apps for it" | Antigravity's own browser: `/browser` |
| An image tool account | the profile has no `Pictures by:` answer and a picture must be made | asked through `sapientaste-assets` §0 (1 ChatGPT · 2 Higgsfield · 3 code) before the first made picture, not here | — |
`$S` = `"${CLAUDE_PLUGIN_ROOT:-$PLUGIN_ROOT}/scripts"` (both empty: the `scripts` folder two levels above this file).
CHECK: 0 install or setting asks before the first design was shown; every offer has a reason that names this app or
screen; ≤ 1 offer per tool per project.
EXAMPLE: good (after the Home screen is shown) = "To make it better I can set up: Xcode's simulator — so I can tap the
add-plant animation and check dark mode." Bad = "Before we start, please install Xcode, boot a simulator and turn on
Bold Text."

## Checks (all must be yes)
1. T1 · Did `get_rules` part `taste` return rules?
2. T1 · Did the person sign in themselves, with nothing secret handled in the chat?
3. T2 · Did you tell the person which case it was and what was done, in at most 3 lines?
4. T1 · Was every other install or setting offered only after the first design was shown, with its exact reason?
