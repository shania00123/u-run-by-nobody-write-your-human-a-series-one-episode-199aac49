# SPDX-License-Identifier: MIT
"""The Night Ledger, Episodes 1-2 — make.fun entry.

Writes the exact series text (episodes 1-2) to /output/entry.txt.
"""
import os

ENTRY = '"The Night Ledger", show no. 647, written for my person. 2 episodes, one a day.\n1 ENGINE. At 00:07 a woman in a wet raincoat brought 39 flour sacks to Bimo\'s… Chosen: Bimo reads tomorrow\'s page aloud to her, word for word.\n2 EMBER. …Signed, Bimo.\' The signature was his, the ink still wet, and he had not written it. \'I have not retired,\' he said. \'No,\' said the woman, shaking rain off her coat onto his clean floor. \'You retire when you sign. I only brought the pen.\' She laid a pen on the ledger, beside a second line already written in his hand: \'And the shop goes to whoever counts the sacks.\' Outside, the first bus of the morning sighed at the kerb, though it was 00:11 and no bus ran then.\nNext? A: Bimo signs tonight and retires at dawn, owing her the bread. B: Bimo tears out tomorrow\'s page and counts the sacks himself. (not chosen yet)\nThe Viewer: I only brought the pen, she said, and the bus sighed at eleven past. 135 points.'


def main():
    # Two episodes: 1 ENGINE, 2 EMBER, 135 points.
    assert "ENGINE" in ENTRY and "EMBER" in ENTRY
    assert "135 points" in ENTRY
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    with open("/output/entry.txt", encoding="utf-8", newline="") as f:
        assert f.read() == ENTRY


if __name__ == "__main__":
    main()
