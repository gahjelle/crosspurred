## Context

Fresh project skeleton (`src/crosspurr/__init__.py` with a stub `main()`). No existing
placement logic. The tool is built with uv + Python ≥ 3.14, cyclopts for the CLI, and
Rich for console output. Target word list size is 20–50 words.

## Goals / Non-Goals

**Goals:**
- Design a placement engine that fits all supplied words into a compact crossword grid
- Produce varied layouts for the same word list across runs
- Render the grid cleanly to console and plain-text file

**Non-Goals:**
- Dense American-style crosswords (symmetric, filled with black squares)
- Clue generation or puzzle solving
- Interactive editing
- Performance optimisation beyond 50-word lists

## Decisions

### 1. Algorithm: greedy stale-queue with randomized restarts (over backtracking / CSP)

Backtracking is complete but has exponential worst-case complexity. For 20–50 words,
a greedy approach with randomized restarts gives statistically good coverage without
worst-case blow-up. The stale counter provides a clean termination condition without
requiring a hard word limit.

Alternatives considered:
- **Constraint propagation (CSP)**: correct and complete, but complex to implement and
  slower for this word-list size.
- **Pure random restarts without greedy**: too slow to converge; greedy reduces the
  search space on each run.

### 2. Grid representation: `dict[tuple[int, int], str]` (over 2D list)

The sparse dict handles negative coordinates naturally — no pre-sizing or recentring
needed during placement. Coordinate normalization (shifting so top-left is `(0, 0)`)
happens once at render time.

Alternatives considered:
- **2D list with padding**: requires bounding-box tracking and resizing on negative
  coordinates; more bookkeeping for no benefit at this scale.

### 3. Separate `PlacedWord` from `Grid`

`PlacedWord(word, origin, direction)` is the source of truth. The `Grid` dict is derived
from a list of `PlacedWord` values and regenerated when needed. This keeps placement
metadata available for future use (clue numbering, per-word highlighting) without
complicating the core algorithm.

### 4. Validity rule: no parallel adjacency

Without cell spacing in the output, two words touching without intersecting visually
merge. Enforcing that perpendicular cells are empty (except at the intersection itself)
and that word endpoints have a one-cell gap prevents this.

### 5. Scoring: `-(bbox_width × bbox_height) + w × intersection_count`

The negative bounding-box area drives compactness. The intersection bonus rewards
placements that thread through multiple existing words, which also naturally improve
compactness. Weight `w` is an internal constant (starting value: 4) that can be exposed
as a parameter if empirical testing shows the default is poor.

### 6. Randomness via shuffle + tie-breaking (not stochastic scoring)

Word-order shuffle at the start of each run is the primary randomness source. Random
tie-breaking among equal-scoring placements and random first-word orientation add
variety within a run. This keeps the core algorithm deterministic and debuggable while
still producing diverse output.

## Risks / Trade-offs

- **Greedy may fail to place all words** — certain word combinations have no valid
  layout regardless of order. Mitigation: warn the user and report which words were
  skipped; increasing `--restarts` can help but cannot guarantee 100% placement.

- **Scoring weight `w` needs empirical tuning** — too low and the grid sprawls; too
  high and compactness is achieved by piling words on a single cluster, blocking later
  placements. Mitigation: start at 4, test against representative word lists, expose
  as a flag if needed.

- **First word is always isolated** — no intersections are possible for the first word,
  so it's placed unconditionally. Subsequent words build around it. A bad first word
  (e.g., short, few common letters) reduces overall connectivity. Mitigation: sort
  words longest-first before shuffling limits this effect.

## Open Questions

- Should `w` (intersection weight) be exposed as `--weight` on the CLI, or kept
  internal until empirically validated?
