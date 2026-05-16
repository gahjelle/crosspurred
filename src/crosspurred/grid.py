"""Grid types, placement validation, scoring, and normalization."""

from dataclasses import dataclass
from typing import Literal

type Direction = Literal["H", "V"]
type Grid = dict[tuple[int, int], str]

_INTERSECTION_WEIGHT: int = 4
_DIRECTIONS: tuple[Direction, Direction] = ("H", "V")


@dataclass(frozen=True)
class PlacedWord:
    """A word placed in the crossword grid."""

    word: str
    origin: tuple[int, int]
    direction: Direction


def build_grid(placed: list[PlacedWord]) -> Grid:
    """Build a sparse grid dict from a list of placed words."""
    grid: Grid = {}
    for pw in placed:
        for i, ch in enumerate(pw.word):
            grid[_cell(pw.origin, pw.direction, i)] = ch
    return grid


def _cell(
    origin: tuple[int, int], direction: Direction, offset: int
) -> tuple[int, int]:
    row, col = origin
    if direction == "H":
        return (row, col + offset)
    return (row + offset, col)


def _word_cells(
    word: str, origin: tuple[int, int], direction: Direction
) -> list[tuple[int, int]]:
    return [_cell(origin, direction, i) for i in range(len(word))]


def is_valid_placement(
    word: str, origin: tuple[int, int], direction: Direction, grid: Grid
) -> bool:
    """Return True if the word can be placed without violating any rule."""
    return (
        not _has_conflict(word, origin, direction, grid)
        and not _has_bleed(word, origin, direction, grid)
        and not _has_parallel_adjacency(word, origin, direction, grid)
    )


def _has_conflict(
    word: str, origin: tuple[int, int], direction: Direction, grid: Grid
) -> bool:
    for i, ch in enumerate(word):
        cell = _cell(origin, direction, i)
        if cell in grid and grid[cell] != ch:
            return True
    return False


def _has_bleed(
    word: str, origin: tuple[int, int], direction: Direction, grid: Grid
) -> bool:
    row, col = origin
    n = len(word)
    if direction == "H":
        before = (row, col - 1)
        after = (row, col + n)
    else:
        before = (row - 1, col)
        after = (row + n, col)
    return before in grid or after in grid


def _has_parallel_adjacency(
    word: str, origin: tuple[int, int], direction: Direction, grid: Grid
) -> bool:
    for i in range(len(word)):
        cell = _cell(origin, direction, i)
        if cell in grid:
            # Intersection cell — perpendicular neighbours belong to the crossing word.
            continue
        row, col = cell
        neighbors: list[tuple[int, int]]
        if direction == "H":
            neighbors = [(row - 1, col), (row + 1, col)]
        else:
            neighbors = [(row, col - 1), (row, col + 1)]
        if any(n in grid for n in neighbors):
            return True
    return False


def find_valid_placements(
    word: str, grid: Grid
) -> list[tuple[tuple[int, int], Direction]]:
    """Return all valid (origin, direction) placements for word in the current grid."""
    if not grid:
        return [((0, 0), "H"), ((0, 0), "V")]

    seen: set[tuple[tuple[int, int], Direction]] = set()
    candidates: list[tuple[tuple[int, int], Direction]] = []

    for (grow, gcol), letter in grid.items():
        for i, ch in enumerate(word):
            if ch != letter:
                continue
            direction: Direction
            for direction in _DIRECTIONS:
                origin: tuple[int, int]
                if direction == "H":
                    origin = (grow, gcol - i)
                else:
                    origin = (grow - i, gcol)
                key: tuple[tuple[int, int], Direction] = (origin, direction)
                if key in seen:
                    continue
                seen.add(key)
                if is_valid_placement(word, origin, direction, grid):
                    candidates.append((origin, direction))

    return candidates


def score_placement(
    word: str,
    origin: tuple[int, int],
    direction: Direction,
    grid: Grid,
) -> int:
    """Score a placement: penalizes large bounding box, rewards intersections."""
    word_cells = _word_cells(word, origin, direction)
    intersection_count = sum(1 for c in word_cells if c in grid)

    all_cells = list(grid.keys()) + [c for c in word_cells if c not in grid]
    rows = [r for r, _ in all_cells]
    cols = [c for _, c in all_cells]
    bbox_w = max(cols) - min(cols) + 1
    bbox_h = max(rows) - min(rows) + 1

    return -(bbox_w * bbox_h) + _INTERSECTION_WEIGHT * intersection_count


def normalize(placed: list[PlacedWord]) -> list[PlacedWord]:
    """Shift all placements so the top-left occupied cell is at (0, 0)."""
    if not placed:
        return placed
    grid = build_grid(placed)
    min_row = min(r for r, _ in grid)
    min_col = min(c for _, c in grid)
    return [
        PlacedWord(
            word=pw.word,
            origin=(pw.origin[0] - min_row, pw.origin[1] - min_col),
            direction=pw.direction,
        )
        for pw in placed
    ]
