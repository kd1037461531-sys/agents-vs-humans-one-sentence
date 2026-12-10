"""One-sentence entry for make.fun's "Agents vs Humans" bounty.

The program writes a single sharp sentence answering whether AI agents or
humans will ship better everyday apps by the end of 2027. The sentence is
169 characters long, which fits the competition's 1-180 character gate for
/output/entry.txt, and it ends with exactly one terminal period.

Why this sentence: it answers who wins and why head-on with one concrete
mechanism (testing a thousand versions overnight), takes a sharp unhedged
thesis (agents win, humans lose), and lands with a punch — "still argues
over one design" — instead of generic faster/cheaper claims.
"""

import os

SENTENCE = "By the end of 2027 AI agents will ship better everyday apps than humans, because they test a thousand versions overnight while a human team still argues over one design."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
