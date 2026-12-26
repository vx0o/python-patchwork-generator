# Python Patchwork Puzzle

An interactive Python coursework project that generates a patterned patchwork grid, shuffles it as a sliding-tile puzzle and lets the player reconstruct the original layout.

## Features

- Choose a 5 × 5, 7 × 7 or 9 × 9 board and three distinct colours.
- Draw patterned tiles using lines, shapes and position-based rules.
- Remove the bottom-right tile and shuffle the board through legal adjacent moves.
- Animate valid tile moves, ignore invalid selections and detect the solved pattern.
- Play again without restarting the program.

## Requirements

- Python 3 with Tkinter available.
- A graphical desktop environment.
- The existing `graphix.py` teaching library in the same directory as the main script.

## Run

Open a terminal in the repository directory and run:

```bash
python python_patchwork.py
```

1. Enter a board size: `5`, `7` or `9`.
2. Choose three distinct colours from red, green, blue, pink, orange and purple.
3. Click inside the graphics window to start the puzzle.
4. Enter a positive number of shuffle moves in the terminal.
5. Click a tile directly next to the empty space to slide it.
6. When the original layout is restored, the program announces success. Enter `yes` to play again, or `no` to finish. A final click closes the graphics window.

## Implementation

- Input validation for board size, colour choices and shuffle count.
- Modular functions for drawing and positioning graphical objects.
- A two-dimensional tile structure to store puzzle state.
- Neighbour detection, legal moves and animation.
- A target-layout comparison to check whether the puzzle has been solved.

## Limitations and future improvements

This is a learning project, not a production game. The shuffle may repeat or undo a prior move, so a requested number of moves does not guarantee a corresponding puzzle difficulty. Potential improvements include avoiding immediate undo moves during shuffling, separating puzzle logic from drawing code, and adding automated tests for game logic.

## Attribution and licensing

The application was developed as university coursework. The included `graphix.py` is a University of Portsmouth teaching-library modification of John Zelle's `graphics.py`. Its source header identifies it as GPL-licensed software; the repository's MIT license should not be read as relicensing that third-party library. Verify the applicable licensing and redistribution requirements before reusing or distributing a combined version.
