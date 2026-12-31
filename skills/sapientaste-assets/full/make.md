## 3. Make it: the way the person picked in §0
Order of authority: the person's own art and words > this skill > your own defaults.
1. **In code** (they picked code, or it is a stand-in, 3D, a chart, a mock): the app's own stack: SwiftUI shapes, `Canvas`,
   `Path` · Expo / React Native: `react-native-svg` or Skia · web: SVG, Canvas, Three.js. Recipes: `get_craft visuals`
   §Code-built, `get_craft drawn-art`.
2. **The person's own material.** Their product photos → cut-out on-device and a 3–4 pt sticker outline; their logo,
   photos, brand art.
3. **With ChatGPT or Higgsfield** (or the tool they named). One picture first, in the app's style; look at it; then the rest.
   1. Put every picture in `.sapientaste/pictures.json` (§0a); the script writes the prompts.
   2. Make it the way the §0 table and §0a say, and go on building the rest of the screen while you wait.
   2b. **Never the clipboard, never a search (T1).** The routes are: your own image tool, a connected image MCP, or the picture page. Never
      copy, paste, read or write the person's clipboard (no `pbcopy` / `pbpaste`), never drive ChatGPT in their browser, and never search their
      home folder or another app's folders for a file. Only the picture page looks in `~/Downloads`, only for a new ChatGPT or Gemini
      picture, only after their click. CHECK: 0 clipboard reads or writes; 0 file searches outside the project.
   3. What the prompt holds (`picture_page.py` writes it; write it yourself only for Higgsfield): ONE per slot, style-locked to the theme already picked for this app. Build it from
      the profile's `Visual style` prompt skeleton (change only the subject) and include all of: the subject · the
      kind (from §2) · "use only these colours:" + the art-swatch hex values, each with its role (primary, shade,
      tint, secondary, ink, white, grey) · the light ("soft even light from the top left") · the outline rule and
      the shading rule of the style · the shape language (corner roundness, stroke weight, proportions) · framing
      ("centred, filling 80 % of the frame, generous empty margin") · size and aspect from the table below · the
      background from the table below · "no beige, no cream, no purple, no pink, no text, no letters, no logos, no
      real brands".

      | Slot kind | Size, aspect | Background |
      |---|---|---|
      | welcome / onboarding hero, empty state, success, paywall art, mascot pose | 2048 × 2048 px, 1:1 | ChatGPT: "transparent background PNG"; Higgsfield: settings `background: transparent`, `output_format: png`, and "transparent background, no ground, no shadow" in the prompt |
      | product packshot | 2048 × 2048 px, 1:1 | plain white `#FFFFFF`, "no shadow" (the code adds the contact shadow) |
      | full-bleed photo hero | 1152 × 2048 px, 9:16 | the scene itself; "quiet area in the top third for text" |
      | wide banner or card art | 2048 × 1152 px, 16:9 | plain white `#FFFFFF` |
      IF unsure → 2048 × 2048 px, 1:1, plain white `#FFFFFF`.
   4. Several slots need generated art → one prompt per slot in the same message, same skeleton, only the subject
      changes, each with its own file name.
   Higgsfield MCP (`generate_image_batch`), when connected and the person agreed to use it: at most 8 images per call.
   Per picture: `model: auto`, `use_case: illustration` (`characters` for a mascot), `aspect_ratio: 1:1`, `background:
   transparent`, `output_format: png`. Say the price first (`estimate_image_cost`; measured: 0.75 credits a picture, 30 s,
   2048 px). Then `jobs_wait`, and download each `result_url` into the project with `curl -o`; never link to it.
   Then, BEFORE you open any of them, run `~/.sapientaste/venv/bin/python $S/trim_art.py <files>`, whatever tool made them: it proves the
   picture is transparent, clears the colour hidden under it and trims the wide empty margin that makes art look too
   small. A grey or white background in your image viewer is not proof: some viewers ignore transparency, so trust the
   script, never pay for the picture again. Place the art whole (`contain`, `scaledToFit`), never cropped. CHECK: the art itself, not its empty frame, has the size find_pictures gives.
   The account runs 8 jobs at a time; jobs 9 and up in the same call are refused (no charge, but no image). 26 images →
   4 calls of 8, 8, 8, 2. Wait for a call's jobs (`jobs_wait`) before sending the next.
4. **Drops → the slot.** WHEN the picture page ends, a file appears in `.sapientaste/drops/`, or the person says "done" → DO, per file
   (one from the page is already checked, cut out and trimmed: go to item 4; one they saved there by hand: `picture_page.py take` first):
   1. Match it to its slot by file name (`<slot>.png`). IF the name matches no slot → the slot whose prompt you gave
      last.
   2. Size: source px ≥ shown pt × 3 × 0.95 on both axes (§1d). IF smaller → use it, log T2, and ask once for a larger
      export.
   3. Cut out the background. Transparent PNG (ChatGPT) → remove the glow and keep the body fill (§3b item 7). Plain
      white background → `~/.sapientaste/bin/vision_mask in.png mask.png`, then the cut-out snippet in §3c step 5.
      Photo heroes are not cut out.
   4. Match the app palette. Flat, line or character art → trace it (step 5), then snap every SVG fill and stroke to
      the nearest art swatch:
      ```sh
      python3 - out.svg "<art swatches from the profile, comma-separated hex>" <<'EOF'
      import re, sys
      p, sw = sys.argv[1], [s.strip() for s in sys.argv[2].split(",")]
      six = lambda h: h if len(h) == 7 else "#" + "".join(c * 2 for c in h[1:])
      rgb = lambda h: tuple(int(six(h)[i:i + 2], 16) for i in (1, 3, 5))
      near = lambda h: min(sw, key=lambda s: sum((a - b) ** 2 for a, b in zip(rgb(h), rgb(s))))
      t = open(p).read()
      t, n = re.subn(r'(fill|stroke)="(#[0-9a-fA-F]{6}|#[0-9a-fA-F]{3})"', lambda m: f'{m.group(1)}="{near(m.group(2))}"', t)
      open(p, "w").write(t); print(n, "colours snapped to", len(sw), "swatches")
      EOF
      ```
      Photos and product packshots keep their own colours (content-true); only check them in step 7.
   5. Trace to SVG ONLY when it animates (moving parts, a draw-on reveal, a mascot rig) or is one-colour line art:
      `python "${CLAUDE_PLUGIN_ROOT:-$PLUGIN_ROOT}/scripts/trace_art.py" in.png out.svg --name <slot>`
      → true colours, thin lines and small eyes kept, SVGO-clean, and a verdict in `use`. `svg` → ship the SVG. `png` → the picture has more
      detail than flat shapes hold (texture, soft shading, hair-thin strands): ship the PNG, never the worse copy.
      Moving parts are their own files already (`<slot>-body.png`, `<slot>-<part>.png` from `moves`): trace each one, stack them over the
      whole picture until they line up, set each part's turning point at its joint, and move them. PNG parts move exactly the same way.
      Everything that stands still ships as PNG @2x and @3x.
   6. Put it in the slot in place of the code art: SwiftUI → `Assets.xcassets/<slot>.imageset` (PNG @2x/@3x, or the
      SVG with `preserves-vector-representation`) · Expo → `assets/` + `require` · web → `public/`. Keep the slot's
      frame, size and position unchanged.
   7. Check: capture the screen, run `visual_check.py` on the slot (§5) and `python3 $S/colour_check.py <capture>` on
      the screen (`$S` = the plugin's `scripts` folder), in each mode the app has. Fix every FIX / FAIL before showing.
   CHECK: every dropped file is in its slot or listed as unused with the reason; `visual_check.py` and
   `colour_check.py` PASS; the slot's frame did not move.
   EXAMPLE: good = `drops/welcome.png` (white background) → vision_mask cut-out → traced, 7 colours snapped to the
   swatches → `welcome` imageset → visual_check PASS. Bad = the raw download dropped into the slot with its white box.
5. **3D, matched to the app's stack:** SwiftUI → RealityKit / SceneKit; Expo / React Native → react-three-fiber;
   web → three.js (procedural objects: coins, discs, vinyl, clay shapes, cards). Keep it light, Reduce Motion fallback.
   3D is the one kind of art code does well: build it without asking.
