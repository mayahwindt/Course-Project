import problems as prb
import algorithms as alg

'''
This file will contain the code needed to run a demonstration of your project. 

For the progress report, it should contain code that shows a brief demonstration of random agents attempting to solve each problem. 

For the final report, it should contain code that shows a brief demonstration of each algorithm attempting to solve each problem. 

In both cases, to make sure we can grade these all in time, please ensure that each demonstration is just long enough to show some
meaningful behavior. If your problem is chess playing, for example, you might show 5 moves from each player, where one player uses one 
algorithm and one player uses another. If your problem is snake, you might show game long enough for the player to eat two apples or die
(whichever comes first).
'''

print("Connect Four: Minimax (red) vs MCTS (yellow)")
demoGame = prb.Game(prb.ConnectFour(),alg.MinimaxAgent(0.5),alg.MCTSAgent(0.5))   # connect four demo
demoGame.playGame()

print("Quarto: MCTS vs Minimax")
demoGame = prb.Game(prb.Quarto(),alg.MCTSAgent(0.5),alg.MinimaxAgent(0.5))        # quarto demo
demoGame.playGame()

print("Connect Four: Greedy (red) vs Random (yellow)")
demoGame = prb.Game(prb.ConnectFour(),alg.GreedyAgent(),alg.RandomAgent())        # baseline demo
demoGame.playGame()

print("Quarto: Greedy vs Random")
demoGame = prb.Game(prb.Quarto(),alg.GreedyAgent(),alg.RandomAgent())             # baseline demo
demoGame.playGame()

