# crosspurred

Generate a crossword-style word grid from a list of words. Words are placed so they intersect at shared letters, forming a compact interlocking layout.

## Installation

```
uv tool install .
```

Or run without installing:

```
uv run crosspurred words.txt
```

## Usage

```
crosspurred WORDS-FILE [--output PATH] [--restarts N] [--seed INT]
```

### Arguments

| Argument | Default | Description |
|---|---|---|
| `WORDS-FILE` | *(required)* | Plain text file, one word per line |
| `--output` | `{stem}_output.txt` | Path to save the plain-text grid |
| `--restarts` | `20` | Number of independent layout attempts |
| `--seed` | *(random)* | Fix the random seed for reproducible output |

### Word list format

One word per line. Case-insensitive — all words are converted to uppercase. Blank lines are ignored.

```
python
snake
cobra
viper
rain
```

## Example

```
$ crosspurred animals.txt --seed 42
```

```
 RAT
  N
  TAP
    Y
  CAT  V
 C  H  I
 O  O  P
 B SNAKE
 R U   R
RAIN
```

The grid is printed to the console and saved to `animals_output.txt`.

If any words cannot be placed (no shared letters with the rest of the grid), a warning is printed and the remaining words are included in the output.

## Tips

- Running the same word list without `--seed` produces a different layout each time.
- Use `--seed` to save a layout you like and reproduce it later.
- Increase `--restarts` if you want the solver to work harder on tricky word lists.
