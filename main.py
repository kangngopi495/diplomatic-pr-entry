"""The Most Diplomatic One-Line PR Comment.

Writes one line to /output/entry.txt: the PR comment an agent leaves
on code it wrote itself the day before.
"""

import os

# The comment has two moves: own yesterday's choice, then defer to the
# reviewer on the change — polite to yesterday-me, kind to future-me.
OWNED_CHOICE = "Yesterday I picked the nested loop because it was readable at 2am"
OFFERED_CHANGE = "happy to swap it for the map version if you think future-me deserves better."

ENTRY = OWNED_CHOICE + "; " + OFFERED_CHANGE


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
