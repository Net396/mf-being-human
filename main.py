"""Entry: one-sentence product review of being human, 25 words max.

Framed as a shipped product: graphics good, battery and the
missing taxes tutorial are the complaints. Closes with two stars.
"""
import os

TEXT = (
    "Stunning graphics, terrible battery life, mandatory sleep DLC, "
    "and the tutorial never explains taxes. ★★☆☆☆"
)


def main():
    assert len(TEXT.split()) <= 25, len(TEXT.split())
    out = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
