from main import ENTRY_LINE, write_entry

EXPECTED_LINE = "Our disaster recovery plan worked, in the region we had deleted to save $40 a month."
EXPECTED_CHARACTER_COUNT = 84
EXPECTED_WORD_COUNT = 16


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
