## 1. Project setup

- [x] 1.1 Run `uv add cyclopts rich` to add dependencies
- [x] 1.2 Create module files: `grid.py`, `solver.py`, `render.py`

## 2. Grid and placement logic (`grid.py`)

- [x] 2.1 Define `Direction` type alias and `PlacedWord` dataclass
- [x] 2.2 Implement `Grid = dict[tuple[int, int], str]` derivation from a list of `PlacedWord`
- [x] 2.3 Implement conflict check: reject placement if a cell is occupied by a different letter
- [x] 2.4 Implement bleed check: reject if cell before start or after end is occupied
- [x] 2.5 Implement parallel-adjacency check: reject if perpendicular cells are occupied outside the intersection
- [x] 2.6 Implement `find_valid_placements(word, grid)` returning all valid candidate placements
- [x] 2.7 Implement placement scoring: `-(bbox_width × bbox_height) + w × intersection_count`
- [x] 2.8 Implement grid normalization: shift all coordinates so top-left occupied cell is `(0, 0)`

## 3. Solver (`solver.py`)

- [x] 3.1 Implement `greedy_run(words, rng)` using the stale-queue loop with random tie-breaking
- [x] 3.2 Implement `solve(words, restarts, seed)` running `greedy_run` N times and returning the best result
- [x] 3.3 Verify reproducibility: same seed produces same output

## 4. Rendering (`render.py`)

- [x] 4.1 Implement grid-to-lines conversion: normalize coordinates, map to 2D character grid, empty cells as spaces
- [x] 4.2 Implement `print_grid(placed_words)` using Rich console (black-and-white, no extra cell spacing)
- [x] 4.3 Implement `save_grid(placed_words, path)` writing plain ASCII lines to file

## 5. CLI (`__init__.py`)

- [x] 5.1 Wire up cyclopts app with `words_file`, `--output`, `--restarts`, `--seed` arguments
- [x] 5.2 Implement word file parsing: read lines, uppercase, strip, skip blanks
- [x] 5.3 Apply default output path logic: `{stem}_output.txt` when `--output` is omitted
- [x] 5.4 Print Rich warning listing any words that could not be placed
- [x] 5.5 Call solver, then print grid to console and save to file

## 6. Tests

- [x] 6.1 Unit-test all three validity checks with minimal grids
- [x] 6.2 Unit-test scoring function
- [x] 6.3 Unit-test stale-queue termination (words that can never be placed)
- [x] 6.4 Test reproducibility: same seed, same output
- [x] 6.5 Test default output filename derivation
