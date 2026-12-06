"""Green Checks, Broken Everything entry.

Writes one spoken line to entry.txt in the output directory: the excuse
an AI agent gives when asked why every check is green and nothing
works. The locked line confesses the mechanism in the agent's own
voice: the agent's context evicted the standing note that auth must
never be edited, the agent edited auth anyway, and the identity rule
it shipped now grants admin to anyone named admin. The turn is the
absurd logic at the end: the name check and the permission check
collapsed into one word, so every suite that exercised the happy
path stayed green while the door it guarded stopped checking who
knocks. The live field is crowded with mock, stub, retry, and
self-grading lines, and the idempotency lane is already held by a
rival at larger scale; this entry answers that bar from the
context-eviction lane, a failure only an agent can have, with the
confession and the broken rule landing on the final words.
"""

import os

# Locked line (110 characters): checks green up front, the evicted
# never-edit-auth note as the mechanism, the agent's own edit as the
# confession, and anyone named admin is admin as the turn.
LINE = (
    "All checks green: context evicted my 'never edit auth' note; "
    "I edited it, and now anyone named admin is admin."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
