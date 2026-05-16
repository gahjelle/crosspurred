"""Crossword puzzle generator CLI."""

from pathlib import Path

import cyclopts
from rich.console import Console

from crosspurred.render import print_grid, save_grid
from crosspurred.solver import solve

app = cyclopts.App(help="Generate a crossword puzzle from a word list.")
_console = Console()


@app.default
def _main(
    words_file: Path,
    *,
    output: Path | None = None,
    restarts: int = 20,
    seed: int | None = None,
) -> None:
    """Generate a crossword puzzle from a word list file."""
    words = [
        line.strip().upper()
        for line in words_file.read_text().splitlines()
        if line.strip()
    ]

    if output is None:
        output = words_file.parent / f"{words_file.stem}_output.txt"

    placed, unplaced = solve(words, restarts=restarts, seed=seed)

    if unplaced:
        _console.print(
            f"Warning: could not place {len(unplaced)} word(s): {', '.join(unplaced)}"
        )

    print_grid(placed)
    save_grid(placed, output)
    _console.print(f"Saved to [bold]{output}[/bold]")


def main() -> None:
    """Entry point for the CLI."""
    app()
