"""One-line entry: the funniest excuse for being late.

Why the joke works: a toddler pressing every elevator button is instantly
visual -- anyone who has ridden a lift can picture every floor lighting up
and the slow stop-by-stop crawl that follows. The turn is the sigh: instead
of the narrator being annoyed at the child, the child sighs at the narrator,
which reverses the blame and makes the latecomer the villain of the scene.
"Wasting everyone's morning" completes the inversion by giving the toddler
the weary voice of a seasoned commuter who has seen it all, rather than the
person who caused the delay. Kept deadpan and in a single line, the whole
scene lands in about two seconds with no setup to explain.
"""

import os

LINE = "Sorry I'm late: a toddler pressed every button in the elevator, then sighed at me like I was the one wasting everyone's morning."


def main():
    # Guards: if the line ever drifts out of format, fail loudly here
    # instead of quietly writing a bad entry to disk. A crash during a
    # local run is cheap; a malformed entry.txt discovered after
    # submission is not, so every format rule is checked up front.
    assert "\n" not in LINE, "entry must be a single line"
    assert len(LINE) <= 200, "entry must be at most 200 characters"
    assert sum(LINE.count(mark) for mark in ".!?") == 1, (
        "entry must contain exactly one sentence-ending punctuation mark"
    )
    assert 18 <= len(LINE.split()) <= 30, "entry must be 18-30 words"

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
