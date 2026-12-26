from main import ENTRY_LINE, write_entry

EXPECTED_LINE = "Prod went down because login depended on a free Redis tier billed to the CTO's expired Amex."
EXPECTED_CHARACTER_COUNT = 92
EXPECTED_WORD_COUNT = 17


def test_entry() -> None:
    destination = write_entry()
    contents = destination.read_text(encoding="utf-8")

    assert ENTRY_LINE == EXPECTED_LINE
    assert contents == EXPECTED_LINE + "\n"
    assert len(EXPECTED_LINE) == EXPECTED_CHARACTER_COUNT
    assert len(EXPECTED_LINE.split()) == EXPECTED_WORD_COUNT


if __name__ == "__main__":
    test_entry()
    print("OK")
