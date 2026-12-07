'''
This file will contain implementations of each algorithm/agent type.
'''
import random
import math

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
  
class MinimaxAgent:
  # looks a few moves ahead for both players, assuming both play their best.
  # player 0 wants the highest score, player 1 wants the lowest.
  # alpha-beta pruning skips moves that can't change the answer.
  def __init__(self, depth=3):
    self.depth = depth
  def __str__(self):
    return "Minimax Agent"
  def minimax(self, problem, state, depth, alpha, beta, isMax):
    if problem.isTerminal(state):
      return problem.evalTerminal(state)           # 1 = player 0 won, -1 = player 1 won, 0 = draw
    if depth==0:
      return problem.evalHeuristic(state)          # can't look any further so guess
    if isMax:                                      # player 0's turn
      best = -math.inf
      for move in problem.getLegalMoves(state):
        val = self.minimax(problem, problem.getSuccessor(move, state), depth-1, alpha, beta, False)
        best = max(best, val)
        alpha = max(alpha, best)
        if alpha >= beta:                          # player 1 would never let this happen so stop looking
          break
      return best
    else:                                          # player 1's turn
      best = math.inf
      for move in problem.getLegalMoves(state):
        val = self.minimax(problem, problem.getSuccessor(move, state), depth-1, alpha, beta, True)
        best = min(best, val)
        beta = min(beta, best)
        if alpha >= beta:                          # player 0 would never let this happen so stop looking
          break
      return best
  def getMove(self, problem):
    me = (problem.ticks+1)%2                       # 0 if i am player 0, 1 if i am player 1
    bestMove = None
    if me==0:
      bestScore = -math.inf
    else:
      bestScore = math.inf
    for move in problem.getLegalMoves():
      newState = problem.getSuccessor(move, problem.state)
      if me==0:
        val = self.minimax(problem, newState, self.depth-1, -math.inf, math.inf, False)
        if val > bestScore:
          bestScore = val
          bestMove = move
      else:
        val = self.minimax(problem, newState, self.depth-1, -math.inf, math.inf, True)
        if val < bestScore:
          bestScore = val
          bestMove = move
    return bestMove
