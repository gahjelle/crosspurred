"""Console and file rendering for crossword grids."""

from pathlib import Path

from rich.console import Console
from rich.panel import Panel

from crosspurred.grid import PlacedWord, build_grid, normalize

_console = Console()


def grid_to_lines(placed: list[PlacedWord]) -> list[str]:
    """Convert placed words to one string per grid row, empty cells as spaces."""
    normalized = normalize(placed)
    grid = build_grid(normalized)
    if not grid:
        return []
    max_row = max(r for r, _ in grid)
    max_col = max(c for _, c in grid)
    return [
        "".join(grid.get((row, col), " ") for col in range(max_col + 1))
        for row in range(max_row + 1)
    ]


def print_grid(placed: list[PlacedWord]) -> None:
    """Print the crossword grid to the console using Rich."""
    lines = grid_to_lines(placed)
    _console.print(Panel("\n".join(lines), expand=False))


def save_grid(placed: list[PlacedWord], path: Path) -> None:
    """Save the crossword grid to a plain-text file."""
    lines = grid_to_lines(placed)
    path.write_text("\n".join(lines) + "\n")
