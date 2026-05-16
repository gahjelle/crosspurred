# Proposal: Crossword Generator

## Summary

Build a CLI tool that takes a plain-text word list and lays the words out as a
"word island" crossword grid — words intersect at shared letters, with no
adjacency between non-intersecting words. The result is printed to the console
(via Rich) and saved to a plain-text file.

## Goals

- Accept a word list (one word per line) as input
- Place all words in a valid crossword layout, or warn about any that couldn't
  be placed
- Produce varied output: running the tool on the same word list multiple times
  should yield different layouts
- Print the grid to the console with Rich formatting
- Save the grid to a plain-text file

## Non-goals

- American-style filled crosswords (black squares, symmetric grid)
- Clue generation
- Interactive editing of the grid
- Very large word lists (initial target: 20–50 words)

## Approach

### Algorithm: greedy stale-queue with randomized restarts

Each run shuffles the word list, then processes a queue:

1. Pop the front word; attempt to find a valid placement
2. If a valid placement exists, score all candidates and place the best one;
   reset the stale counter
3. If no placement is found, push the word to the back of the queue and
   increment the stale counter
4. Stop when the queue is empty or the stale counter reaches the current queue
   length (nothing new can be placed)

Repeat for `--restarts N` runs (default 20). Keep the run that places the most
words; break ties by smallest bounding-box area.

### Validity rules

A candidate placement is valid if:
- No cell conflict: every cell the word would occupy is either empty or holds
  the same letter (intersection)
- No bleed: the cell immediately before the word start and after the word end
  are empty
- No parallel adjacency: every cell perpendicular to the word is empty, except
  at the intersection cell itself

### Scoring a placement

```
score = -(bbox_width × bbox_height) + w × intersection_count
```

`intersection_count` is the number of letters the new word shares with
already-placed cells. The compactness term rewards keeping the grid tight;
the intersection term rewards threading through multiple existing words.

### Randomness sources

- Word order is shuffled at the start of each run
- The first word is placed at the origin with a randomly chosen orientation (H or V)
- Among placements with equal scores, one is chosen at random

`--seed` pins the random state for reproducible output.

## Data model

```python
from typing import Literal

type Direction = Literal["H", "V"]
type Grid = dict[tuple[int, int], str]

@dataclass
class PlacedWord:
    word: str
    origin: tuple[int, int]
    direction: Direction
```

The `Grid` is derived from `list[PlacedWord]` and normalized so the top-left
occupied cell is always `(0, 0)`.

## CLI

```
crosspurr <words_file> [--output <path>] [--restarts <n>] [--seed <int>]
```

| Argument | Default | Description |
|---|---|---|
| `words_file` | (required) | Path to plain-text word list, one word per line |
| `--output` | `{stem}_output.txt` | Output file path |
| `--restarts` | `20` | Number of independent greedy runs |
| `--seed` | (random) | RNG seed for reproducible layouts |

## Module structure

```
src/crosspurr/
  __init__.py   — cyclopts CLI entry point
  grid.py       — Grid type, placement validity, coordinate normalization
  solver.py     — greedy_run(), solve() with restarts
  render.py     — Rich console renderer + plain-text file writer
```

## Dependencies

- `cyclopts` — CLI
- `rich` — console output

## Open questions

- What weight `w` to use for `intersection_count` in the scoring function?
  A value around 3–5× a single-cell bbox area is a reasonable starting point;
  may need tuning against real word lists.

## Decided

- Console output is plain black/white — no per-word color highlighting
