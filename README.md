# Rock Paper Scissors

A simple command-line Rock Paper Scissors game written in Python. It is designed for two people playing on the same computer. Each player enters a move privately, and the program announces the result before starting another round.

## Features

- Two-player local gameplay
- Supports `rock`, `paper`, and `scissors`
- Case-insensitive input, such as `ROCK` or `Scissors`
- Whitespace around a move is ignored
- Player moves are hidden while they are typed with Python's `getpass` module
- Automatically repeats rounds in an infinite loop

## Requirements

- Python 3.6 or newer
- A terminal that supports hidden input through `getpass`

The project uses only Python's standard library, so no packages need to be installed.

## How to Run

1. Open a terminal in the project directory.
2. Run:

   ```bash
   python main.py
   ```

   On some systems, use:

   ```bash
   python3 main.py
   ```

3. Wait for the welcome message.
4. Player one enters a move, followed by player two.

The input is hidden, so the terminal may not show the characters as they are typed. Type the move and press Enter normally.

## Rules

The standard Rock Paper Scissors rules apply:

| Player one's move | Player two's move | Result |
| --- | --- | --- |
| Rock | Scissors | Player one wins |
| Scissors | Rock | Player two wins |
| Rock | Paper | Player two wins |
| Paper | Rock | Player one wins |
| Scissors | Paper | Player one wins |
| Paper | Scissors | Player two wins |
| Same move | Same move | Tie |

## How the Code Works

The entire game currently lives in [`main.py`](main.py).

### 1. Imports

The program imports:

- `time`, to pause briefly between messages and rounds
- `getpass`, to hide each player's move while it is entered
- `os` and `sys`, which are currently imported but not used

### 2. Game loop

The `while True` loop keeps the game running. At the beginning of each round, the program prints a welcome message and waits for three seconds.

### 3. Move values

The moves are stored in short variables:

```python
r = "rock"
p = "paper"
s = "scissors"
```

These variables are then used to compare the players' input.

### 4. Reading input

Each move is collected with `getpass.getpass()`:

```python
player_one = getpass.getpass("Player one, whats your move?= ").lower().strip()
```

`.lower()` makes uppercase input work, while `.strip()` removes extra spaces before or after the word.

### 5. Validation

The program checks whether both moves are one of the supported words. If either move is invalid, it prints an error message.

At present, the validation message does not skip the rest of the round. The program continues through the comparison statements, prints no result for an invalid combination, and starts another round. This is a known limitation of the current version.

### 6. Winner selection

The `if`/`elif` chain checks every possible pair of moves. For example:

```python
if player_one == r and player_two == s:
	print("Player one wins!")
```

The first condition that matches determines the message. The final comparison cases handle ties when both players choose the same move.

## Example Session

The moves are hidden while entering them, but the visible output looks similar to this:

```text
Welcome to rock paper scissors

Player one, whats your move?=
Player two, whats your move?=
Player one wins!
```

After the result, the program waits briefly and begins another round.

## Current Limitations

- There is no command to quit normally; stop the program with `Ctrl+C`.
- There is no score tracking.
- There is no single-player mode against the computer.
- Invalid input does not restart the round immediately.
- The winner logic is written as individual conditions, so adding more moves would require several new comparisons.
- The program does not define reusable functions yet.

## Possible Improvements

Good next steps for the project would be:

1. Add a `continue` after invalid input so an invalid round is discarded immediately.
2. Add a `quit` option and handle `KeyboardInterrupt` cleanly.
3. Move the winner logic into a function.
4. Use a dictionary or set for the valid moves.
5. Track wins, losses, and ties across rounds.
6. Add a computer opponent using Python's `random` module.
7. Add automated tests for all win, loss, tie, and invalid-input cases.

## Project Files

| File | Purpose |
| --- | --- |
| [`main.py`](main.py) | Contains the game loop, input handling, validation, and winner logic |
| [`thoughtprocess.txt`](thoughtprocess.txt) | Development notes about the original approach and known issues |
| [`README.md`](README.md) | Project documentation and usage instructions |

## License

No license has been specified for this project yet.
