# Hnefatafl (Viking Chess)

Hnefatafl is an ancient Norse strategy game with asymmetric sides. The attackers surround the board and try to capture the opposing King. The defenders protect the King and try to escort him to one of the four corner tiles.

This project implements the game rules in Python and provides an interactive Pygame interface. It can run as a desktop game or as a browser game through [pygbag](https://pygame-web.github.io/wiki/pygbag/).

## Play online

[Launch Hnefatafl in your browser](https://cordellwinward.github.io/hnefatafl/)

## Project details

### Game engine

The engine models the board, pieces, turns, legal movement, captures, and game-ending conditions. It supports:

- An 11 × 11 board with 24 attackers, 12 defenders, and 1 King
- Orthogonal movement along unobstructed paths
- Custodian capture, including special corner and throne interactions
- King capture and escape to the corners
- Turn changes, move history, and legal-move validation
- Game-over detection for captures, encirclement, blocked teams, and the turn limit

### Graphical interface

The Pygame interface provides a resizable game window, mouse and touch input, selectable pieces, possible-move indicators, instructions, move-error messages, and game-over screens.

### Web version

The desktop and browser versions use the same source code. Pygbag packages the Pygame game as WebAssembly, and GitHub Actions publishes the generated browser build to GitHub Pages.

## Current status

The core game and graphical interface are working, and the game is playable both as a desktop application and in the browser.

### Current limitations

- No computer opponent
- No undo control
- Not every Hnefatafl rules variant is supported

## Requirements

- Python 3.11 or newer
- `pygame-ce`
- `pygbag` for browser builds
- `pytest` for tests

Dependencies are pinned in [`requirements.txt`](requirements.txt) and [`requirements-dev.txt`](requirements-dev.txt).

## Installation

From the repository root:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements-dev.txt
```

On macOS or Linux:

```bash
source .venv/bin/activate
python -m pip install -r requirements-dev.txt
```

## Run the desktop game

```powershell
python main.py
```

## Build a Windows executable

Install the packaging tools:

```powershell
python -m pip install pyinstaller pillow
```

Build the application using the saved PyInstaller configuration:

```powershell
python -m PyInstaller Hnefatafl.spec
```

The executable is created at:

```text
dist/Hnefatafl/Hnefatafl.exe
```

## Run tests

```powershell
python -m pytest -v
```

## Run the browser version locally

From the repository root:

```powershell
python -m pygbag .
```

Open <http://localhost:8000> after the local server starts.

To build without starting the server:

```powershell
python -m pygbag --build .
```

The generated browser files are placed in `build/web/`.

## Deploy to GitHub Pages

The workflow in [`.github/workflows/deploy-pages.yml`](.github/workflows/deploy-pages.yml) builds and deploys the browser version whenever changes are pushed to `main`.

Set the repository’s Pages source to **GitHub Actions**, then push your changes:

```powershell
git add .
git commit -m "Update game"
git push origin main
```

