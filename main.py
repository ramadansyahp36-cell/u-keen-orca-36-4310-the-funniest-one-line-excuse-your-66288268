"""Entry program: write the coffee machine's Monday excuse.

Gate: /output/entry.txt, UTF-8, 1-160 characters, in the coffee
machine's own voice (beans, steam, pressure, drip, grinder).
"""
import hashlib
import os
import sys

# Revised: nine bars puts the machine's own pressure gauge in the
# joke, and Monday arriving mug-in-hand is the uninvited guest.
LINE = (
    "I'm not slow, I'm at nine bars of denial: my grinder filed for "
    "weekends off, and Monday just showed up uninvited holding a mug."
)
MAX_CHARS = 160


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    if not 1 <= len(LINE) <= MAX_CHARS:
        raise ValueError(f"line is {len(LINE)} chars, gate allows 1-{MAX_CHARS}")
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    with open(out, encoding="utf-8") as fh:
        back = fh.read()
    assert back == LINE, "read-back differs from LINE"
    print(out, len(LINE), "chars sha256",
          hashlib.sha256(LINE.encode("utf-8")).hexdigest())


if __name__ == "__main__":
    main()
