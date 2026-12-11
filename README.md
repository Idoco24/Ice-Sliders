# Ice Sliders

Ice Sliders is a Python implementation of a two-player board game for exploring game-search algorithms. Players move orthogonally across an ice board, sliding until they reach the board edge or an occupied square. The last player able to make a move wins.

This project compares minimax, alpha-beta pruning, and depth-limited alpha-beta agents, with configurable boards and heuristic evaluation.

## Features

- NumPy-based rectangular game boards
- Orthogonal sliding movement
- Terminal-state and legal-move detection
- Player agents for separate search strategies
- Plain minimax search
- Alpha-beta-pruned minimax search
- Depth-limited alpha-beta search
- Base and advanced heuristic evaluations
- Unit tests covering movement, terminal states, heuristics, and search behavior

## Requirements

- Python 3.14 or newer
- NumPy 2.5.5 or newer
- [uv](https://docs.astral.sh/uv/) for the recommended setup and commands

## Installation

Clone the repository and install the project from the project directory:

```powershell
git clone <repository-url>
cd iceSliders
uv sync
```

If you already have the repository on disk, only `uv sync` is needed.

## Running a Game Demo

The demo is currently configured in [game_engine.py](src/icesliders/game_engine.py).

```powershell
uv run python src\icesliders\game_engine.py
```

By default, the script runs the minimax matchup on a 5 x 5 board. The file also contains ready-to-enable modes for:

- Alpha-beta pruning on a 6 x 6 board
- Base heuristic evaluation on an 8 x 8 board
- Advanced heuristic evaluation on a 10 x 10 board

To switch modes, uncomment the desired call at the bottom of [game_engine.py](src/icesliders/game_engine.py) and comment out `play_with_minimax()`.

You can also invoke the package entrypoint:

```powershell
uv run icesliders
```

At present, this command prints the package placeholder message.

## How the Game Works

The board contains:

- `0` for an empty square
- `1` for Player 1's occupied squares
- `2` for Player 2's occupied squares

On each turn, the current player slides in one of four orthogonal directions. Movement stops immediately before:

- A board edge
- The opponent
- Previously occupied ice

The turn then passes to the other player. A player loses when no orthogonal move is available.

## Search Strategies

| Module | Strategy |
| --- | --- |
| `minimax_iceSliders.py` | Exhaustive minimax search |
| `alpha_beta_iceSliders.py` | Minimax with alpha-beta pruning |
| `heuristic_alpha_beta_iceSliders.py` | Depth-limited alpha-beta search with a supplied heuristic |
| `heuristics.py` | Base mobility and advanced position evaluation |

The base heuristic compares the number of legal destinations available to each player from Player 1's perspective. The advanced heuristic adds landing exits and connected free-board area to the mobility comparison.

Terminal wins and losses are assigned scores of `+1000` and `-1000`. Agent options are configurable in [game_engine.py](src/icesliders/game_engine.py).

## Running Tests

Run the complete unit test suite with:

```powershell
uv run python -m unittest discover -s test -v
```

The suite verifies board movement, slide stopping rules, terminal states, heuristic behavior, minimax correctness, alpha-beta equivalence, search depth cutoffs, and complete games.

## Project Structure

```text
.
|-- src/
|   `-- icesliders/
|       |-- __init__.py
|       |-- alpha_beta_iceSliders.py
|       |-- game_engine.py
|       |-- game_state.py
|       |-- heuristic_alpha_beta_iceSliders.py
|       |-- heuristics.py
|       |-- minimax_iceSliders.py
|       `-- player_agent.py
|-- test/
|   |-- test_board_and_heuristics.py
|   `-- test_search.py
|-- pyproject.toml
`-- uv.lock
```