## Minimax vs. MCTS Comparison

For this project, I compare Minimax and Monte Carlo Tree Search (MCTS) on Connect Four and Quarto.

## Files

- `problems.py` - This is where the code for the games is. I wrote Connect Four and Quarto, and Tic-Tac-Toe came from the project template.
- `algorithms.py` - This is where the agents (players) are defined: Random, Greedy (looks one move ahead), Minimax (alpha-beta pruning with a time limit per move), and MCTS (Monte Carlo tree search with a time limit per move).
- `demo.py` - This shows Minimax vs MCTS on Connect Four, MCTS vs Minimax on Quarto, and Greedy vs Random on both games.
- `comparisons.py` - This plays a lot of games to compare the agents and saves every game to `results.csv`. Change `compsToRun` at the top to only run some of the comparisons.

## Notes

- In Quarto, the first piece is picked at random to keep things simple.
- Minimax and MCTS both get 0.5 seconds per move, and the players switch who goes first every game.
- Comparison 3 starts Quarto games with 0, 4, 8, or 12 random pieces on the board before Minimax and MCTS take over, to test if the early game is what makes the difference.

## How to Run
- `conda activate evalenv`
- `python demo.py`
- `python comparisons.py`