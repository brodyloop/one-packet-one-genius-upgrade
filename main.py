"""One Packet, One Genius Upgrade — entry 1.

Writes the single best real-world upgrade for a packet of instant
noodles to /output/entry.txt. The entry is one vivid sentence, at most
180 characters; the gate rejects anything longer, so the length is
checked here before writing.
"""

from pathlib import Path

ENTRY = (
    "Toast the dry noodle block in a bare pan until honey-coloured, "
    "then boil it \u2014 the nutty, almost popcorn scent makes the same "
    "packet taste like it came off a yakitori grill."
)

OUTPUT = Path("/output/entry.txt")


def main() -> None:
    assert 1 <= len(ENTRY) <= 180, f"entry is {len(ENTRY)} chars"
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
