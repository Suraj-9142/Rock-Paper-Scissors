# Rock, Paper, Scissors 🪨📄✂️

A simple desktop Rock, Paper, Scissors game built with Python's Tkinter library. Play against the computer in a best-of-style match — first to 5 points wins!

## Features

- Clean, simple graphical interface built with Tkinter
- Play Rock, Paper, or Scissors against a computer opponent with random choices
- Live score tracking for both Human and Computer
- Automatic game-over detection and popup when a player reaches 5 points
- Game automatically resets after a win

## Requirements

- Python 3.x
- Tkinter (usually included with Python by default)

No external dependencies or installation required beyond a standard Python installation.

## How to Run

1. Save the code to a file, e.g. `rock_paper_scissors.py`
2. Run it from your terminal:

```bash
python rock_paper_scissors.py
```

3. The game window will open. Click **Rock**, **Paper**, or **Scissors** to play a round.

## How to Play

- Choose **Rock**, **Paper**, or **Scissors** by clicking the corresponding button.
- The computer randomly selects its move at the same time.
- Standard rules apply:
  - Rock beats Scissors
  - Scissors beats Paper
  - Paper beats Rock
  - Matching choices result in a draw
- The first player (Human or Computer) to reach **5 points** wins the game.
- A popup will announce the winner, and the scores will automatically reset for a new game.

## Project Structure

```
rock_paper_scissors.py   # Main game script (UI + game logic)
README.md                # Project documentation
```

## Possible Future Improvements

- Add sound effects or animations for each round
- Allow customizable winning score (instead of a fixed 5)
- Add a "best of N rounds" mode
- Display move history or a running log of previous rounds
- Package as a standalone executable (e.g. using PyInstaller)

## License

This project is free to use and modify for personal or educational purposes.
