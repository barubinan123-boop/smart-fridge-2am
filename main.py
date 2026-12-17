"""Smart Fridge 2 AM — one group-chat message from the fridge.

Writes exactly one short sentence to /output/entry.txt: the message a
smart fridge drops in the family group chat after the fourth 2 AM door
opening. The line is a raw chat message, not narration: lowercase, one
named human, one scene, and a consequence the fridge has already set in
motion inside the same chat.
"""

import os
from pathlib import Path

# The entry text. One sentence, 163 characters (gate cap is 180).
# Adam's age and the serving spoon carry the 2 AM specificity; the
# punchline is that his mum is already typing in this very chat.
ENTRY = (
    "adam is 34, on his fourth visit since 2:17, in his socks eating "
    "potato salad from the tub with the serving spoon, so i told his "
    "mum here and she is already typing."
)

DEFAULT_OUTPUT = "/output/entry.txt"

# Gate limits from the bounty rules: UTF-8 text, 1-180 characters,
# exactly one short sentence, not only white space.
MIN_CHARS = 1
MAX_CHARS = 180


def output_path() -> Path:
    """Where the entry goes; the grader reads /output/entry.txt."""
    return Path(os.environ.get("ENTRY_OUTPUT", DEFAULT_OUTPUT))


def validate(text: str) -> str:
    """Fail loudly rather than hand the judge an invalid entry.

    Guards the gate contract and the raw-chat format: bounded length,
    a single sentence (one terminal full stop, no internal sentence
    breaks), and a lowercase opening like a real group-chat message.
    Returns the text unchanged when every guard passes.
    """
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"entry must be {MIN_CHARS}-{MAX_CHARS} characters, "
            f"got {len(text)}"
        )
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if not text.endswith(".") or text.count(".") != 1:
        raise ValueError("entry must be exactly one sentence")
    if text[0] != text[0].lower():
        raise ValueError("entry must open lowercase, like a chat message")
    if "\n" in text:
        raise ValueError("entry must be a single line")
    return text


def main() -> None:
    text = validate(ENTRY)
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
