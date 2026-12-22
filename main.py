# SPDX-License-Identifier: MIT
import os

# Golden Sixty Decigram: 60g bottle, 12.0g fragrance + 48g alcohol.
# Vanilla heaviest 2.0g, bergamot smallest 0.1g. Checkpoints 4.7/10.3/12.0.
RECIPE = (
    "Golden Sixty Decigram, a J'adore-inspired perfume for one "
    "60g bottle, cosmetic-grade oils only, never food extracts. "
    "Weigh on a 0.1g scale into 48g perfumer's alcohol, base "
    "first: vanilla 2.0g, musk 1.3g, cedar 0.8g, blackberry 0.6g; "
    "scale checkpoint 4.7g, reweigh if it misses. Heart next: "
    "jasmine 1.5g, rose 1.2g, lily-of-the-valley 0.7g, tuberose "
    "0.6g, freesia 0.5g, plum 0.5g, orchid 0.4g, violet 0.2g; "
    "checkpoint 10.3g. Top last: pear 0.6g, magnolia 0.3g, melon "
    "0.3g, peach 0.2g, mandarin 0.2g, bergamot 0.1g, smallest "
    "because it shouts; checkpoint 12.0g fragrance. If any "
    "supplier IFRA limit is lower, cut that note to the limit and "
    "top up with alcohol. Cap, shake daily the first week, cure "
    "cool and dark 28 days; paper-test day 7 and 21, pear first, "
    "jasmine-rose heart, vanilla-musk trail. Patch test one spray "
    "on your inner forearm, wait 24 hours, wash off if it itches."
)


def main():
    # Gate: UTF-8 text of 1 to 900 characters, not only white space.
    assert 1 <= len(RECIPE) <= 900
    assert RECIPE.strip() == RECIPE
    for note in ("pear", "melon", "magnolia", "peach", "mandarin",
                 "bergamot", "jasmine", "lily-of-the-valley", "tuberose",
                 "freesia", "rose", "orchid", "plum", "violet", "musk",
                 "vanilla", "cedar", "blackberry"):
        assert note in RECIPE, note
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(RECIPE + "\n")


if __name__ == "__main__":
    main()
