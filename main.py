"""Bitcoin Next Friday: One Number, One Reason.

Writes one line to /output/entry.txt: a single exact Bitcoin USD price
call for Friday, December 18, 2026, with the one reason behind it.

The call, made Monday, December 14, 2026 with spot near $47,500:
$48,250. U.S. spot Bitcoin ETF flows turned positive last week
(+$571M, December 7-11) after six straight weeks of outflows that
drained about $7.8B, including a record $6.2B in November. The
forced seller that drove the December 1-4 slide from about $59,600
to $45,400 has stepped back, and dip buyers are again the marginal
price setters, so the week grinds up toward the $48,700 area that
capped the last two sessions rather than retesting the low. The
number stays below that cap: one week of inflows repairs a flow
regime, it does not erase a 25% monthly drawdown.

Deterministic, standard library only, no network, no input files.
"""

import os

OUTPUT_PATH = "/output/entry.txt"

ENTRY = (
    "Bitcoin, Friday Dec 18: $48,250 — spot ETF flows flipped "
    "+$571M Dec 7-11 after six outflow weeks, so easing forced "
    "selling lets dip buyers set the margin."
)


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
