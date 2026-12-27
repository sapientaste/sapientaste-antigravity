## 3c. A catalogue of N products (4 or more products from one catalogue on a grid, shelf or list)
WHEN a screen shows 4 or more products of one shop, menu or collection → DO these steps before spending any credit:
1. Write the catalogue table: product · category · silhouette · visible feature · own colour.
   Silhouette (only these): tall box · short wide box · bag with window · plain bag · net bag · jar · bottle ·
   can / tin · carton · tray with film · pouch · tube · bunch · single loose item · wedge / block · loaf · egg box ·
   cup / tub.
2. Give each product a silhouette so that 0 products in the same category share one. Across the whole catalogue a
   silhouette repeats at most 3 times, only in different categories, and each repeat differs in visible feature AND
   own colour. IF a category has more products than free silhouettes → change the visible feature of the repeat and
   it must pass the outline test in step 5.
   CHECK (before generating): per category, 0 duplicate silhouettes in the table. A grocery test build failed this:
   apples and lemons were both "net bag"; fusilli and orzo were both "bag with window".
3. ONE prompt skeleton for all, with a fixed anchor: "one <product>, <silhouette>, <visible feature>, packshot, front
   view, centred, standing on its base at the bottom centre, filling 80 % of the height, plain white #FFFFFF
   background, soft even studio light from the top left, no shadow, no text, no logos, no real brands, the label is a
   plain band in <primary hex> with <one mark>". Change only product, silhouette and visible feature. (Line style: the
   same skeleton with "ink line art" in place of "packshot".)
4. Generate in calls of at most 8 images (Higgsfield's limit, section 3).
5. Cut out each image, then run the outline test on every pair inside a category and on every repeated silhouette:
   ```sh
   ~/.sapientaste/bin/vision_mask in.png mask.png
   ~/.sapientaste/venv/bin/python - in.png mask.png out.png <<'EOF'
   import sys; from PIL import Image
   im = Image.open(sys.argv[1]).convert("RGBA"); m = Image.open(sys.argv[2]).convert("L").resize(im.size)
   m = m.point(lambda v: 255 if v >= 153 else 0); im.putalpha(m); b = m.getbbox()
   im.crop((max(0, b[0]-8), max(0, b[1]-8), min(im.width, b[2]+8), min(im.height, b[3]+8))).save(sys.argv[3])
   EOF
   ~/.sapientaste/venv/bin/python - a.png b.png <<'EOF'
   import sys; from PIL import Image
   def mask(p):
       a = Image.open(p).getchannel("A"); a = a.crop(a.getbbox()); w = max(1, round(a.width * 128 / a.height))
       c = Image.new("L", (512, 128)); c.paste(a.resize((w, 128)), ((512 - w) // 2, 0)); return [v > 127 for v in c.getdata()]
   x, y = mask(sys.argv[1]), mask(sys.argv[2])
   print("IoU %.2f" % (sum(p and q for p, q in zip(x, y)) / max(1, sum(p or q for p, q in zip(x, y)))))
   EOF
   ```
   Then, for every pair with outline IoU ≥ 0.85, compare the INTERIOR lines (ink = opaque pixels darker than 50 %,
   thickened 4 px so 1 px offsets don't count), at the same scale:
   ```sh
   ~/.sapientaste/venv/bin/python - a.png b.png <<'EOF'
   import sys; from PIL import Image, ImageFilter
   def ink(p):
       im = Image.open(p).convert("RGBA"); a = im.getchannel("A").point(lambda v: 255 if v >= 153 else 0)
       L = im.convert("L"); b = a.getbbox()                 # the box of the art itself, not of its glow
       m = Image.eval(L, lambda v: 255 if v < 128 else 0); m.paste(0, mask=a.point(lambda v: 255 - v))
       m = m.filter(ImageFilter.MaxFilter(9)).crop(b); w = max(1, round(m.width * 128 / m.height))
       c = Image.new("L", (512, 128)); c.paste(m.resize((w, 128)), ((512 - w) // 2, 0)); return [v > 127 for v in c.getdata()]
   x, y = ink(sys.argv[1]), ink(sys.argv[2])
   print("ink IoU %.2f" % (sum(p and q for p, q in zip(x, y)) / max(1, sum(p or q for p, q in zip(x, y)))))
   EOF
   ```
   SAME-LOOKING = outline IoU ≥ 0.85 AND ink IoU ≥ 0.35 (the same bag drawn twice with different window contents).
   An outline match with different insides (a jar vs a crisp pouch, ink IoU ≤ 0.34) is NOT a duplicate.
   Measured on a 26-product grocery set: 4 windowed pasta bags 0.97–0.98 / ink 0.43–0.52 and apples vs lemons (net
   bags) 0.86 / 0.37 = same-looking; crackers vs cookies 0.99 / 0.30, honey vs lentils 0.93 / 0.21 = different.
   IF same-looking → regenerate one of the two with another silhouette from step 1's list. IF regeneration is not
   possible (no budget, provided art) → follow §3d. **Never remove a product from the catalogue to pass this test**:
   the shop's range is the founder's, not the art's.
6. Draw the shared parts in code, identical for every product: the tile, and one contact shadow under the base
   (ellipse 70 % of the object's width, 8 pt tall, black at 8 % opacity, blur 8 pt). Every product's base sits at the
   same y in its tile.
CHECK (T1): 0 duplicate silhouettes per category; 0 same-looking pairs (outline ≥ 0.85 AND ink ≥ 0.35) unless §3d
was applied; 0 products dropped for art reasons; every base at the same y (± 1 pt).
Example: good = spaghetti tall packet, fusilli bag with window, orzo short wide box, passata bottle. Bad = 26 products
drawn as one bag shape with a different glyph.
