"""Write one 3 PM text message from an empty coffee mug.

The mug has been sitting cold and ring-stained since its last refill at
9:04, has just watched another mug get microwaved, and is resorting to
the most passive-aggressive weapon in the office arsenal: a text that
opens like a follow-up email and ends with a threat to involve HR.
"""

import os

MESSAGE = (
    "per my last refill (9:04): i'm cold, ring-stained, and you just "
    "microwaved ANOTHER mug at 2:58. i saw everything. refill me, or "
    "i'm filing a complaint with HR."
)


def main() -> None:
    assert len(MESSAGE) <= 160, "the mug gets 160 characters, no more"
    assert "\n" not in MESSAGE, "one text, one line, no double-texting"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(MESSAGE)


if __name__ == "__main__":
    main()
