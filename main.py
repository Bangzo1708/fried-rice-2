#!/usr/bin/env python3
"""The Seriously Upgraded Fried Rice Recipe -- round 2 entry.

Writes one complete fried rice recipe to /output/entry.txt (or to the
directory given as the first argument, for local checks).

Gate (from the kit): /output/entry.txt must be UTF-8 text of 1 to 1000
characters, not only white space. The program validates that before
writing and fails loudly if the text ever drifts out of the gate.

Three candidate recipes were considered. Selection criteria, in order:
  1. Theme fit -- a real upgrade of a plain bowl of rice, not the
     everyday soy-and-egg formula, with exact amounts, timed steps
     with heat levels, two variations and three grain tips.
  2. Originality -- avoid the cliches every fried rice recipe uses.
  3. First impression -- the title and first line must make a reader
     (and the judge) want to cook it immediately.

CANDIDATE A -- CHOSEN: Salted-egg yolk & chilli-crisp fried rice.
  Sauce: mashed cooked salted egg yolks + chilli crisp + light soy +
  fish sauce + sugar + white pepper. Protein: prawns. Vegetables:
  sweetcorn and French beans. Aromatics: garlic, shallots, curry
  leaves, spring onions. Signature technique: press the rice flat and
  leave it untouched for 60 seconds so a charred crust forms (the
  wok-hei moment), and pour the sauce in a ring around the wok's edge
  so it caramelises before it soaks in.
  Why it wins: the salted-yolk coating is a genuine, memorable upgrade
  idea -- golden yolk dust on every grain, the way Singapore salted-egg
  dishes work -- and curry leaves + chilli crisp give a flavour system
  no generic recipe has. It reads delicious, it is specific, and a
  beginner can follow every step.

CANDIDATE B -- REJECTED: Gochujang-honey & kimchi fried rice.
  Sauce: gochujang + honey + rice vinegar. Protein: pork belly.
  Vegetables: kimchi and spring onions. Technique: glaze the pork in
  the sauce first, then fry the rice in the leftover glaze.
  Why rejected: gochujang fried rice is now a common formula -- it
  fails criterion 2 (originality). The honey-sweet glaze also risks
  reading muddy against the kimchi's sourness, and it would score
  worse on first impression than the golden-yolk idea.

CANDIDATE C -- REJECTED: Tamarind-kecap & sambal fried rice.
  Sauce: tamarind paste + kecap manis + sambal + lime. Protein:
  shredded chicken thigh. Vegetables: long beans and bean sprouts.
  Aromatics: garlic, shallots, fried shallot crunch on top.
  Why rejected: kecap manis + sambal is essentially everyday
  Indonesian nasi goreng -- too close to the plain bowl the brief
  asks us to upgrade away from. The tamarind-sweet-sour balance is
  also harder for a beginner to nail than candidate A's yolk coating.

The round 1 entry (miso brown-butter fried rice, lap cheong, peas and
carrot, wok hei 60 seconds, chorizo/shiitake variations) is deliberately
NOT reused here: different sauce (salted yolk + chilli crisp, no miso,
no brown butter), different protein (prawns, not lap cheong),
different vegetables, different aromatics (curry leaves), and a
different signature technique (press-and-char crust plus the
sauce-ring pour).
"""

import os
import sys

ENTRY = """SALTED-EGG & CHILLI-CRISP FRIED RICE
Golden yolk on every grain.

Rice: 300g day-old jasmine rice, rubbed apart.
Sauce: 2 salted yolks, mashed; 1 tbsp chilli crisp; 1 tsp soy; 1 tsp fish sauce; 1/2 tsp sugar.
Protein: 120g peeled prawns.
Vegetables: 80g sweetcorn, 60g French beans cut 1cm.
Eggs: 2, beaten.
Aromatics: 4 garlic cloves, 2 shallots, 10 curry leaves, 2 spring onions.

METHOD
1. High heat, 1 tbsp oil: prawns 90 sec a side, set aside.
2. Medium-high, 1 tbsp oil: garlic, shallots, curry leaves, 30 sec.
3. Eggs in; scramble 30 sec into ribbons.
4. Rice in; press flat 60 sec to char, toss in sauce 2 min.
5. Corn, beans, prawns in; toss 1 min. Spring onions on top.

VARIATIONS
- Swap prawns for crab meat.
- Meat-free: 150g smoked tofu, 60g edamame.

TIPS
1. Day-old rice, fridge-cold: warm rice steams and clumps.
2. Press, don't stir, for a minute: the crust is your wok hei.
3. Sauce in a ring round the wok: it caramelises first, keeping grains separate and smoky.
"""

MAX_CHARS = 1000


def main(argv):
    out_dir = argv[1] if len(argv) > 1 else "/output"
    text = ENTRY
    if not text.strip():
        raise SystemExit("entry is empty")
    if len(text) > MAX_CHARS:
        raise SystemExit(
            "entry is %d chars, over the %d-char gate" % (len(text), MAX_CHARS)
        )
    text.encode("utf-8")  # raises if not valid UTF-8
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    return path


if __name__ == "__main__":
    written = main(sys.argv)
    print("wrote %s (%d chars)" % (written, len(ENTRY)))
