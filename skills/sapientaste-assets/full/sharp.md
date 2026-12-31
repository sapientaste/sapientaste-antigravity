## 1d. Sharp at display size (T1, 2026-11-29)
WHEN a bitmap (painting, photo, generated art) ships → DO check `source px ≥ shown pt × 3 × 0.95` on both axes; over a
2,000 px long side, slice it into tiles and draw only the visible tiles. A panorama wider than a model's aspect limit is
repainted in overlapping 21:9 4K sections (GPT Image 2.6, quality max) from the original as reference, then aligned
(±40 px search), colour-matched on the overlaps and feather-blended. Never ship a downscaled copy and stretch it.
CHECK: `sapientaste-check` row 31 PASS. EXAMPLE: fail = 8,487 × 1,020 px painting shown 1,476 px tall; pass = 13,691 ×
1,648 px in 6 tiles.
