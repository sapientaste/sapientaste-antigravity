## 3b. Sets of generated art (several drawings that must match) — do it this way
1. Generate ONLY the organic part of each drawing (the plant's leaves, the character, the food), with one fixed anchor
   in the prompt: "all stems meet at one point at the bottom centre; no pot, no ground, no shadow", and the shared pot or plate ONCE, as its own picture. Use the same
   prompt skeleton for every item; change only the subject.
2. A shared pot or plate is that one picture, placed under every item. Only geometric moving parts are code (frame, gauge, ring, water line): each is then identical across the set,
   takes the palette tokens, and can animate (a water line, a fill, a ring).
3. Single-colour art (line art, silhouettes): trace it as ONE colour and ship it as a template vector tinted with the
   `ink` token. Dark mode then works with no second asset.
4. Stroke weight on screen (drawings shown at 48 pt and wider; under 48 pt use item 9). Target `1.5 pt`, allowed
   `1.2–2 pt`, measured at the size the drawing is displayed. Choose the variant from that target, never from a size
   cut-off and never by scaling one file down:
   1. Measure the stroke width `s_px` in the source image: the median of 5 strokes, in pixels across.
   2. For each display width `D_pt` the drawing is shown at: on-screen stroke `w_pt = s_px × D_pt / W_px`
      (`W_px` = the source image's width in pixels).
   3. IF `1.2 ≤ w_pt ≤ 2` → use the plain file.
      IF `w_pt < 1.2` → make a thick variant: dilate the traced mask by `r_px = (1.5 × W_px / D_pt − s_px) / 2` px on
      each side. Before dilating, pad the canvas on top / left / right by `r_px + 8` px, or tips are clipped flat.
      IF `w_pt > 2` → make a thin variant: erode the mask by `r_px = (s_px − 1.5 × W_px / D_pt) / 2` px, but never
      by more than `(s_min − 2) / 2` px, where `s_min` = the THINNEST of the 5 measured strokes (eroding past it
      deletes every thinner line: labels, leaf veins). IF the cap stops it short of 2 pt → keep the result; a drawing
      shown at 200 pt or wider may show up to 3 pt strokes (log it as T2), never a drawing with missing lines.
   4. Display widths within ± 25 % of each other share one variant.
   5. After dilating, look at the capture: every gap the drawing shows (a window, the space between two lines) stays
      ≥ 2 pt open. IF a gap closes (a 64 pt bag whose window turns into a black blob) → use the item 9 thumbnail
      variant for that size instead.
   CHECK: on every capture the drawn stroke measures `1.2–2 pt` (up to 3 pt at 200 pt+, logged); 0 lines lost; 0
   closed gaps.
   Example: `W_px` 1024, `s_px` 6. Tile at 133 pt → `w_pt` = 0.78 → thick variant, `r_px` = (11.55 − 6) / 2 ≈ 3 px →
   1.5 pt. Detail at 300 pt → `w_pt` = 1.76 → plain file. Bad: one "× 2.5" bold file for every size under 240 pt →
   ≈ 3.7 pt strokes on 133 pt tiles; the detail clogs.
5. Entrance motion for line art: reveal from the anchor point outward (mask growing from the bottom, 0.9 s,
   decelerating), then an idle sway of ≤ 2° around the anchor. Reduce Motion: fully drawn, still.
6. Colour: the picked style's accents only (rule C9 of `get_craft colour-system`). `colour_check.py` must PASS.
7. Body fill and glow (gpt_image_2_6 on a transparent background, and any model that does the same). WHEN line or
   one-colour art is generated with a transparent background → expect a white body fill inside the outline and a soft
   white glow around it, even when the prompt says "no fills". DO:
   1. Remove the glow: every pixel with alpha < 153 (60 %) → alpha 0; every other pixel → alpha 255.
   2. Split the image into layers on the same canvas: **silhouette** = every opaque pixel; **ink** = opaque pixels
      with luminance < 50 %; **accent** = opaque pixels with chroma ≥ 0.12.
   3. Openings. IF the image has no body fill (the inside of the outline is transparent) you fill its holes to make
      the silhouette — but keep every OPENING transparent: an enclosed region the object has no surface across.
      Openings (closed list): a handle loop (basket, bag, mug, kettle), the centre of a ring / donut / bagel / pretzel
      loop, the gap between two bag handles, scissor or key loops. Everything else enclosed is body and gets filled.
      Run the snippet below; it numbers every enclosed region ≥ 1 % of the art's box on `holes.png`; fill the body
      ones, keep the openings: `python - in.png sil.png 3,5` (the numbers of the regions to keep open).
   4. Keep the silhouette as the body-fill layer, tinted with the token `artFill`. Add `artFill` to the theme file as
      an alias: light = `page` (`#FFFFFF`), dark = `surface` (`#1A1A1A`). Never bake the white body into the ink file
      (in dark mode it becomes a white blob) and never delete it (lines then float over whatever is behind).
   CHECK: 0 semi-transparent pixels more than 2 px outside the silhouette edge; in the dark capture the body is
   `#1A1A1A` and ink lines are ≥ 3:1 on it; the centre of every opening shows the page colour, never `artFill` (a
   basket whose handle arch is filled reads as a grey dome on `#000000`).
   ```sh
   ~/.sapientaste/venv/bin/python - in.png sil.png [keep-open numbers, e.g. 3,5] <<'EOF'
   import sys; from PIL import Image, ImageDraw
   a = Image.open(sys.argv[1]).convert("RGBA").getchannel("A").point(lambda v: 255 if v >= 153 else 0)
   W, H = a.size; f = Image.new("L", (W + 2, H + 2), 0); f.paste(a, (1, 1)); ImageDraw.floodfill(f, (0, 0), 128)
   f = f.crop((1, 1, W + 1, H + 1)); px = f.load(); bb = a.getbbox(); area = (bb[2] - bb[0]) * (bb[3] - bb[1])
   keep = {int(k) for k in (sys.argv[3].split(",") if len(sys.argv) > 3 else [])}; holes = []; n = 0
   for y in range(0, H, 4):
       for x in range(0, W, 4):
           if px[x, y] == 0:                            # enclosed and transparent: one hole, flood it with its id
               n += 1; ImageDraw.floodfill(f, (x, y), 10 + n % 100); px = f.load()
               s = sum(1 for yy in range(0, H, 4) for xx in range(0, W, 4) if px[xx, yy] == 10 + n % 100) * 16
               if s >= 0.01 * area: holes.append((n, x, y, s))
   sil = f.point(lambda v: 0 if v == 128 else 255).load()
   out = Image.new("L", (W, H), 0); o = out.load(); dbg = Image.open(sys.argv[1]).convert("RGB"); d = ImageDraw.Draw(dbg)
   ids = {10 + h[0] % 100: h[0] for h in holes}
   for y in range(H):
       for x in range(W):
           v = px[x, y]
           o[x, y] = 0 if v == 128 or (v in ids and ids[v] in keep) else 255
   for h in holes:
       d.text((h[1], h[2]), str(h[0]), fill=(255, 0, 0)); print("hole %d at (%d, %d): %.1f %% of the box" % (h[0], h[1], h[2], 100 * h[3] / area))
   out.save(sys.argv[2]); dbg.save("holes.png")
   EOF
   ```
   ```sh
   ~/.sapientaste/venv/bin/python - in.png out.png <<'EOF'
   import sys; from PIL import Image
   im = Image.open(sys.argv[1]).convert("RGBA"); a = im.getchannel("A").point(lambda v: 255 if v >= 153 else 0)
   im.putalpha(a); im.save(sys.argv[2])
   EOF
   ```
8. Multi-layer template art (SwiftUI). WHEN a drawing has a body fill, ink lines and an accent (item 7) → DO:
   1. Ship each layer as its own template image in the asset catalogue, all on the SAME canvas size:
      `Assets.xcassets/<name>-silhouette.imageset`, `<name>-ink.imageset`, `<name>-accent.imageset`, each holding the
      SVG (or PDF) and a `Contents.json` with
      `"properties": { "template-rendering-intent": "template", "preserves-vector-representation": true }`.
   2. Stack them in one view: `ZStack { layer("<name>-silhouette").foregroundStyle(Theme.artFill);
      layer("<name>-ink").foregroundStyle(Theme.ink); layer("<name>-accent").foregroundStyle(Theme.primary) }`, where
      `layer` = `Image(name).renderingMode(.template).resizable().scaledToFit()`. Light and dark change only the
      tokens; there is 1 file per layer, never a dark copy. (Expo: one `react-native-svg` component per layer with
      `fill` from the theme.)
   3. Make sure the catalogue builds: IF it has no `AppIcon.appiconset` and the target names `AppIcon`
      (`ASSETCATALOG_COMPILER_APPICON_NAME`) → add `Assets.xcassets/AppIcon.appiconset/Contents.json` with
      `{"images":[{"idiom":"universal","platform":"ios","size":"1024x1024"}],"info":{"author":"xcode","version":1}}`.
      Without it `actool` fails the build.
   CHECK: the build succeeds; the 3 layers line up (0 px offset at @3x); the dark capture is re-tinted with no second
   asset.
9. Small sizes. WHEN a drawn visual (line, one-colour or multi-layer) is displayed under 48 pt (basket rows, bar
   thumbnails, chips, list rows) → DO ship a thumbnail variant: the silhouette's outer contour (a `1.5 pt` `ink`
   stroke at its display size, filled with `artFill`) + ONE accent mark (the label band, the leaf) + ONE identifying
   interior detail redrawn at `1.5 pt` (closed list: the window with 2–3 strokes of what is inside it · the egg cups ·
   the lid band of a jar · the cap of a bottle · the crust score of a loaf · the wedge's holes). At 28–36 pt (bar
   thumbnails) the detail may go. Never the full drawing scaled down. Product cut-outs (PNG packshots) stay whole under 48 pt, drop their shadow and fill ≥ 80 % of
   their box.
   CHECK: 0 full drawings under 48 pt; each thumbnail has at most 3 parts (contour + 1 accent + 1 detail); in one list,
   cover the names: every 44 pt thumbnail can still be named (an egg box and a honey jar drawn as two rounded blobs,
   or spaghetti as a bare rectangle, FAIL).
   Example: good = a 44 pt basket row with the bag's contour, its window with 3 pasta strokes, and its green leaf.
   Bad = the full fusilli drawing at 30 pt, which reads as a smudge.
