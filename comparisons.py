'''
This file will contain code for performing your comparisons. It should perform (or have a setting that lets us perform) ***ALL*** your comparisons when run.
We recommend adding the ability to run a subset of the comparisons for testing purposes (as illustrated below).

Comparisons:
  0 = Greedy vs Random (both games)
  1 = Minimax vs Greedy and MCTS vs Greedy (both games)
  2 = Minimax vs MCTS (both games)
  3 = Quarto starting with 0, 4, 8, or 12 random pieces on the board, then Minimax vs MCTS take over
      (tests if the early game is why one algorithm does better at Quarto)
Every game is saved as one line in results.csv
'''
import problems as prb
import algorithms as alg
import numpy as np

compsToRun = [0,1,2,3]
TIME_LIMIT = 0.5      # seconds per move for minimax and mcts

def makeAgent(name):
  if name == "Random":
    return alg.RandomAgent()
  if name == "Greedy":
    return alg.GreedyAgent()
  if name == "Minimax":
    return alg.MinimaxAgent(TIME_LIMIT)
  if name == "MCTS":
    return alg.MCTSAgent(TIME_LIMIT)

def makeGame(name):
  if name == "ConnectFour":
    return prb.ConnectFour()
  if name == "Quarto":
    return prb.Quarto()

def playGames(comp, gameName, nameA, nameB, numGames, opening=0):
  winsA=0
  winsB=0
  draws=0
  for i in range(numGames):
    if i%2==0:                                     # switch who goes first every game
      names = [nameA, nameB]
    else:
      names = [nameB, nameA]
    players = [makeAgent(names[0]), makeAgent(names[1])]
    problem = makeGame(gameName)
    m = 0
    while m < opening:                             # random moves before the agents take over (opening is always even
      moves = problem.getLegalMoves()              # so player 0 still moves next)
      problem.doMove(moves[np.random.randint(len(moves))])
      m += 1
      if problem.isTerminal():                     # the random moves ended the game so start over
        problem = makeGame(gameName)
        m = 0
    compGame = prb.Game(problem,players[0],players[1],False)
    outcome  = compGame.playGame()

    winner = "Draw"
    if outcome == 0 or outcome == 1:
      winner = names[outcome]
    if winner == nameA:
      winsA+=1
    if winner == nameB:
      winsB+=1
    if winner == "Draw":
      draws+=1

    depth = ""                                     # how hard minimax and mcts worked this game
    rollouts = ""
    for p in players:
      if str(p) == "Minimax Agent" and len(p.depths) > 0:
        depth = np.mean(p.depths)
      if str(p) == "MCTS Agent" and len(p.rollouts) > 0:
        rollouts = np.mean(p.rollouts)

    results = open("results.csv","a")              # save this game to the csv
    results.write(f"{comp},{gameName},{opening},{names[0]},{names[1]},{winner},{problem.ticks+1},{depth},{rollouts}\n")
    results.close()

  print(f"{gameName} ({opening} random opening moves): {nameA} Wins: {winsA}  {nameB} Wins: {winsB}  Draws: {draws}")

results = open("results.csv","w")                  # start a new csv with the column names
results.write("comparison,game,opening_moves,player0,player1,winner,moves,minimax_avg_depth,mcts_avg_rollouts\n")
results.close()

if 0 in compsToRun:
  print("Comparison 0: Greedy vs Random")
  playGames(0, "ConnectFour", "Greedy", "Random", 20)
  playGames(0, "Quarto", "Greedy", "Random", 20)

if 1 in compsToRun:
  print("Comparison 1: Minimax and MCTS vs Greedy")
  playGames(1, "ConnectFour", "Minimax", "Greedy", 10)
  playGames(1, "ConnectFour", "MCTS", "Greedy", 10)
  playGames(1, "Quarto", "Minimax", "Greedy", 10)
  playGames(1, "Quarto", "MCTS", "Greedy", 10)

if 2 in compsToRun:
  print("Comparison 2: Minimax vs MCTS")
  playGames(2, "ConnectFour", "Minimax", "MCTS", 20)
  playGames(2, "Quarto", "Minimax", "MCTS", 20)

if 3 in compsToRun:
  print("Comparison 3: Quarto with random opening moves, then Minimax vs MCTS")
  for opening in [0,4,8,12]:
    playGames(3, "Quarto", "Minimax", "MCTS", 10, opening)