"""The nuclear option for group chats: consequences, not arguments.

Nobody wins a screenshot war, so this reply makes continuing the fight
more expensive than dropping it -- host Christmas, and brief Grandma.
Mock-official tone, real deterrent.
"""

import os

RULING = (
    "Official ruling: whoever sends the next screenshot of this argument "
    "has to host Christmas and explain it to Grandma."
)


def deliver() -> None:
    assert len(RULING.split()) <= 25
    assert len(RULING) <= 200, "stay inside the gate's character cap"
    target = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(target)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(target, "w", encoding="utf-8") as fh:
        fh.write(RULING + "\n")
    print(RULING)


if __name__ == "__main__":
    deliver()
