# Agent Notes — crosspurred

## Architecture

- `PlacedWord(word, origin, direction)` is the source of truth. `Grid` (`dict[tuple[int,int], str]`) is always derived via `build_grid()`, never mutated directly.
- Grid coordinates are `(row, col)`: row 0 is the top row, increases downward.
- Normalization (top-left cell → `(0, 0)`) happens at render time only, not during placement.

## Key constants

- `_INTERSECTION_WEIGHT = 4` in `grid.py` — scoring weight for intersections vs. bounding-box area. Tunable; expose as a CLI flag if users find grids too sparse or too clumped.

## Testing gotcha

- `cyclopts` calls `sys.exit(0)` after a successful command. CLI tests must use `with pytest.raises(SystemExit)`.
- Words placed vertically do not appear as contiguous substrings in the text file output — don't assert `"WORD" in content` unless you know the word is placed horizontally.

## Tooling

- Add dependencies with `uv add <pkg>` — never edit `pyproject.toml` directly.
- Dev dependencies: `uv add --dev <pkg>`.
- Run tests: `uv run pytest`.
- Entry point: `crosspurred = "crosspurred:main"` in `pyproject.toml`.
