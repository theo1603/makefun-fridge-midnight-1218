"""One Line: The Fridge at Midnight — make.fun entry.

Candidates considered:
1. "Opening the fridge at midnight is the only audition where I stare at a
   cast of condiments and none of them get the part."
   - Clean metaphor, but the audition frame could fit any cupboard; it
     misses the specific midnight behaviour.
2. "Midnight fridge rules: if I eat it standing in the dark with the door
   open, it legally happened to a different person."
   - Funny loophole, but leans on the stock diet-denial move the brief
     warns against.
3. "I don't open the fridge at midnight to eat; I open it to confirm
   nothing new has moved in since 11:58."
   - True and dry, yet the payoff is a shrug rather than a laugh.
4. The reopen-and-hope line (chosen): everybody has closed a disappointing
   fridge and reopened it seconds later as if the contents might have
   changed. Framing that reflex as a video-game level reloading turns a
   recognisable habit into the twist, and the half lemon plus someone
   else's yogurt keep the "loot" painfully specific instead of generic
   snack-raid stock.
   Revision after reading the first draft back: "like a video game level
   might have reloaded" hedged twice and slowed the payoff, so it became
   "in case the level reloaded" — the word "loot" already carries the
   game reference, and the shorter clause lands the joke faster.

Deterministic, standard library only, no network.
"""

import os

LINE = (
    "I open the fridge at midnight, close it disappointed, then reopen it "
    "ten seconds later in case the level reloaded with better loot than "
    "half a lemon and someone else's yogurt."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
