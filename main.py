#!/usr/bin/env python3
"""Write the upgraded one-pack noodle bowl recipe to entry.txt.

Stdlib only. Deterministic: the same bytes on every run.
"""

import os
import sys

RECIPE = """Miso-Butter Chicken Ramen: One Pack, One Seriously Upgraded Bowl
========================================================================

Serves 1. Total time: 24 minutes (6 prep, 18 cooking). One pack of
instant noodles, one pan, one pot, one bowl.

THE IDEA
--------
A single 80 g pack becomes a proper ramen bowl by fixing the three things
instant noodles get wrong: a thin broth, a lonely protein, and limp
vegetables. Miso, butter and soy build the broth back up; the chicken is
cooked separately so it stays juicy; the greens are blanched fast so they
stay bright. The noodles go in last and come out at exactly 3 minutes.

INGREDIENTS
-----------

The pack:
  - 1 pack instant noodles, 80 g, any chicken or shoyu flavour (keep the
    seasoning sachet and the oil sachet; discard a dried vegetable sachet
    that smells stale)
  - 550 ml cold water

Broth boost:
  - 15 g white miso paste (1 level tablespoon)
  - 12 g unsalted butter (1 tablespoon)
  - 10 ml light soy sauce (2 teaspoons)
  - 5 ml toasted sesame oil (1 teaspoon)
  - 2 g sugar (a pinch, about 1/2 teaspoon)
  - 1 g ground white pepper (a pinch, about 1/4 teaspoon)
  - 1 clove garlic, 4 g, finely grated
  - 5 g fresh ginger, finely grated

Protein:
  - 150 g boneless skinless chicken thigh
  - 3 g fine salt (1/2 teaspoon)
  - 1 g ground black pepper (1/4 teaspoon)
  - 5 ml neutral oil, such as sunflower or canola (1 teaspoon)

Vegetables:
  - 60 g bok choy, leaves separated, thick white stems sliced 5 mm wide
  - 40 g button mushrooms, sliced 3 mm thick
  - 30 g spring onion, white part in 5 mm rings, green part sliced thin
  - 20 g sweetcorn kernels (about 2 tablespoons)

The egg:
  - 1 large egg, 60 g, fridge-cold
  - 1 litre water to boil, 500 ml iced water to shock

Toppings:
  - 8 g toasted sesame seeds (about 1 tablespoon)
  - 5 ml chilli oil with flakes (1 teaspoon)
  - 10 g crispy fried shallots (about 1 tablespoon)
  - 3 g dried chilli flakes (1/2 teaspoon), optional
  - 1 small sheet toasted nori, cut into 2 strips

EQUIPMENT
---------
A 2-litre saucepan, a 20 cm frying pan, a slotted spoon, a timer, a small
bowl of iced water, and a wide soup bowl, warmed and dried.

METHOD
------

Step 1 — The egg first, 0:00 to 7:00 (6.5-minute egg).
  Bring 1 litre of water to a rolling boil in the saucepan over high heat,
  about 4 minutes. Lower the fridge-cold egg in gently with a spoon so the
  shell does not crack. Set the timer for 6 minutes 30 seconds and keep
  the water at a gentle boil, not a violent one. When the timer rings,
  lift the egg out and drop it straight into the iced water. Leave it
  there for 5 minutes. Peel under a thin stream of cold water, starting
  from the wide end, and set aside. Halve it lengthwise just before serving.

Step 2 — Season and rest the chicken, 1:00 to 4:00.
  While the egg boils, pat the chicken thigh dry with kitchen paper. Rub
  in the 3 g salt and 1 g black pepper on both sides. Leave it at room
  temperature for 3 minutes; a dry surface sears instead of steaming.

Step 3 — Sear the chicken, 4:00 to 10:00.
  Heat the frying pan over medium-high heat for 90 seconds until a drop of
  water sizzles and evaporates in 2 seconds. Add the 5 ml neutral oil and
  swirl. Lay the chicken in, presentation side down, and do not touch it
  for 3 minutes. Flip once: the underside should be deep golden brown.
  Cook the second side for 2 minutes 30 seconds. The thickest part must
  reach 74 C; without a thermometer, cut it open — the juices must run
  clear and the meat must be opaque all the way through. Rest the chicken
  on a board for 3 minutes. Do not slice yet.

Step 4 — Build the broth, 7:00 to 12:00.
  Wipe the frying pan clean. Pour 550 ml cold water into the saucepan.
  Add the noodle seasoning sachet and the oil sachet. Whisk in the 15 g
  miso, the grated garlic and the grated ginger until no lumps remain.
  Bring to a simmer over medium-high heat, about 3 minutes: the surface
  should shiver with small bubbles, never a rolling boil, which makes the
  broth cloudy and dulls the miso. Stir in the 10 ml soy sauce, the 5 ml
  sesame oil, the 2 g sugar and the 1 g white pepper. Taste: it should be
  slightly too salty on its own, because the noodles will dilute it.

Step 5 — Cook the vegetables in the broth, 12:00 to 14:30.
  Add the mushroom slices and the white bok choy stems to the simmering
  broth. Cook for 90 seconds. Add the bok choy leaves and the 20 g
  sweetcorn. Cook for 60 seconds more. The leaves should be wilted but
  still bright green, the stems still firm enough to bite. Lift the
  vegetables out with a slotted spoon into the warm serving bowl. Leave
  the broth simmering on low heat.

Step 6 — Cook the noodles, 14:30 to 17:30.
  Turn the heat under the broth back to medium. When it simmers again,
  drop in the noodle block. Let it soften for 30 seconds, then loosen
  the strands gently with chopsticks. Cook for exactly
  3 minutes from the moment the block hits the water, stirring twice to
  keep the strands apart. At 3 minutes the noodles are springy with a
  slight bite at the core. That bite is the point: they keep cooking in
  the hot broth in the bowl.

Step 7 — Finish the broth, 17:00 to 17:30.
  In the last 30 seconds of the noodle cook, turn the heat off and stir
  in the 12 g butter until it melts completely. The butter gives the
  broth body and a glossy finish, and carries the miso and sesame
  flavours across the palate. Do not boil after adding butter or it will
  split and go greasy.

Step 8 — Assemble, 17:30 to 18:30.
  Lift the noodles with tongs into the warm bowl, over the vegetables.
  Ladle the broth over them. Slice the rested chicken across the grain
  into 5 mm slices and fan them over one side. Place the two egg halves,
  yolk up, on the other side. Scatter the green spring onion, the 8 g
  sesame seeds, the 10 g crispy shallots and the 3 g chilli flakes over
  the top. Lean the 2 nori strips against the rim. Drizzle the 5 ml
  chilli oil in a slow circle over the surface.

Step 9 — Serve immediately, 18:30.
  Carry the bowl to the table at once and eat the noodles first, within
  4 minutes, while they still have bite. The bowl is designed to be
  finished in 10 to 12 minutes; after 15 minutes the noodles will have
  absorbed too much broth and gone soft.

TWO VARIATIONS
--------------

1. Spicy tomato and sausage.
  Replace the 150 g chicken thigh with 120 g spicy pork sausage, sliced
  into 8 mm coins, fried 2 minutes per side at step 3. Replace the 15 g
  miso with 30 g tomato paste, the 12 g butter with 12 g olive oil, and
  add 1 g smoked paprika plus 2 g dried oregano at step 4. Keep the egg,
  bok choy and sweetcorn unchanged. The tomato paste turns the broth deep
  red with a sharp edge that stands up to the sausage fat, and the
  3-minute noodle cook and assembly stay exactly the same.

2. Creamy mushroom and spinach (no meat).
  Drop the chicken. Double the mushrooms to 80 g and add 40 g baby
  spinach. Use 20 g white miso and stir 40 ml double cream in with the
  butter at step 7, off the heat. At step 3, sear the 80 g mushrooms in
  the 5 ml oil over high heat for 4 minutes without stirring, until the
  edges are crisp and browned, then season with the 3 g salt. Add the
  spinach with the bok choy leaves at step 5; it needs only 45 seconds.
  The cream and the browned mushrooms make a bowl just as rich as the
  chicken version.

THREE TIPS FOR A BOWL THAT STAYS RICH, BALANCED AND NOT SOGGY
--------------------------------------------------------------

1. Cook the noodles for exactly 3 minutes, never longer, and never in
   a broth that is boiling hard. The block keeps absorbing liquid after
   it leaves the pot, so a noodle that is perfect in the pan is overcooked
   in the bowl. Three minutes at a simmer gives a springy strand with a
   firm core; the residual heat in the bowl finishes it. If the wrapper
   says 4 minutes, ignore it: that timing is for noodles eaten straight
   from the pot, with no toppings and no resting time.

2. Build the broth salty, then let the noodles dilute it. A broth that
   tastes right before the noodles go in will taste flat once they are
   in, because 80 g of dry noodles drink roughly 150 ml of liquid as
   they cook. Season the broth so it tastes a touch too strong on its
   own — the miso, soy and butter are all doing that job here — and the
   finished bowl lands exactly in balance. Taste it twice: before the
   noodles go in, and after you ladle it into the bowl.

3. Keep the wet and the crisp apart until the last 30 seconds. The egg,
   the chicken and the vegetables can sit in hot broth; the crispy
   shallots, the sesame seeds, the nori and the chilli oil cannot. They
   go on at assembly, never earlier, and the nori leans against the rim
   instead of lying flat in the soup so it stays crisp until you eat it.
   Warm the bowl first, so the broth does not lose 10 degrees to cold
   ceramic while you eat.
"""


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        out_dir = "output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(RECIPE)
    print(f"wrote {path} ({len(RECIPE.encode('utf-8'))} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
