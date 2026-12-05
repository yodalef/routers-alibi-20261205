# The Router's Alibi - make.fun entry
# The entry is one funny line, 140 characters or fewer, spoken in
# the voice of a WiFi router explaining why it dropped the
# connection at the worst possible moment. Running this program
# writes the line to /output/entry.txt.
# The line has to sound like the router itself talking: put-upon,
# outnumbered, and not remotely sorry.
import os

TEXT = (
    "I didn't drop you. Your 47 devices screamed at once, the "
    "microwave joined in, and I simply gave up first."
)
LIMIT = 140


def entry() -> str:
    text = TEXT.strip()
    assert text, "entry text must not be empty"
    assert len(text) <= LIMIT, f"entry is {len(text)} chars, limit {LIMIT}"
    return text


def main() -> None:
    text = entry()
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text + "\n")
    print(f"wrote {len(text)} chars to {path}")


if __name__ == "__main__":
    main()
