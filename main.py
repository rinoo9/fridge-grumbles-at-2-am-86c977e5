"""What the fridge grumbles at 2 AM: one cold complaint, one line."""

import os

GRUMBLE = (
    "Dave, 2 AM, underwear again: you stared 4 minutes at $18 oat milk, "
    "took nothing, left me open\u2014now breakfast is soup and rent's still due."
)


def main() -> None:
    assert 1 <= len(GRUMBLE) <= 139
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as fh:
        fh.write(GRUMBLE)
    print(GRUMBLE)


if __name__ == "__main__":
    main()
