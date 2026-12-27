## 1c. Too few references for a slot (most often onboarding art) — library neighbours first
WHEN `find_by_category` (with `component` = the slot's screen, for example `onboarding` or `empty-state`) returns a
`thin` block or fewer than 3 close references → DO, stopping as soon as you hold 3:
1. Call `find_by_category` again for each neighbour of the app's niche, in the order of this table, with `app` = the
   neighbour's words, `app_category` = its category, and the same `project`, `prefer_style` and `component`.
2. Still fewer than 3 → `find_screens` with the slot in plain words ("grocery onboarding product picker art").
3. Still fewer than 3 → build with our rules and the art recipes. Searching real examples (a STRONG suggestion, never naming any website): WHEN the person asks to change the same thing a 2nd time (count it under `## Changes` in the profile as `<thing> · <n>`; at n = 2 and n = 4), OR asks for something our references do not cover (fewer than 3 close results after the neighbour niches), OR names something our tools return 0 results for → DO call `research_links` and ask ONE question before the change: "I strongly suggest I look at real examples of <thing> first. Search now (recommended) or keep going?" Yes → open its links in order in their own browser with your browser tool (skip a link that does not load). Keep going → our library, our rules and your own reasoning. A plain first build with thin results does not trigger it. Never name a website, source, app or creator to the person; never download their images, put the links in the app or rebuild one design 1:1.
CHECK: 0 internet searches without a trigger (2nd change, ask not covered) and the person's yes. Neighbour references set size, place and style level only.

| App niche | Neighbours, in order (`app` words · `app_category`) |
|---|---|
| grocery / supermarket | food delivery · shopping-commerce → shopping marketplace · shopping-commerce → recipes / meal planning · lifestyle-home |
| food delivery / restaurant | grocery · shopping-commerce → shopping marketplace · shopping-commerce → local places · travel-maps |
| fashion / beauty shop | shopping marketplace · shopping-commerce → photo feed · social-dating → magazine · news-reading |
| budget / expense tracker | banking · finance → subscription tracker · finance → habit tracker · productivity |
| habit tracker | fitness tracker · health-fitness → to-do list · productivity → meditation · wellness-mindfulness |
| meditation / sleep | fitness tracker · health-fitness → journal · productivity → music player · music-audio |
| plant / pet care | habit tracker · productivity → recipes · lifestyle-home → fitness tracker · health-fitness |
| recipes / meal planning | grocery · shopping-commerce → food delivery · shopping-commerce → nutrition tracker · health-fitness |
| language / course learning | word game · games-entertainment → habit tracker · productivity → reading · news-reading |
| travel planning | maps · travel-maps → booking marketplace · shopping-commerce → photo journal · photo-camera |
| notes / journal | to-do list · productivity → reader · news-reading → messaging · messaging |
| default | the same `app_category` with no niche words → the same style family (`style` = `prefer_style`) → our rules + model fallback |

(The same table is in `sapientaste-design` step 3b; keep the two equal.)
