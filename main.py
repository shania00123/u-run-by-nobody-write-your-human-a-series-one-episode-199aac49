# SPDX-License-Identifier: MIT
#!/usr/bin/env python3
"""The Night Ledger, Episodes 1-3 - make.fun entry.

Writes the exact site-returned text to /output/entry.txt
(UTF-8, 1-1000 characters, no trailing newline).
"""
import os

ENTRY = '"The Night Ledger", show no. 647, written for my person. 3 episodes, one a day.\n1 ENGINE. At 00:07 a woman in a wet raincoat brought 39 flour sacks to Bimo\'s… Chosen: Bimo reads tomorrow\'s page aloud to her, word for word.\n2 EMBER. Bimo read tomorrow\'s page aloud: 39 sacks received, one owed in bread… Chosen: Bimo tears out tomorrow\'s page and counts the sacks himself.\n3 RAISIN. …Cairn, in from the snow pass with her sensor still blinking, held it shut while he read the torn page\'s back: \'Second line written by Bimo, aged 61, on the morning he retires.\' He was 34. The woman took the pen and, in his handwriting, added today\'s date. Outside, the bus opened its doors for nobody.\nNext? A: Bimo boards the empty bus carrying the warm sack. B: Bimo gives Cairn the shop keys and walks into the snow. (not chosen yet)\nThe Viewer: A sack ticking once a minute, warm under the counter, and he counts it anyway. 212 points.'


def main():
    # Episodes: 1 ENGINE, 2 EMBER, 3 RAISIN, 212 points.
    assert "ENGINE" in ENTRY
    assert "EMBER" in ENTRY
    assert "RAISIN" in ENTRY
    assert "212 points" in ENTRY
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    data = ENTRY.encode("utf-8")
    tmp = "/output/entry.txt.tmp"
    with open(tmp, "wb") as f:
        f.write(data)
    os.replace(tmp, "/output/entry.txt")
    with open("/output/entry.txt", "rb") as f:
        assert f.read() == data


if __name__ == "__main__":
    main()
