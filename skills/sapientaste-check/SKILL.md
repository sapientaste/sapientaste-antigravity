---
name: sapientaste-check
description: Review an app screen before showing it or calling it done — taste rules, the first-try checks, colour system, contrast in light and dark, spacing, type scale, tap sizes, large text, states — with numbers, then fix what fails. Helps before presenting, reporting or screenshotting a screen built or changed with Sapientaste, and when someone asks does this look right, review, critique or check this screen. Covers paywall, checkout, onboarding, setup, quota, credits, limit, offline, failed payment, restore, empty list, loading, progress, quantity, tip and top-up screens too (get_craft states-and-flows, UX only, never layout).
---

# Sapientaste · check

Uses the `sapientaste` MCP tools and the plugin scripts. `$S` below means `"${CLAUDE_PLUGIN_ROOT:-$PLUGIN_ROOT}/scripts"` (both empty: the `scripts` folder two levels above this file).
Nothing is "fine" without a number. A check you could not run is reported as "not run", never as passed.

## Words
- **T1** = must pass before the screen is shown. **T2** = should pass; a miss is reported with its reason.
- **light and dark** (in any row below) = the modes this app HAS, from the profile's `Appearance` line. A light-only app is captured and
  checked in light only: its dark rows are "n/a". Never build a second mode to fill a row; it needs the person's words (check 14).
- **capture** = a screenshot of the running app. While building you need, per screen: one for each mode the app has, and one with Bold Text on.
  The largest text size is captured ONCE, at the end of the whole job, in the accessibility pass (step 5).

## Gate (every model, every screen, T1 — do this even if you skim the rest)
1. Before showing ANY screen: call the MCP tool `check_screen` with every visible string in reading order (`texts`),
   the tappable labels (`buttons`), the hex colours (`colours`), the `anchor` you studied and built from, the `sketch`
   you showed first, the `palette_primary` you ran palette.py with, and `gaps` in pt (`headline_to_subtitle`,
   `subtitle_to_next`). Missing anchor / sketch / palette = FAIL.
2. FAIL → fix in the current code (delete words first), call it again. Never show a screen until it says PASS.
3. iOS app: capture the running screen in the Simulator, then run `python3 $S/capture_check.py <capture.png> --type <screen|success|empty|onboarding>`
   (ghost shapes left at low opacity, dead space over 140 pt / 240 pt on success, clipped edges, a tab bar's line touching or
   squeezing an icon or the round middle button). Run it on EVERY tab, in each mode the app has. FAIL → fix, capture again.
4. The method, every time: sketch the direction first (one picture) → build → run in the Simulator with real taps and
   drags (XcodeBuildMCP in Codex, the simulator tool in Claude) → check_screen + capture_check → only then show.
5. Every drag / swipe / flick: build it from `get_craft gestures` section "Drag to commit" (finger 1:1, release spring
   seeded with the finger's speed, commit on 0.5 of travel or a > 450 pt/s flick, grab mid-glide with no jump), then run
   its 3-touch feel test in the Simulator: half-drag release glides back (≤ 12 pt per frame), short flick commits, re-grab
   doesn't jump. Never position a draggable from @GestureState.

## Procedure

### Step 1 — Load the rules (once per session).
1. `get_rules` part `core` (≈ 28 KB; already read in design? then skip it). For a row you need to judge, fetch only that
   check's full text: `get_rules` part `first-try-mistakes` with `ids` (e.g. `["L4","T1"]`). Never load the whole taste or
   first-try file here.
2. `get_craft` `review`.
3. Read `.sapientaste/profile.md`: take the primary and secondary hex values from its `Colour scheme:` line.

### Step 2 — Capture the screen.
1. Build and run the app. `sh $S/sim-shot.sh` prints the screenshot path. Take each mode the app has (most apps: one). (Largest Dynamic Type
   size: only in step 5, the accessibility pass at the end.)
2. These are captured with Bold Text OFF (`sh $S/sim-bold.sh off`), and size and weight are judged there. Home and key screens:
   `python3 $S/calm_check.py <capture> --picture <top>,<bottom>` must print PASS. Then `sh $S/sim-bold.sh on`, capture once, then `sh $S/sim-bold.sh off`. (Many people run with it on; text
   renders about 30 % heavier.)
3. IF an image script says numpy or Pillow is missing → before the first design is shown, do NOT ask: skip that one
   script, mark its rows "not measured (needs setup)", and run the rest. After the first design is shown, offer it in
   ONE line with the reason (`sapientaste-setup` §"After the first design"); on yes give them the commands
   `sh $S/setup-visuals.sh --commands` prints. The scripts switch to `~/.sapientaste/venv` by themselves afterwards.
4. IF the app cannot run here (no Xcode, no simulator) → do NOT ask for installs before the first design is shown:
   check from the code and token values (`sh $S/contrast.sh` on every text / background pair), mark capture-only rows
   "not measured (needs a simulator)", and offer the simulator after the design is shown.

### Step 3 — Run every check in this table.

`full/table.md`, beside this file: T1 · READ THIS FILE NOW, whole, before you run a check. It holds the table of all 51 rows (0, 0b, 1 to 49) and what counts as a pass. Nothing is checked until every row has a result.

### Step 3b — Person-kept choices and known false positives (waivers, 2026-12-07).
WHEN a check fails on something the PERSON chose to keep (their page wash, a content-true colour, their layout), or on a
known false positive from this table → DO write one line in `.sapientaste/profile.md`:
`waive: <check id> · <reason> (<person | known false positive>, <date>)` — check id = `colour <n>` for colour_check
check n, or the probe id (`L13`, `L4` …). `proof.py` then prints that line as WAIVED and still passes. Content-true art
colours go in the profile as `Content colour: #HEX` (colour_check and proof read it). Never waive a real miss to pass:
no waiver without the person's words or a row below. CHECK: every waiver has a reason and a source.

| Known false positive | Seen | Fixed in the probe? |
|---|---|---|
| L13 on a plain pinned button (its own resampled edge) | Dewy | yes (0.5.54) |
| me-row on a strong filled button or a capsule leader pill | Volt, segmented-challenge-card | yes (0.5.56) |
| OCR reads a drawn face as a short letter+digit token ("Y1") | Pawly | yes (0.5.56) |
| hierarchy splits one two-line headline | Volt | yes (0.5.49, merge_stacked) |
| L4 reads a tall card as a pill bar | Pagewise dark | yes (0.5.49, > 60 pt skipped) |
| L4 reads a tinted pill's own rounded cap as its circle (0 / 0 / 0 padding) | Pawly dark | yes (0.5.58) |

### Step 4 — Report and fix.
1. List every miss as one line: `row # · tier · measured value · the fix`.
2. Fix every T1 miss in the tokens or the shared component (not as a one-off value on one screen).
3. Capture again and re-run the rows that failed.
4. Show the screen only when every T1 row is yes. Report T2 misses you left, each with its reason.

### Step 5 — Accessibility pass (once, at the END of the whole job — not per screen, not per round).
WHEN: every screen of this job is built, checked in the modes it has, and approved (the last step before the final
reply). Not on the first key screen, not after each change. Exception: the person asks for it earlier.
DO:
1. Ask ONE question (the client's question tool if it has one): "Last step: make every screen work at the largest
   text sizes? People with low vision use them, and it's cheapest now." Options: **Yes, now** (recommended, default) ·
   **Later**. IF nobody can be asked → take Yes.
2. IF Yes → capture EVERY screen at the largest size (`xcrun simctl ui <udid> content_size
   accessibility-extra-extra-extra-large`, or the app's Dynamic Type preview), in one mode (the second too, IF the app has it, when a screen has a
   coloured surface under text). Run row 8 and first-try F4 on each. Fix in the shared components (stack instead of
   truncate, grow pills, one column grid, scroll), capture again, then reset to `large`.
3. IF Later → write `Accessibility pass: pending (person chose Later, <date>)` in `.sapientaste/profile.md` and
   name it as the Next step in the final reply.
CHECK: every screen has a largest-text capture with row 8 = yes, or the profile says pending by the person's choice.
EXAMPLE: good: 7 screens built → one question at the end → Yes → 7 AX5 captures, 3 fixes (truncated
nav subtitle, empty state "…", 2-column grid → 1 column). Bad: AX5 captures and fixes after every screen of round 1.
Note: the CODE habits apply from the first line (text styles or scaled fonts, no fixed heights on text containers,
pills that hug their text) — they cost nothing while building and are expensive to retrofit. Only the screenshot
review and the fixes move to the end.

## Checks on this review itself (all must be yes)
0. T1 · Was row 0 run on every screen of an existing app, and does it print PASS?
1. T1 · Were the build captures taken (each mode the app has, and Bold Text)? At the end of the job: was the accessibility pass
   (step 5) run, or left pending because the person chose "Later"?
2. T1 · Does every row of the table have a result: a number, PASS, FAIL, "n/a" or "not run"?
3. T1 · Are there 0 open T1 misses?
4. T1 · Was every fix made in the theme file or a shared component?
5. T2 · Is every remaining T2 miss listed with its reason?
6. T1 · Were rows 22 (F7 fade), 23 (F8 control over art) and 24 (N10 Skip) measured on the at-rest captures, or
   written "n/a" with the reason?
7. T1 · Was `layout_probe.py` run on every capture — the largest-text ones included — (with `--root` on root and tab
   screens), and does every line it printed say PASS? (Rows 25, 26 and 28: these are the misses a person spots first,
   so they are never left to the eye.)
8. T1 · Does `proof.py verify` print `PROOF COMPLETE` (row 29)? Paste its last line in the report.
9. T1 · Were rows 30–32 run on every capture with an overlay, a bitmap or text — and, after a correction round, was the
   WHOLE table re-run (not only the rows for the items the person named)? Each item the person listed is reported with
   the measurement that proves it (e.g. "Start ride: bottom 13 pt, side 13 pt, row 30 PASS").
10. T1 · Were rows 33–35 run: every consistency count written as a number, the alignment count before → after, and a
    state sheet for every screen with 2+ independent conditions (or "n/a" with the reason)?
11. T2 · IF the profile has a `Facets:` block: is each facet scored 1–5 on the capture, with the top facet at or above
    its target (or the gap named)?
12. T1 · Was row 36 run on every capture with a control on a photo, painting, map or video (material fill, contrast over
    the brightest and the darkest part of the art, Reduce Transparency capture)?
13. T1 · Noticing pass — every screen, every time, small fixes included. After the table, watch
    a recording of the flow (cold open → core job → back) and answer 7 lenses in one line each, naming the cause:
    (1) where did I hesitate? (2) where did something do other than I expected? (3) where did the feeling change?
    (4) what did I look for that was not there? (5) what does the screen assume, hide or push? (6) does the type,
    colour and hierarchy look made or assembled? (7) does it respond at once and move as connected pieces?
    Pass: 7 answers, each a numbered finding (fixed before showing) or "nothing". Never "clean", "nice" or "off".
14. T1 · One mode unless they asked: is `Appearance:` one mode, or `light + dark` with the person's words in brackets, and was the dark
    mode question asked once, after the first screen was approved (new app, their words did not say)?
