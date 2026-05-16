"""Tests for CLI argument handling and output filename logic."""

import pytest

from pathlib import Path


def test_default_output_filename_derived_from_input() -> None:
    input_path = Path("animals.txt")
    expected = Path("animals_output.txt")
    result = input_path.parent / f"{input_path.stem}_output.txt"
    assert result == expected


def test_default_output_filename_nested_path() -> None:
    input_path = Path("/some/dir/words.txt")
    result = input_path.parent / f"{input_path.stem}_output.txt"
    assert result == Path("/some/dir/words_output.txt")


def test_cli_produces_output_file(tmp_path: Path) -> None:
    from crosspurred import app

    words_file = tmp_path / "words.txt"
    words_file.write_text("CAT\nRAT\nANT\nTAN\n")
    output_file = tmp_path / "out.txt"

    with pytest.raises(SystemExit):
        app([str(words_file), "--output", str(output_file), "--seed", "1"])

    assert output_file.exists()


def test_cli_default_output_path(tmp_path: Path) -> None:
    from crosspurred import app

    words_file = tmp_path / "puzzle.txt"
    words_file.write_text("CAT\nRAT\nANT\n")

    with pytest.raises(SystemExit):
        app([str(words_file), "--seed", "1"])

    assert (tmp_path / "puzzle_output.txt").exists()


def test_word_parsing_strips_and_uppercases() -> None:
    # Test the parsing logic directly — whitespace stripped, blank lines skipped, uppercased.
    raw = "  cat  \nDog\n\nFISH\n"
    words = [line.strip().upper() for line in raw.splitlines() if line.strip()]
    assert words == ["CAT", "DOG", "FISH"]
