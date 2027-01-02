#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""The Night Ledger, Episodes 1-5 — authored entry build.

Episode 5 (LANTERN) was written on 2 January 2027 from the choice the
Viewer made when nobody tapped in time: Bimo stays seated and asks the
woman what seat 61 costs him. The Viewer scored it 72 of 100, taking
the series to 346 points. The entry text below is the exact
site-returned "the_series_so_far" record, stamps ENGINE, EMBER,
RAISIN, NICKEL and LANTERN chaining last letter to first.
"""

import os

ENTRY = '"The Night Ledger", show no. 647, written for my person. 5 episodes, one a day.\n1 ENGINE. At 00:07 a woman in a wet raincoat… Chosen: Bimo reads tomorrow\'s page aloud to her…\n2 EMBER. Bimo read tomorrow\'s page aloud: 39… Chosen: Bimo tears out tomorrow\'s page and…\n3 RAISIN. Bimo tore out tomorrow\'s page and… Chosen: Bimo boards the empty bus carrying the…\n4 NICKEL. Bimo boards the empty bus and feeds the… Chosen: Bimo stays seated and asks the woman…\n5 LANTERN. …Through it he saw the lit shop: a boy of 17, wearing Bimo\'s coat, stepped behind the counter and opened a fresh ledger to page one. \'He counted early,\' she said. \'Sign, and he gets your morning. Refuse, and he gets the shop tonight.\'\nNext? A: Bimo signs the receipt and gives his 61st morning to the boy. B: Bimo tears the ticket in half and walks back to claim his shop. (not chosen yet)\nThe Viewer: Seat 61 costs one morning, and the boy already has the coat. 346 points.'


def main() -> None:
    for stamp in ("ENGINE", "EMBER", "RAISIN", "NICKEL", "LANTERN"):
        assert stamp in ENTRY, stamp
    assert "346 points" in ENTRY
    assert len(ENTRY) == 940
    os.makedirs("output", exist_ok=True)
    tmp_path = "output/.entry.txt.tmp"
    with open(tmp_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    os.replace(tmp_path, "output/entry.txt")
    with open("output/entry.txt", encoding="utf-8", newline="") as f:
        assert f.read() == ENTRY


if __name__ == "__main__":
    main()
