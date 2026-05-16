"""Greedy crossword placement solver with randomized restarts."""

import random
from collections import deque

from crosspurred.grid import (
    Direction,
    PlacedWord,
    build_grid,
    find_valid_placements,
    score_placement,
)


def greedy_run(words: list[str], rng: random.Random) -> list[PlacedWord]:
    """Run one greedy stale-queue placement attempt with the given RNG."""
    shuffled = list(words)
    rng.shuffle(shuffled)

    placed: list[PlacedWord] = []
    queue: deque[str] = deque(shuffled)
    stale = 0

    while queue:
        if stale >= len(queue):
            break
        word = queue.popleft()
        grid = build_grid(placed)
        candidates = find_valid_placements(word, grid)

        if not candidates:
            queue.append(word)
            stale += 1
            continue

        origin: tuple[int, int]
        direction: Direction

        if not placed:
            # First word: no intersections possible, pick orientation at random.
            origin, direction = rng.choice(candidates)
        else:
            scored = [(score_placement(word, o, d, grid), o, d) for o, d in candidates]
            max_score = max(s for s, _, _ in scored)
            best = [(o, d) for s, o, d in scored if s == max_score]
            origin, direction = rng.choice(best)

        placed.append(PlacedWord(word=word, origin=origin, direction=direction))
        stale = 0

    return placed


def _bbox_area(placed: list[PlacedWord]) -> int:
    if not placed:
        return 0
    grid = build_grid(placed)
    rows = [r for r, _ in grid]
    cols = [c for _, c in grid]
    return (max(rows) - min(rows) + 1) * (max(cols) - min(cols) + 1)


def solve(
    words: list[str],
    restarts: int = 20,
    seed: int | None = None,
) -> tuple[list[PlacedWord], list[str]]:
    """Run greedy placement with randomized restarts; return best result and unplaced words."""
    rng = random.Random(seed)  # noqa: S311

    best: list[PlacedWord] = []
    best_area = _bbox_area(best)

    for _ in range(restarts):
        placed = greedy_run(words, rng)
        area = _bbox_area(placed)
        if len(placed) > len(best) or (len(placed) == len(best) and area < best_area):
            best = placed
            best_area = area

    placed_set = {pw.word for pw in best}
    unplaced = [w for w in words if w not in placed_set]
    return best, unplaced
