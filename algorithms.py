'''
This file will contain implementations of each algorithm/agent type.
'''
import random

class RandomAgent:
  def __str__(self):
    return "Random Agent"
  def getMove(self, problem):
    moves = problem.getLegalMoves()
    return moves[random.randrange(len(moves))]

class GreedyAgent:
  # only looks one move ahead: takes a winning move if it has one,
  # otherwise picks the move the evaluation function likes best
  def __str__(self):
    return "Greedy Agent"
  def getMove(self, problem):
    me = (problem.ticks+1)%2                       # 0 if i am player 0, 1 if i am player 1
    moves = problem.getLegalMoves()
    bestMoves = []
    bestScore = -100
    for move in moves:
      newState = problem.getSuccessor(move, problem.state)
      if problem.isTerminal(newState):
        if problem.getWinner(newState)==me:
          return move                              # winning right away is always the best move
        score = 0                                  # draw
      else:
        score = problem.evalHeuristic(newState)
        if me==1:
          score = -score                           # the evaluation is from player 0's side so flip it for player 1
      if score > bestScore:
        bestScore = score
        bestMoves = [move]
      elif score == bestScore:
        bestMoves.append(move)                     # keep ties so we can pick one at random
    return bestMoves[random.randrange(len(bestMoves))]
