# Placement Spec

## Purpose

The placement capability covers all logic for determining where words can be placed on the crossword grid: validity rules (conflict, bleed, adjacency), scoring of candidate placements, the stale-queue algorithm that drives word ordering, and the randomized-restart strategy that finds the best overall solution.

## Requirements

### Requirement: No letter conflict at placement
A word placement SHALL be rejected if any cell it would occupy is already occupied
by a different letter.

#### Scenario: Conflicting letter blocks placement
- **WHEN** a word is placed such that one of its cells overlaps an occupied cell
  containing a different letter
- **THEN** that placement is considered invalid and SHALL NOT be used

#### Scenario: Matching letter allows intersection
- **WHEN** a word is placed such that one of its cells overlaps an occupied cell
  containing the same letter
- **THEN** that cell is treated as a valid intersection and the placement MAY proceed
  subject to other validity rules

### Requirement: No word bleed at endpoints
A word placement SHALL be rejected if the cell immediately before its start or
immediately after its end (along its direction) is occupied.

#### Scenario: Cell before start is occupied
- **WHEN** a candidate horizontal word starts at column `c` and cell `(c-1, row)`
  is occupied
- **THEN** the placement is invalid

#### Scenario: Cell after end is occupied
- **WHEN** a candidate horizontal word ends at column `c` and cell `(c+1, row)`
  is occupied
- **THEN** the placement is invalid

### Requirement: No parallel adjacency
A word placement SHALL be rejected if any cell perpendicular to the word (the row
above and below for a horizontal word; the column left and right for a vertical word)
is occupied, unless that cell is at an intersection.

#### Scenario: Parallel word touches without intersecting
- **WHEN** a horizontal word is placed and a cell in the row directly above or below
  is occupied by a letter that is not at a crossing point with the new word
- **THEN** the placement is invalid

#### Scenario: Intersection cell exempted from adjacency check
- **WHEN** the perpendicular cell that is occupied is the exact intersection cell
  (the shared letter)
- **THEN** the adjacency rule does not reject the placement for that cell

### Requirement: Placement scoring
Each valid placement candidate SHALL receive a numeric score used to select the
best option. The score is computed as:
`score = -(bbox_width × bbox_height) + w × intersection_count`
where `bbox_width` and `bbox_height` are the dimensions of the bounding box after
adding the word, `intersection_count` is the number of cells shared with existing
placed letters, and `w` is an internal weight constant.

#### Scenario: More compact placement scores higher
- **WHEN** two valid placements for the same word result in different bounding boxes
- **THEN** the placement producing the smaller bounding box SHALL have a higher score
  (all else equal)

#### Scenario: More intersections score higher
- **WHEN** two valid placements have identical bounding boxes but different
  intersection counts
- **THEN** the placement with more intersections SHALL have a higher score

### Requirement: Stale-queue placement algorithm
The placement engine SHALL process words using a stale-queue loop:
1. Pop the front word from the queue
2. If valid placements exist, choose the best-scoring one (random tie-breaking),
   reset the stale counter to zero
3. If no valid placement exists, push the word to the back of the queue and
   increment the stale counter
4. Stop when the queue is empty or the stale counter equals the current queue length

#### Scenario: All words placed when possible
- **WHEN** every word in the input list can be validly placed
- **THEN** the algorithm SHALL terminate with an empty queue and all words placed

#### Scenario: Skipped word retried after new placement
- **WHEN** a word cannot be placed on first attempt but a subsequent word creates
  new intersection opportunities
- **THEN** the skipped word SHALL be retried and MAY be placed successfully

#### Scenario: Terminates when nothing new can be placed
- **WHEN** the stale counter reaches the current queue length without any placement
- **THEN** the algorithm SHALL stop and treat remaining queued words as unplaceable

### Requirement: Randomized restarts
The solver SHALL run the placement algorithm `N` independent times (default 20),
each time with a freshly shuffled word order and a randomly chosen orientation for
the first word. The best run is selected by: most words placed first; smallest
bounding-box area as tiebreaker.

#### Scenario: Best run selected by coverage then compactness
- **WHEN** multiple runs complete with different numbers of placed words
- **THEN** the run with the most placed words SHALL be selected; ties broken by
  smallest bounding-box area

#### Scenario: Same seed produces same result
- **WHEN** the tool is invoked twice with identical input and the same `--seed` value
- **THEN** the output grid SHALL be identical on both runs
