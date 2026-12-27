## 3. Make it: the way the person picked in §0
Order of authority: the person's own art and words > this skill > your own defaults.
1. **In code** (they picked code, or it is a stand-in, 3D, a chart, a mock): the app's own stack: SwiftUI shapes, `Canvas`,
   `Path` · Expo / React Native: `react-native-svg` or Skia · web: SVG, Canvas, Three.js. Recipes: `get_craft visuals`
   §Code-built, `get_craft drawn-art`.
2. **The person's own material.** Their product photos → cut-out on-device and a 3–4 pt sticker outline; their logo,
   photos, brand art.
3. **With ChatGPT or Higgsfield** (or the tool they named). One picture first, in the app's style; look at it; then the rest.
   1. Write one prompt per picture (step 3 below) into `.sapientaste/art-prompts.md`.
   2. Make it the way the §0 table says. They paste it themselves → send all prompts in one message, each with its file
      name, and go on building the rest of the screen while you wait.
   2b. **Getting the picture yourself (T1): a connected tool first, never the clipboard.** WHEN you make the picture yourself
      (the person picked a tool in §0) → DO use the first route that exists, in this
      order (`visual_routes.py` lists them): (a) your own image tool, ChatGPT through Codex, or a connected image MCP; (b) only when none exists, the
      person's browser tab: type the prompt with the browser tool,
      save the image with the page's own download button, then look for the file ONLY in `~/Downloads` and the
      browser's set download folder. Never copy, paste, read or write the person's clipboard (no clipboard tool, no
      `pbcopy` / `pbpaste`, no "copy image"), and never search their home folder or another app's folders (clipboard
      history, messages, photos, their private archives) for the file. IF the file is not found there → ask the
      person to save it as `.sapientaste/drops/<slot>.png`.
      CHECK: 0 clipboard reads or writes; 0 file searches outside the project, `~/Downloads` and the browser's
      download folder; the browser used only when no API route existed.
   3. The prompt: ONE per slot, ready to paste, style-locked to the theme already picked for this app. Build it from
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
4. **Drops → the slot.** WHEN a file appears in `.sapientaste/drops/` (or the person says "done") → DO, per file:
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
      `python "${CLAUDE_PLUGIN_ROOT:-$PLUGIN_ROOT}/scripts/trace_art.py" in.png out.svg --cutout --colors 8 --name <slot>`
      → flat true colours, one `<g id>` per colour region (ready to animate), SVGO-clean, and it prints how closely the
      SVG matches (good: mean < 6, edge < 14). Split moving parts (eyes, arms, coins) into their own groups. Everything
      else ships as PNG @2x and @3x.
   6. Put it in the slot in place of the code art: SwiftUI → `Assets.xcassets/<slot>.imageset` (PNG @2x/@3x, or the
      SVG with `preserves-vector-representation`) · Expo → `assets/` + `require` · web → `public/`. Keep the slot's
      frame, size and position unchanged.
   7. Check: capture the screen, run `visual_check.py` on the slot (§5) and `python3 $S/colour_check.py <capture>` on
      the screen (`$S` = the plugin's `scripts` folder), light and dark. Fix every FIX / FAIL before showing.
   CHECK: every dropped file is in its slot or listed as unused with the reason; `visual_check.py` and
   `colour_check.py` PASS; the slot's frame did not move.
   EXAMPLE: good = `drops/welcome.png` (white background) → vision_mask cut-out → traced, 7 colours snapped to the
   swatches → `welcome` imageset → visual_check PASS. Bad = the raw download dropped into the slot with its white box.
5. **3D, matched to the app's stack:** SwiftUI → RealityKit / SceneKit; Expo / React Native → react-three-fiber;
   web → three.js (procedural objects: coins, discs, vinyl, clay shapes, cards). Keep it light, Reduce Motion fallback.
   3D is the one kind of art code does well: build it without asking.
