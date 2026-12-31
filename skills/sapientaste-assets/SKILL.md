---
name: sapientaste-assets
description: Plan and make every visual an app needs — onboarding and welcome heroes, mascots, empty-state and success art, paywall art, product cut-outs, 3D objects, icons — in ONE style that matches the app, so no visual slot is left as an icon or a faded blob. Finds where a picture belongs (find_pictures), asks once who makes the pictures (1 ChatGPT, 2 Higgsfield, 3 code), writes the exact prompt for each, takes the finished picture back on one page, cuts it out, matches the palette, traces what moves into SVG, and builds 3D in the app's own stack. Never an icon in a picture slot. Helps when a screen has a visual slot (onboarding, welcome, empty, success, paywall, product list, profile, companion / mascot picker), when someone asks for an illustration, mascot, 3D object, image or icon, and when a visual looks faded, clunky or generic.
---

# Sapientaste · assets (visuals)

Uses the `sapientaste` MCP tools. The person usually can't tell where a visual belongs — finding the slots is our job.

## 1. Find the visual slots (always, before building)
Start from `.sapientaste/brief.md` `## Picture slots` (no brief yet and the person asked to make or improve an app
or screen → run `sapientaste-brief` first). **`find_pictures` with every screen (T1; you name each screen's kind)** → per screen: a picture or none,
  where, how big, what it shows, which icons would be random. Its answer wins over the list below. An app that already
  exists: `python3 $S/picture_check.py <app folder>` lists the icons and emoji that stand where a picture belongs.
- **Needs a visual:** welcome / onboarding / feature explainer, empty state, success / celebration, paywall hero,
  achievements, companion or mascot picker, permission ask, product / place lists (real photo or cut-out), profile
  (the person's own photo), a sheet that introduces money or rewards.
- **No visual:** settings, forms, lists of text, account facts — clarity comes from type and icons there.
- **The key screen's visual move is a slot too.** Home, progress, challenge, leaderboard and
  reward screens carry the art their visual move needs (`get_move` → `build`): mascots, stamps, stickers, a scene, an
  object. Who makes it: §0. A key screen with an empty hero ("no
  visual needed on home") FAILS — that is how a running app Squad test builds came out as AI slop.
- Rule of thumb: **icons for actions, navigation and status; visuals for first impressions, emotion, explanation and
  the product itself.** An icon in a visual slot is a FIX.
- **One picture per slot job.** The welcome hero, the empty state, success / order placed and the paywall each get
  their OWN picture; never the same image in two of them (one basket drawing as welcome hero AND empty basket AND
  order placed reads as a template). With no budget for more pictures, compose a new one from what exists: hero = 3–5
  products grouped on one baseline (or the basket filled with them); empty = the empty basket; success = the filled
  basket + a code-drawn check badge. Product pictures may repeat across product slots (tile, detail, row) — that is
  the same product, not a reused illustration.
  CHECK: in the slot plan, 0 image files shared by two non-product slots.
Write the plan into `.sapientaste/profile.md` (Visuals section): style, palette, one line per slot (with its file).

## 0. Who makes the pictures: 1 ChatGPT, 2 Higgsfield, 3 code (T1, every agent)
WHEN the first picture that must be MADE is planned (illustration, mascot, character, scene, spot art, sticker, badge
art) AND the profile has no `Pictures by:` line with the person's own answer → DO ask ONE question, before building it, with
these three choices in this order (the client's question tool if it has one; `sapientaste-brief` asks it as Q-F):
   "This needs <n> pictures: <list>. Good ones come from an image tool, not from code. Which one can I use? 1) ChatGPT (recommended) 2) Higgsfield 3) Code: I draw them, fine for simple shapes and 3D, but plainer."
- Why: code draws good 3D, charts and simple shapes; its illustrations look plain beside real apps. Never answer for
  them, never recommend code, never leave out ChatGPT or Higgsfield, never call code the default.
- Look at what is there first, and say it in the question ("Higgsfield is already connected", "ChatGPT's image tool is
  built in here"): `visual_routes.py` (§1b) names your route. ChatGPT: they click and paste (§0a).
- Write `Pictures by: ChatGPT | Higgsfield | code | <their tool> (<date>, their words)` in the profile. An old
  `Illustration method: code` line that the person never answered themselves does not count: ask once.
- No answer, they are away, or they said "you decide" / "take your recommendation" (quick jobs too): make them with Antigravity's own image tool (`generate_image`, Google's; say so,
  never call it ChatGPT). Else a simple code drawing in each slot as a stand-in, the list `.sapientaste/pictures.json` with every
  prompt ready (§0a), and the last line of your reply: "The pictures are stand-ins drawn in code. The prompts are ready: say 'pictures' and I open the page." Write `Pictures by: stand-ins, not answered`.
- The tool runs out half-way (daily limit, 429, no credits): never draw the rest in code. Make the hero first, then the rows on the first
  screen. Then show only things that already have a picture (sample plants, dishes, trips: pick those), reuse the finished hero for a state that
  has none, never put one thing's picture under another thing's name (leave that thing out, or show its name alone), leave the open ones in `.sapientaste/pictures.json`, and end with: "<n> pictures are still missing, <tool> is out until
  <time>. ChatGPT or Higgsfield can make them now."
- "It must move", "it changes with the state", "dark mode" and "sharper" are no reasons for code: move the finished picture, make one per
  state and cross-fade, keep the background transparent.
- Your tool gives no transparency (Google's does not) → ask for "a plain pure white background, no shadow, no ground", then
  `python3 $S/trim_art.py --cut-white <picture>.png` cuts it out and trims it.
- No question needed for: their own photos, covers, logos and faces · 3D objects · charts, rings, routes · a sample
  alert, screen or widget · gradients.
**Get them made, after the yes** (you do every step except the clicks in their own account):
| They pick | What you do |
|---|---|
| Antigravity's own image tool (offer it beside the three; it is Google's, not ChatGPT) | nothing to connect: `generate_image`, with the prompts from `picture_page.py prompts` (§0a) |
| ChatGPT, in their own ChatGPT | open the picture page (§0a): they click, ChatGPT draws, they paste the picture back |
| Higgsfield | its MCP is connected → use it. Else: they add `https://mcp.higgsfield.ai/mcp` as a remote server (Plugins → Installed → MCP Servers) and sign in there (a paid plan is needed). Not possible → the picture page (§0a); they paste the prompt at https://higgsfield.ai |
No box around a picture: the tool's white is 253 or 254, not 255, and shows as a faint square → cut the background out (§3b
item 7); on a white HTML page `filter: brightness(1.04)` on the picture (a multiply blend does not fix it); 0 watermarks, nothing
cut off; each list item its own picture, never a crop of a group picture; export at 3× the shown size.
CHECK: 0 AI steps inside the person's ChatGPT (§0a); the question was asked once, with all three choices in this order; 0 icons or emoji in a picture slot; 0 code
drawings shown as finished art without their answer.

## 0a. The picture page: strong prompts out, finished pictures in (T1)
A picture from a real image tool is the biggest difference between a designed app and one that looks AI-made. So WHEN `find_pictures` says a
screen needs a picture that must be made AND the person picked ChatGPT (or pastes into another tool) → DO, in this order:
1. Write `.sapientaste/pictures.json`: the app, the ONE style (look, line, shading, shapes), the art swatches with their roles, and one entry
   per slot: `subject` (exactly what is drawn, one full phrase), `shows` (the feeling or the state), `where`, `shape`, `background`, and
   `moves` (the parts that will move) when it is animated. The format is at the top of `picture_page.py`. Hero first, so the rest match it.
   Never write a loose prompt by hand: the script writes each one complete, in the same words every time.
2. `python3 $S/picture_page.py check .sapientaste/pictures.json` → fix what it names.
3. **They picked your own image tool (`generate_image`):** `python3 $S/picture_page.py prompts .sapientaste/pictures.json`, make the
   first picture, look at it, then the rest with the first one attached as the style to match. Each finished file:
   `python3 $S/picture_page.py take .sapientaste/pictures.json <slot> <file>` cleans it and puts it in place. Nothing for the person to do.
   **They picked ChatGPT:** `python3 $S/picture_page.py page .sapientaste/pictures.json`, in the BACKGROUND. It opens a page on their computer: one
   click copies the prompt and opens ChatGPT, they paste the picture back (or drop it, or save it: a new ChatGPT picture in Downloads is
   found by itself). Say in one line: "A page is open with <n> prompts. Click, let ChatGPT draw, paste the picture back." Go on building the
   screen; the script ends when all are in. A page cannot open (cloud machine) → `page … --static`, or each prompt in its own code block with https://chatgpt.com.
   With a browser panel beside the chat: add `--beside`, open https://chatgpt.com/ there in the same turn, and do what the script prints.
4. Every picture that comes in is checked, cut out and named by the script; a bad one (too small, a painted grey-square background, a
   colour behind it) is refused with the sentence that fixes it. A picture with `moves` arrives a second time as separate parts: one file per part.
5. Then place, trace and animate it yourself (§3 item 4, `sapientaste-animate`): that part needs nothing from the person.
**Never work inside the person's ChatGPT (T1):** the one thing a browser tool may do on chatgpt.com is open it (no reading, typing, sending or downloading), no `codex exec` from another
agent to make pictures, no reading of their login. OpenAI's terms do not allow output to be taken out automatically, and it is their account
that gets closed. The person clicks, sends and copies; you do all the rest. An official connection they switched on (a connected image MCP, their own API key) is fine.
CHECK: 0 slots without a prompt in `pictures.json`; 0 AI clicks or reads on chatgpt.com; a browser panel exists → ChatGPT was open in it in the same turn as the first prompt; `picture_page.py status` says all in, or the missing ones are named in the last line.

## 0b. Detailed code art: the open-source detail kit — offered only when needed
`full/code-detail.md`, beside this file: WHEN the person picked code and a drawing needs soft shadows or highlights, or a flat mascot gets depth → read it first.

## 1b. Pick the app's visual style ONCE (before the first visual) — the person chooses from pictures
1. `python "${CLAUDE_PLUGIN_ROOT:-$PLUGIN_ROOT}/scripts/visual_routes.py" --tools "<your own tool names, comma-separated>"`
   → the ways this setup can make pictures, in order. Use the one the person picked in §0.
2. `visual_styles` (MCP, pass app + mood) → 6 style cards (preview, rules, prompt skeleton). Take the 4–6 that fit.
3. Make one option per style for THIS app's main slot (e.g. the welcome hero), in the app's palette:
   picked ChatGPT or Higgsfield → fill each style's prompt skeleton and generate (their account, their yes from §0).
   Picked code, or stand-ins → `python style_preview.py --palette "<primary>,<secondary>,<ink>,<page>" --subject "<what
   the app is about>"` (the four hex values from the profile's colour scheme; no colour scheme yet → run `sapientaste-color` first).
4. `python style_board.py board.png <options…> --labels "…" --title "<App> · pick a visual style"` → show ONE picture.
   Ask: "Which style? (1–N) — I'll save it for the whole app."
   IF the person does not answer (or nobody can be asked) → take the default for each slot group in this table and say
   so. The profile's existing style wins over the table. `mascot`, `clay`, `sticker` and `block` only when the person
   picks them.

   | Slot group | Slots in it | Default style |
   |---|---|---|
   | product | product tiles, product detail hero, basket / cart rows, product pickers in onboarding — in shopping, grocery, food delivery, recipe and any product-catalogue app (profile `Category` shopping-commerce, or lifestyle-home for recipes) | `product cut-out`: a packshot generated on plain white `#FFFFFF`, cut out, shipped as PNG @2x/@3x with one soft contact shadow (recipe §3c). First build: each product drawn in code as its silhouette (§3c step 1 list) in its own colour + the contact shadow; packshots replace them after the image tool ask |
   | concept | welcome and onboarding concept art, feature explainers, empty states, success, permission, paywall | `line`: ink line art with two small solid accents (generated, traced, tinted with `ink`) |
   | default (any other app, or unsure) | every slot | `line` |

   CHECK: a shopping, grocery, food or catalogue app with `line` in its product slots FAILS unless the person picked
   line for them or supplied the art themselves (provided-art route, §3d; write their words under `Decisions`). Example: good = grocery product tiles as cut-out packshots,
   the empty basket as line art. Bad (a grocery test build) = 26 grocery products as line drawings of one bag shape.
   In step 3 of a catalogue app, make the board's main slot ONE product tile, and put `product cut-out` first.
5. On the pick: `python save_style.py --name … --kind … --palette … --outline … --shading … --mood … --route … --prompt …`
   → `.sapientaste/profile.md` "Visual style". Every later visual uses that prompt skeleton (change only the subject),
   is traced to SVG when generated (product cut-outs stay PNG), and passes `visual_check.py`.
   A catalogue app has 2 slot groups, so 2 styles that share the art swatches (line art: no shadow; cut-outs: one contact shadow). `save_style.py`
   writes ONE `## Visual style` section (a second run replaces it): run it for the concept group, then add a
   `## Product style` section by hand right under it with the same 5 lines (style, palette, outline + shading, made
   by, prompt skeleton).

## 1c. Too few references for a slot (most often onboarding art) — library neighbours first
`full/references.md`, beside this file: WHEN a slot has fewer than 3 close references → read it before you search.

## 1d. Sharp at display size (T1, 2026-11-29)
`full/sharp.md`, beside this file: T1 · WHEN a bitmap ships (a painting, a photo, a made picture) → check its size with this.

## 2. Pick the kind and follow its recipe (`get_craft visuals`, §Kinds)
mascot / character · flat illustration scene · spot illustration · colour-block hero (curved / straight edge) · product
cut-out with sticker outline · 3D object or cluster · photo (full-bleed with scrim, or framed) · abstract shape · device
or UI mock. Each recipe gives measured size, position, gaps, colour strength, outline, shadow and edge rules.
ONE style per slot group (§1b step 4: product, concept): one outline rule and one shading rule each, one palette for all. **Art colours (T1):** only the `art swatches`
line in the profile (printed by `palette.py`: primary, its shade and tint, secondary, its shade, white, one grey, ink)
for abstract art, patterns, icons and mascots. A picture of a real thing (food, sand, wood, an animal, a place) uses its true
colours, as many as it has, each with a light and a dark step, inside the picture only.
Objects with no natural colour (pots, furniture, devices, clouds, grounds, shadows) take the primary, the secondary or
a grey, not beige or cream by habit, never purple or pink. Main shapes are clear colours, not washed out.
Exception: `product cut-out` packshots keep each product's own colours (red passata, yellow pasta) and count as
product photos in the colour budget; only their label band uses the primary.

## 3. Make it: the way the person picked in §0
`full/make.md`, beside this file: T1 · Read it before you make any picture, once the person picked who makes them (§0).

## 3b. Sets of generated art (several drawings that must match) — do it this way
`full/sets.md`, beside this file: WHEN 2 or more generated drawings must match → read it first.

## 3c. A catalogue of N products (4 or more products from one catalogue on a grid, shelf or list)
`full/catalogue.md`, beside this file: WHEN a grid, shelf or list shows 4 or more products → read it first.

## 3d. Provided art (the person already has the pictures and no budget for more)
WHEN the person supplies finished art (their own drawings or photos, or images generated earlier) and says there is
no budget for new ones → DO:
1. Their art sets the style for the slots it covers, even when §1b's default differs (a grocery shop with paid line
   drawings ships line art). Save it with `save_style.py` and write their words under `Decisions`.
2. Process it with the same recipe as generated art (§3b items 4, 7, 8, 9; §3c test). Every file you make from it
   goes in `work/ASSETS.md` (image → slot → variant → size).
3. Look-alikes that §3c flags and you cannot regenerate: keep every product. Tell the pair apart in code, ONE of
   (closed list, if unsure 1): (1) a code-drawn label band on the pack carrying the product's own short name or
   weight in 11 pt ink; (2) a different visible feature drawn in code at the window / lid (2–3 strokes); (3) never
   show the pair side by side: different rows or rails. Log the pair as T2 in the check report.
4. Missing slots (no provided picture fits the welcome hero, success, …): compose from the provided pieces (§1,
   "one picture per slot job") or build in code. Never reuse one picture in two non-product slots.
CHECK: 0 products dropped; every provided image used or listed as unused with the reason; 0 non-product slots sharing
a file.

## 4. Tools on the person's Mac — ask once, never before the first design
WHEN the first design has been shown AND a dropped image needs cutting out or tracing (§3 item 4) → DO run
`sh "${CLAUDE_PLUGIN_ROOT:-$PLUGIN_ROOT}/scripts/setup-visuals.sh" --check`. If anything is missing, show the list
with one line each on the exact reason for THIS image ("vision_mask — to lift the plant off its white background"),
ask ONE question ("Install these now?"), and on yes show the commands `setup-visuals.sh --commands` prints (Homebrew,
a Python venv in ~/.sapientaste, npm) for the person to run in Terminal, or run them in this session if they ask. On no, keep the stand-in in the slot and say in one line what the image will need later.
Never ask for these before the first design is shown. Detailed code art (shadows and
highlights) adds `--detail` (§0b), offered only then.

## 5. Check before showing
Generated backgrounds and scenes: crop 100 × 100 pt at the size shown and look. FIX uneven outline weights, faded or
washed fills, banding or speckle (often from quantizing or upscaling a raster). Re-make it as vector (traced with
`trace_art.py`, or a scene drawn in code from flat shapes) rather than shipping a soft raster.
`python "${CLAUDE_PLUGIN_ROOT:-$PLUGIN_ROOT}/scripts/visual_check.py" <screenshot> x0 y0 x1 y1 --kind hero|mascot|empty|row|3d|photo`
on every visual slot: FIX an empty slot or an icon in a visual slot, faded colour (chroma < 0.25; top apps ≈ 0.45–0.55),
off-centre art, crowded edges, cut-out halos, hard or dark shadows (flat art: no shadow; 3D / products: soft and low).
Never copy a reference's artwork or characters — references set size, place and style level, not the drawing.

## Checks (pass / fail) — all must be yes before a visual is shown
1. T1 · Does every visual slot found in section 1 hold a real visual (0 empty slots, 0 icons standing in for a visual)?
2. T1 · Does `visual_check.py` pass on every slot (chroma ≥ 0.25, centred, ≥ 12 pt of room, no halo)?
3. T1 · Does every visual use only the profile's `art swatches` plus at most 1 content-true colour, and does `colour_check.py` print `RESULT: PASS` on the screen?
4. T1 · Is there exactly 1 visual style per slot group (one outline rule, one shading rule each), saved in the profile as `Visual style` (and `Product style` for a catalogue app)?
5. T1 · Did the person pick the style from ONE board picture (or was the recommended style taken and stated)?
6. T1 · Was the person asked before any call that spends their own credits or key?
7. T2 · Is every generated image traced to vector (`trace_art.py`: mean < 6, edge < 14), or shipped as a template vector when it has one colour?
8. T2 · Does every drawing 48 pt or wider show a stroke of 1.2–2 pt at its display size, with the variant chosen by the §3b item 4 formula?
9. T2 · Does each animated visual have a Reduce Motion version that is fully drawn and still?
10. T1 · Does no visual copy a reference app's artwork, character or logo?
11. T1 · In dark mode, is every art line ≥ 3:1 against what it sits on (lines drawn on a colour fill keep dark ink `#111111`; only lines on the page flip to white)?
12. T1 · Does the art sit straight on the page, with no card, tint square or shelf behind it (unless that card is a tappable control)?
13. T2 · Does the art enter with fade + scale from 0.94 to 1 and one soft spring (0.5 s, bounce ≤ 0.15), never with a wipe or slide? (One exception: line art may grow from its anchor with the §3b item 5 reveal mask instead — pick ONE of the two per app and write it in the profile.)
14. T2 · Is a label placed over or above art centred on it, with ≥ 16 pt of gap?
15. T1 · Shopping, grocery, food or catalogue app: do its product slots use `product cut-out` (or a style the person picked for them)?
16. T1 · Catalogue of 4+ products: 0 shared silhouettes per category in the table, 0 same-looking pairs (outline IoU ≥ 0.85 AND ink IoU ≥ 0.35) unless §3d was applied, and 0 products dropped for art (§3c)?
17. T1 · Under 48 pt: is every drawn visual a thumbnail variant (contour + 1 accent + 1 identifying detail at 44 pt), never the full drawing, and can each one be named with its label covered?
22. T1 · Does every non-product slot (welcome hero, empty, success, paywall) hold its own picture, with 0 files shared between them (§1)?
23. T1 · Dark capture: does every opening in the art (a handle loop, a ring's centre) show the page colour, never `artFill` (§3b item 7)?
18. T1 · Generated art with a body fill: is the glow removed (alpha < 60 % → 0) and the body kept as its own `artFill` layer, re-tinted in dark?
19. T2 · Multi-layer art: are the silhouette, ink and accent layers separate template images on one canvas, and does the catalogue build (AppIcon set present)?
20. T2 · Did every Higgsfield batch call hold at most 8 images?
24. T1 · Was `find_pictures` called with every screen, and does every slot hold its picture (0 empty, 0 icons, 0 emoji; `picture_check.py` prints none)?
24b. T1 · Was the §0 question asked once, before the first made picture, with ChatGPT, Higgsfield and code in that order, and the person's own answer written in the profile?
25. T1 · Not answered: do the stand-ins have their prompts in `.sapientaste/art-prompts.md`, and did you say in one line that they are stand-ins?
26. T1 · Did every file in `.sapientaste/drops/` go through §3 item 4 (cut out, palette matched, illustrations always traced to SVG (packshots and photos stay PNG), placed in its slot, checks PASS)?
27. T1 · Was 0 install asked for before the first design was shown (§4)?
21. T2 · When a slot had fewer than 3 close references, were the §1c neighbour rows tried, with 0 internet searches without a trigger and the person's yes?
