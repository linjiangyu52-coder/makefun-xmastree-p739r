"""One line spoken by the Christmas tree on Christmas morning.

The brief: at most 200 characters, a tired tree with a specific
grievance and a twist in the last words. Draft one ended on the
footprints; this revision tightens the setup into the tree's own
voice and gives Santa a second, pettier offence to close on.
"""

LINE = (
    "I balanced a crooked star, 214 lights and your cat for three "
    "weeks, and you thanked Santa, who left footprints and ate the cookies."
)


def check(line: str) -> str:
    """Return the line if it fits the brief, else raise."""
    if "\n" in line.strip():
        raise ValueError("the entry must be a single line")
    if len(line) > 200:
        raise ValueError(f"the entry is {len(line)} characters, over the 200 cap")
    if not line.endswith("."):
        raise ValueError("the complaint should land as one finished sentence")
    return line


def main() -> None:
    print(check(LINE))


if __name__ == "__main__":
    main()
