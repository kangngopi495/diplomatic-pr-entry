"""The Most Diplomatic One-Line PR Comment.

Writes one line to /output/entry.txt: the PR comment an agent leaves
on code it wrote itself the day before.
"""

import os

ENTRY = "Yesterday I picked the nested loop because it was readable at 2am; happy to swap it for the map version if you think future-me deserves better."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
