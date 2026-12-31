## 0b. Detailed code art: the open-source detail kit — offered only when needed
WHEN `Pictures by: code` AND an illustration needs detail beyond flat shapes (cel shadows, highlights, rim
light, a "ChatGPT feel") AND the first design has been shown AND `setup-visuals.sh --check --detail` lists the
detail kit as missing → DO offer it ONCE, in plain words, with the one command:
   "For this level of detail (soft shadows and highlights) I can draw it in code with two free open-source tools. Install
   them? `sh setup-visuals.sh --commands --detail` prints the commands to run in Terminal."
- What it gives: `skia-pathops` (Skia boolean path ops) or `shapely` cut each shadow / highlight shape out of its body
  shape, so the shadow never spills past the edge; `resvg` renders the SVG back to PNG to check it; `svgo` cleans the
  paths and keeps the animatable ids; `vtracer` still traces ChatGPT art. (resvg, svgo, vtracer come with the base
  visuals kit.) Inkscape CLI only for heavy stroke-to-path work, and only if the person already has it.
- On no, or before the first design: flat code art (one shadow tone as a plain offset shape), or ask again for ChatGPT.
- Write `Detail kit: yes | no (<date>)` in the profile; never offer it again in this project.
CHECK: 0 offers before the first design was shown; ≤ 1 offer per project; every shadow / highlight sits inside its body.

**Flat-mascot depth.** WHEN a flat mascot or
character gets depth → DO exactly: 2 cel-shadow tones (mid + deep, each = body − the body shifted toward the light,
cut with skia-pathops DIFFERENCE, kept inside the body) + 1 soft ground shadow — only when the person asks for depth: the owner's newer
rule is that mascots are flat, with no shadow. Objects and scenes follow `get_craft drawn-art` "The hero picture". NEVER white gloss, glint, rim light or
bounce light (they read as AI glow). Sparks / action marks = ONE even radial burst from the hand or the source, at
equal angles (e.g. 3 dashes at −125°, −85°, −45°, r 15 → 24 pt), growing out of it — never a stray dash at another
angle. CHECK: 0 white highlight layers; 2 shadow tones; every spark on the same radial pattern.
