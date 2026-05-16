# CLI Spec

## Purpose

The CLI capability covers how the user invokes the crossword generator tool: reading a word list from a file, configuring the run via command-line arguments, and reporting warnings when words cannot be placed.

## Requirements

### Requirement: Word list input from file
The tool SHALL read words from a plain-text file passed as the first positional
argument, one word per line. Words SHALL be normalized to uppercase before processing.
Blank lines and leading/trailing whitespace SHALL be ignored.

#### Scenario: Words read and uppercased
- **WHEN** the user passes a file containing `cat\nDog\n  FISH  \n`
- **THEN** the tool processes the words `["CAT", "DOG", "FISH"]`

#### Scenario: Blank lines ignored
- **WHEN** the input file contains blank lines between words
- **THEN** blank lines are silently skipped and do not produce empty entries

### Requirement: CLI arguments
The CLI SHALL accept the following arguments via cyclopts:

| Argument | Type | Default | Description |
|---|---|---|---|
| `words_file` | Path (positional, required) | — | Path to the word list file |
| `--output` | Path (optional) | `{stem}_output.txt` | Output file path |
| `--restarts` | int | 20 | Number of independent placement runs |
| `--seed` | int \| None | None | RNG seed for reproducible output |

#### Scenario: Default output path used when omitted
- **WHEN** `--output` is not supplied and the input file is `animals.txt`
- **THEN** the output is written to `animals_output.txt`

#### Scenario: Explicit output path respected
- **WHEN** the user passes `--output /tmp/puzzle.txt`
- **THEN** the output is written to `/tmp/puzzle.txt`

#### Scenario: Seed produces reproducible output
- **WHEN** `--seed 42` is passed on two separate invocations with the same input
- **THEN** both invocations produce identical output files

### Requirement: Warning for unplaceable words
If any words cannot be placed after all restarts, the tool SHALL print a warning
to the console listing the unplaceable words. The tool SHALL still save and display
the grid with the words that were successfully placed.

#### Scenario: Warning printed for skipped words
- **WHEN** one or more words cannot be placed in any restart run
- **THEN** the tool prints a warning naming each unplaceable word before displaying
  the grid

#### Scenario: Partial grid still saved
- **WHEN** some words cannot be placed
- **THEN** the grid containing all successfully placed words is still printed to
  the console and saved to the output file
