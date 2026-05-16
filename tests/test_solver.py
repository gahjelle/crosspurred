"""Tests for the greedy placement solver."""

from crosspurred.solver import solve


def test_all_words_placed_when_possible() -> None:
    words = ["PYTHON", "YTHON", "HON"]  # share many letters
    placed, unplaced = solve(words, restarts=10, seed=1)
    assert len(placed) + len(unplaced) == len(words)
    assert len(unplaced) == 0


def test_stale_queue_terminates_and_reports_unplaced() -> None:
    # "XYZ" and "QQQ" share no letters — one will be placed, one cannot be.
    words = ["XYZ", "QQQ"]
    placed, unplaced = solve(words, restarts=5, seed=42)
    assert len(placed) == 1
    assert len(unplaced) == 1


def test_reproducibility_same_seed_same_output() -> None:
    words = ["PYTHON", "SNAKE", "TURTLE", "LIZARD", "GECKO"]
    placed1, unplaced1 = solve(words, restarts=10, seed=99)
    placed2, unplaced2 = solve(words, restarts=10, seed=99)
    assert placed1 == placed2
    assert unplaced1 == unplaced2


def test_different_seeds_can_produce_different_layouts() -> None:
    words = ["PYTHON", "SNAKE", "COBRA", "VIPER", "RAIN", "SUN"]
    placed1, _ = solve(words, restarts=20, seed=1)
    placed2, _ = solve(words, restarts=20, seed=2)
    # Not guaranteed to differ, but with enough words and restarts it almost always will.
    origins1 = {pw.word: pw.origin for pw in placed1}
    origins2 = {pw.word: pw.origin for pw in placed2}
    assert origins1 != origins2


def test_best_run_selected_by_word_count() -> None:
    # With only 1 restart, we get exactly what greedy_run produces.
    # With more restarts and a tricky list, more words should be placed.
    words = ["PYTHON", "SNAKE", "COBRA", "VIPER", "CAT", "RAT", "ANT"]
    placed_few, _ = solve(words, restarts=1, seed=7)
    placed_many, _ = solve(words, restarts=50, seed=7)
    assert len(placed_many) >= len(placed_few)
