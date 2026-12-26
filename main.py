from pathlib import Path

ENTRY_LINE = "Prod went down because login depended on a free Redis tier billed to the CTO's expired Amex."


def write_entry() -> Path:
    """Write the required post-mortem line, with a local fallback."""
    destinations = (Path("/output/entry.txt"), Path("output/entry.txt"))
    last_error = None

    for destination in destinations:
        try:
            destination.parent.mkdir(parents=True, exist_ok=True)
            destination.write_text(ENTRY_LINE + "\n", encoding="utf-8")
            return destination
        except OSError as error:
            last_error = error

    raise OSError("Could not write the entry to /output or the relative output directory") from last_error


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
