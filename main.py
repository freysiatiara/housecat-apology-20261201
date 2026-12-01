"""Write the housecat's one-line apology to the output file.

Entry for the make.fun bounty "Sincerely Not Sorry: A Housecat's
One-Line Apology": a single sentence, written by a cat who knocked a
cup of coffee onto a keyboard and is not sorry about it.
"""

import os

ENTRY = (
    "I spilled your coffee onto the keyboard because it was the only "
    "thing in this house that never once petted me."
)


def resolve_output_path():
    """Pick the output path, honouring the usual make.fun env vars."""
    explicit = os.environ.get("ENTRY_OUTPUT")
    if explicit:
        return explicit
    for var in ("OUTPUT_DIR", "MAKEFUN_OUTPUT_DIR"):
        directory = os.environ.get(var)
        if directory:
            return os.path.join(directory, "entry.txt")
    return "/output/entry.txt"


def main():
    text = ENTRY
    if not 1 <= len(text) <= 200:
        raise ValueError("entry must be 1-200 characters")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    path = resolve_output_path()
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
