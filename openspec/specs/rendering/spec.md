# Rendering Spec

## Purpose

The rendering capability covers how the solved crossword grid is prepared for output: normalizing coordinates so the grid starts at (0, 0), printing it to the console via Rich, writing a plain-text file, and deriving the default output filename when none is specified.

## Requirements

### Requirement: Grid normalization before rendering
Before rendering, the grid SHALL be normalized so that the minimum occupied row and
column are both 0, with all other coordinates shifted accordingly.

#### Scenario: Negative coordinates normalized
- **WHEN** the grid contains cells with negative row or column values
- **THEN** all coordinates SHALL be shifted so the top-left occupied cell is at (0, 0)

### Requirement: Console output via Rich
The tool SHALL print the crossword grid to the console using Rich. Each occupied cell
SHALL render as its letter; each unoccupied cell SHALL render as a single space.
Characters SHALL be printed adjacent with no extra spacing between columns or rows.
Output SHALL be plain black-and-white with no per-word color highlighting.

#### Scenario: Occupied cells show their letter
- **WHEN** the grid is printed to the console
- **THEN** each occupied cell displays its single uppercase letter

#### Scenario: Empty cells are spaces
- **WHEN** the grid is printed to the console
- **THEN** each unoccupied cell within the bounding box displays as a single space

#### Scenario: No extra spacing between cells
- **WHEN** the grid is printed to the console
- **THEN** adjacent cells (occupied or empty) have no separator character between them

### Requirement: Plain-text file output
The tool SHALL save the grid to a plain-text file using the same character layout
as the console output (letters and spaces, no ANSI codes or Rich markup).
Each row of the grid SHALL be one line in the file.

#### Scenario: File contains raw characters only
- **WHEN** the grid is saved to file
- **THEN** the file contains only ASCII letters, spaces, and newlines — no ANSI
  escape codes or markup

#### Scenario: Each grid row is one file line
- **WHEN** the grid is saved to file
- **THEN** row `r` of the grid is written as line `r+1` of the file

### Requirement: Default output filename
When no `--output` path is supplied, the tool SHALL derive the output filename from
the input file's stem by appending `_output.txt`.

#### Scenario: Default filename derived from input
- **WHEN** the user runs `crosspurr words.txt` without `--output`
- **THEN** the grid is saved to `words_output.txt` in the current directory
