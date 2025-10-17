# Tic-Tac-Toe AI (Minimax)

Simple Tic‑Tac‑Toe desktop app using Tkinter with an AI opponent powered by Minimax.

## Overview
- main.py: Tkinter GUI. Player is X, AI is O. Click a cell to play. UI includes difficulty buttons and a New Game control.
- minimax.py: AI logic. Implements Minimax, a depth-limited variant for "hard", and simple/random behaviors for "beginner" and "medium".
- Board representation: a list of 9 strings (' ' for empty, 'X', 'O').

## Features
- Four difficulty levels:
  - beginner — random move
  - medium — random mistakes (50% chance)
  - hard — depth-limited minimax (depth = 3)
  - extreme — full minimax (perfect play)
- Visual win highlighting and status messages.
- New Game button and level switch (resets board).

## Requirements
- Python 3.8+
- Tkinter (included with standard Python on most platforms)

## Run (Windows)
Open a command prompt and run:
```
cd d:\tic_tac_toe_ai
python main.py
```

## Important functions (minimax.py)
- best_move(board, level='extreme') — chooses and places AI move on the board.
- minimax(board, is_maximizing) — full Minimax evaluation.
- minimax_depth(board, is_maximizing, depth, depth_limit) — depth-limited Minimax for "hard".
- check_winner(board, player) — returns True if player has won.
- is_board_full(board) — checks for tie.

## Notes
- The AI writes directly into the shared `board` list used by the GUI.
- Switching difficulty resets the game.
- The UI disables buttons for occupied cells and after a win.

## License
MIT-style — adapt and reuse as needed.