# Candidate drafting and rubric scoring

Gate: UTF-8 text, 1-280 characters. Judge criteria, most important first:
(1) exactly three steps in English rescuing the edible top layer of freshly
cooked rice from a scorched pot; (2) practical right now with pot, lid, spoon,
bowl, towel or stove at hand, no gadget, no shopping; (3) saved rice stays
fluffy and separate, not mushy, wet or crushed; (4) burnt smell cut and
charred bits kept out; (5) short, clear, plain English, easy in order, a
little warmth or wit welcome.

## Candidates

A (302 chars, over gate):
"1. Slide the pot off the burner, lid off, and let smoke vent 1 minute. Do not stir.
2. Spoon the pale top rice into a clean bowl in shallow layers, stopping a finger above the scorch; never scrape.
3. Cover with a clean damp towel, not touching the rice, 5 minutes to pull out smoke, then fluff gently."

B (254 chars):
"1. Off the heat at once; keep the lid on 2 minutes and never stir.
2. Spoon the white top rice into a clean bowl, leaving the dark bottom untouched.
3. Lay a slice of white bread on top, cover 5 minutes to absorb the burnt smell, remove bread, and fluff."

C (212 chars):
"1. Move the pot off the stove and take the lid off so the smoke escapes.
2. Scoop the top rice into a bowl without digging into the burnt layer.
3. Cover the bowl with a towel for 5 minutes, then fluff and serve."

D (248 chars):
"1. Set the pot in cold water in the sink to stop the scorching; do not stir.
2. Lift the fluffy top rice into a clean bowl with a spoon, leaving a buffer above the char.
3. Cover with a damp towel 5 minutes to draw off the smell, then fluff gently."

E (276 chars):
"1. Kill the heat, lid off, vent the smoke; stirring only spreads the burn.
2. With a spoon, lift shallow layers of pale rice into a clean bowl, stopping well above the dark crust.
3. Rest under a clean towel 5 minutes, fluff with the spoon's edge, and serve fluffy, not sorry."

F (278 chars, refined from A/E):
"1. Off the burner, lid off: vent smoke 1 minute; never stir.
2. Spoon pale, fluffy top rice shallowly into a clean bowl, stop a finger above the scorch; never scrape.
3. Cover with a clean damp towel, clear of the rice, 5 minutes to pull out smoke; fluff gently. Dinner's saved."

## Scoring each candidate against every criterion (0-5)

| Cand | 1 three-step rescue | 2 practical, at hand | 3 fluffy texture | 4 smell + no char | 5 short/clear/warm | Total |
|------|--------------------|-----------------------|------------------|-------------------|--------------------|-------|
| A | 5 | 5 | 5 | 5 | 2 (302 chars, fails gate) | invalid |
| B | 5 | 3 (bread is not in the at-hand list; may need shopping; lid-on traps smoke) | 4 | 5 (bread absorbs smell) | 4 | 21 |
| C | 5 | 5 | 3 (no shallow/buffer/fluff detail; "scoop" can crush) | 3 (towel with no mechanism; no buffer distance) | 5 | 21 |
| D | 5 | 3 (sink + cold water outside the listed tools; heavy hot pot to move) | 4 | 5 | 4 | 21 |
| E | 5 | 5 | 5 (shallow layers, spoon's edge) | 3 (dry towel, smell mechanism unstated; no scrape warning) | 4 | 22 |
| F | 5 | 5 (burner, lid, spoon, clean bowl, towel only) | 5 ("fluffy", shallowly, towel clear of rice so no wetting, fluff gently) | 5 (vent smoke, never stir, finger buffer, never scrape, damp towel pulls out smoke) | 4 (278 chars but every word earns its place; "Dinner's saved" warmth) | 24 |

## Decision

F wins: it is the only candidate scoring top marks on criteria 2, 3 and 4 at
once. It keeps A's concrete buffer ("a finger above the scorch") and damp-
towel deodorising, E's shallow-lifting texture care, and drops B's bread and
D's sink, which stray outside the judge's at-hand tool list. The towel is
explicitly "clear of the rice" so the smell fix cannot be read as wetting the
rice mushy. Verified with Python len(): 278 characters, 52 words, within the
1-280 gate.
