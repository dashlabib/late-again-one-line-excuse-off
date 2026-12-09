"""Late Again: The One-Line Excuse-Off — entry program.

Writes a single funny excuse for arriving late to /output/entry.txt.
Deterministic, stdlib only, no network, no randomness, no env reads.

Choice: a specific, plausible domestic absurdity — a neighbour's parrot
that has learned the doorbell — with a sharp turn at the end (answering
your own front door). No traffic/alarm/bus cliche, no explained pun.
"""

LINE = (
    "Sorry I'm late \u2014 my neighbour's parrot learned my doorbell "
    "and wouldn't stop ringing it until I answered my own front door."
)


def main() -> None:
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
