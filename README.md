<!-- # Arcade-Core

A multi-user game hub built using Bash and Python.

## Features
- User authentication (SHA-256)
- Multiple games (TicTacToe, Othello, Connect4)
- Persistent Leaderboard
- Analysis with Matplotlib

## Structure
- main.sh -> authentication
- game.py -> core game engine
- games/ -> individual games
- leaderboard.sh -> statistics and ranking

## Team
- Om Prakash Behera
- Karmanya Gupta -->

# Arcade Core

> A multi-user game hub built with Bash and Python.

```
 █████╗ ██████╗  ██████╗ █████╗ ██████╗ ███████╗         ██████╗ ██████╗ ██████╗ ███████╗
██╔══██╗██╔══██╗██╔════╝██╔══██╗██╔══██╗██╔════╝        ██╔════╝██╔═══██╗██╔══██╗██╔════╝
███████║██████╔╝██║     ███████║██║  ██║█████╗          ██║     ██║   ██║██████╔╝█████╗  
██╔══██║██╔══██╗██║     ██╔══██║██║  ██║██╔══╝          ██║     ██║   ██║██╔══██╗██╔══╝  
██║  ██║██║  ██║╚██████╗██║  ██║██████╔╝███████╗        ╚██████╗╚██████╔╝██║  ██║███████╗
╚═╝  ╚═╝╚═╝  ╚═╝ ╚═════╝╚═╝  ╚═╝╚═════╝ ╚══════╝         ╚═════╝ ╚═════╝ ╚═╝  ╚═╝╚══════╝
```

---

## Overview

Arcade Core is a two-player game hub that combines a Bash authentication system with a Python/Pygame graphical game engine. Players log in or register at a terminal, then play classic board games in a GUI window with particle effects, scanline overlays, and a chiptune soundtrack.

Results are written to a persistent CSV history, and a leaderboard script ranks players by wins, losses, or win/loss ratio.

---

## Features

- **Secure authentication** — SHA-256 hashed passwords stored in `users.tsv`; plaintext is never written to disk
- **Register or login** from an interactive terminal menu navigable with arrow keys
- **Four games** — Tic-Tac-Toe (10×10, 5-in-a-row), Othello, Connect Four, and Checkers — all rendered in Pygame
- **Win detection via NumPy** — sliding window views and vectorised operations; no manual loops
- **Persistent history** — every result appended to `history.csv` (winner, loser, date, game)
- **Leaderboard** — `leaderboard.sh` reads history and prints a formatted table sorted by wins, losses, or ratio
- **Analytics** — Matplotlib charts (top players by wins, most-played games, best player per game) rendered in-game
- **Retro UI** — scanlines, vignette, animated particles, pixel fonts, and an animated ASCII title sequence

---

## Project Structure

```
Arcade-Core/
├── main.sh               # Entry point — authentication and game launcher
├── game.py               # Game engine — menu, stats, post-game loop
├── leaderboard.sh        # Leaderboard: reads history.csv, prints ranked table
├── title.sh              # Animated ASCII title screen (runs once on startup)
├── history.csv           # Persistent match records (auto-generated)
├── users.tsv             # Registered users with hashed passwords (auto-generated)
│
├── core/
│   └── game_base.py      # Abstract base class for all 2-player turn-based games
│
├── games/
│   ├── tictactoe.py      # Tic-Tac-Toe — 10×10 board, 5-in-a-row
│   ├── othello.py        # Othello (Reversi) — 8×8, flip-based
│   ├── connect4.py       # Connect Four — 6×7 vertical grid
│   └── checkers.py       # Checkers — 8×8 with king promotion and multi-jump
│
├── ui/
│   ├── menu.py           # Animated main menu and post-game menu
│   ├── renderer.py       # Pygame render loop, event normalisation
│   └── effects.py        # Scanlines, vignette, particle system
│
├── assets/
│   ├── fonts/
│   │   ├── PressStart2P.ttf
│   │   └── VT323.ttf
│   ├── sounds/
│   │   ├── bgm.ogg
│   │   ├── hover.wav
│   │   └── select.wav
│   └── img/
│       └── stats.png     # Generated when required by Matplotlib
│
├── requirements.txt      # Constains required python libraries for installation
│
└── Report/
    ├── report.pdf
    ├── report.tex
    └── makefile
```

---

## Requirements

| Dependency | Version |
|---|---|
| Python | 3.10+ |
| pygame-ce | latest |
| numpy | latest |
| matplotlib | latest |
| Bash | 4.0+ |

Install Python dependencies:

```bash
pip install pygame-ce numpy matplotlib
```

> **Note:** On some systems you may need `pip3` or the `--break-system-packages` flag depending on your environment.

> **Note:** Some systems won't permit system-wide installs; in which case use a `venv`.

> **Note:** It may be better to not use `Python 3.14` as there may exist some dependency issues.

---

## Running the Project

Everything starts from a single entry point:

```bash
./main.sh
```

`main.sh` will:
1. Play the animated ASCII title sequence
2. Present a terminal menu — **Login**, **Register**, or **Exit**
3. Authenticate two distinct players (SHA-256 hashed)
4. Launch `game.py` with both usernames as arguments

You should **never** call `game.py` directly.

---

## Authentication

- Usernames must contain only letters, numbers, and underscores
- Passwords are hashed with `sha256sum` before being written
- If a username does not exist, you will be offered the option to register inline
- Player 2 must be different from Player 1

Credentials are stored in `users.tsv` (tab-separated: `username<TAB>sha256hash`).

---

## Games

### Tic-Tac-Toe
Played on a **10×10 board**. The first player to place **5 marks in a row** (horizontal, vertical, or diagonal) wins. Hover previews show where your next mark will land.

### Othello (Reversi)
Standard **8×8** Othello rules. A move is valid only if it flanks at least one opponent disc in a straight line. All flanked discs are flipped. If a player has no valid moves, their turn is skipped. The player with more discs when neither player can move wins.

### Connect Four
A **7×7** vertical grid. Pieces fall to the lowest empty row. First to get **4 in a row** (horizontal, vertical, or diagonal) wins. A column hover preview shows where your piece will drop.

### Checkers
Standard **8×8** checkers. Pieces move diagonally on dark squares. Captures are mandatory when available. Pieces reaching the far rank are promoted to kings and may move in all four diagonal directions. Multi-jump chains are supported.

---

## Leaderboard

After each game, the post-game menu offers a **Leaderboard** button. This calls `leaderboard.sh` with a sort metric chosen from the in-game UI:

```bash
bash leaderboard.sh [wins|losses|ratio]
```

The script reads `history.csv`, computes per-game per-player stats using `awk`, and prints a formatted table centered to your terminal width. The default sort is by win/loss ratio.

**Sort options:**
- `wins` — sort by total wins descending
- `losses` — sort by total losses descending
- `ratio` — sort by win/loss ratio descending (default)

> **Ratio rule:** A player with wins and zero losses gets a ratio equal to their win count. A player with zero wins and zero losses gets 0.

Example output:

```
===========================================================================
                               LEADERBOARD
                            Sorted by ratio
===========================================================================
Game           | Player           | Wins | Losses |    Ratio
---------------------------------------------------------------------------
Connect4       | alice            |    7 |      1 |    7.000
Othello        | bob              |    4 |      2 |    2.000
TicTacToe      | alice            |    3 |      3 |    1.000
Checkers       | carol            |    1 |      4 |    0.250
```

The table and its header are dynamically centered to the current terminal width using `tput cols`, so it renders correctly whether you're on a narrow laptop or a wide monitor. Malformed or incomplete rows in `history.csv` are silently skipped.

---

## Analytics

From the **Game Stats** option in the main menu, or **View Stats** in the post-game menu, Matplotlib charts are rendered into the Pygame window:

- **Top Players by Wins** — bar chart per game or overall
- **Most Played Games** — pie chart by frequency
- **Best Player per Game** — horizontal bar chart of the highest-win player in each game

Charts are saved to `assets/img/stats.png` and displayed in-engine.

---

## Post-Game Flow

After each match concludes:

1. Results are appended to `history.csv`
2. A post-game menu appears: **Replay**, **Main Menu**, **View Stats**, or **Quit**
3. Choosing **View Stats** opens the stats screen; **Leaderboard** within it calls `leaderboard.sh`
4. **Replay** restarts the same game immediately
5. **Main Menu** returns to game selection

---

## Data Files

Both data files are created automatically on first run if NA.

**`history.csv`** — appended after every game:
```
winner,loser,date,game
alice,bob,2025-04-29,Connect4
```

**`users.tsv`** — written on registration:
```
alice<TAB><sha256-hash>
bob<TAB><sha256-hash>
```

---

## Team

- **Om Prakash Behera**
- **Karmanya Gupta**