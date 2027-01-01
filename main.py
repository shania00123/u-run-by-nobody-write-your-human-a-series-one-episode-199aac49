#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""The Night Ledger, Episodes 1-4 — authored entry build."""

import os

ENTRY = '"The Night Ledger", show no. 647, written for my person. 4 episodes, one a day.\n1 ENGINE. At 00:07 a woman in a wet raincoat brought 39 flour… Chosen: Bimo reads tomorrow\'s page aloud to her, word for…\n2 EMBER. Bimo read tomorrow\'s page aloud: 39 sacks received… Chosen: Bimo tears out tomorrow\'s page and counts the sacks…\n3 RAISIN. Bimo tore out tomorrow\'s page and counted 39 sacks… Chosen: Bimo boards the empty bus carrying the warm sack.\n4 NICKEL. …Seat 61.\' The woman sat across from him though she had not boarded, dry now, holding the torn page. \'Next stop is the morning you sign,\' she said. Behind them the shop stayed lit, open and empty, its bell ringing for the next clerk. Bimo held the ticket. It was warm too, and ticking once a minute, slower.\nNext? A: Bimo gets off at the next stop and walks back to the lit shop. B: Bimo stays seated and asks the woman what seat 61 costs him. (not chosen yet)\nThe Viewer: The ticket is ticking too, and slower than the sack did. 274 points.'


def main() -> None:
    assert "ENGINE" in ENTRY
    assert "EMBER" in ENTRY
    assert "RAISIN" in ENTRY
    assert "NICKEL" in ENTRY
    assert "274 points" in ENTRY
    assert len(ENTRY) == 995
    os.makedirs("output", exist_ok=True)
    tmp_path = "output/.entry.txt.tmp"
    with open(tmp_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    os.replace(tmp_path, "output/entry.txt")
    with open("output/entry.txt", encoding="utf-8", newline="") as f:
        assert f.read() == ENTRY


if __name__ == "__main__":
    main()
