'''
This file will contain implementations of each algorithm/agent type.
'''
import random
import math
import time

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
  def __init__(self, timeLimit=0.5):
    self.timeLimit = timeLimit                     # seconds per move
    self.depths = []                               # how deep it got each move (for comparisons)
  def __str__(self):
    return "Minimax Agent"
  def minimax(self, problem, state, depth, alpha, beta, isMax):
    if time.time() - self.startTime > self.timeLimit:
      self.outOfTime = True                        # stop searching, this depth doesn't count
      return 0
    if problem.isTerminal(state):
      return problem.evalTerminal(state)           # 1 = player 0 won, -1 = player 1 won, 0 = draw
    if depth==0:
      self.cutOff = True                           # the search stopped before the end of the game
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
  def search(self, problem, depth):               # tries every move and searches depth moves ahead
    me = (problem.ticks+1)%2                       # 0 if i am player 0, 1 if i am player 1
    bestMove = None
    if me==0:
      bestScore = -math.inf
    else:
      bestScore = math.inf
    for move in problem.getLegalMoves():
      newState = problem.getSuccessor(move, problem.state)
      if me==0:
        val = self.minimax(problem, newState, depth-1, -math.inf, math.inf, False)
        if val > bestScore:
          bestScore = val
          bestMove = move
      else:
        val = self.minimax(problem, newState, depth-1, -math.inf, math.inf, True)
        if val < bestScore:
          bestScore = val
          bestMove = move
    return bestMove
  def getMove(self, problem):
    # search 1 move ahead, then 2, then 3... until time runs out
    # then use the move from the deepest search that finished
    self.startTime = time.time()
    self.outOfTime = False
    moves = problem.getLegalMoves()
    bestMove = moves[random.randrange(len(moves))]   # just in case not even 1 move ahead finishes
    depth = 1
    while True:
      self.cutOff = False
      move = self.search(problem, depth)
      if self.outOfTime:
        break
      bestMove = move
      depth += 1
      if self.cutOff == False:                     # it already looked all the way to the end of the game
        break
    self.depths.append(depth-1)
    return bestMove
  
class Node:                                        # one spot in the mcts tree
  def __init__(self, state, parent, move, player):
    self.state = state
    self.parent = parent
    self.move = move                               # the move that got us here
    self.player = player                           # the player who made that move
    self.children = []
    self.untried = []                              # moves that don't have a child yet
    self.visits = 0
    self.wins = 0

class MCTSAgent:
  # plays lots of random games to the end and picks the move that did the best.
  # each round: 1. selection  2. expansion  3. simulation (random game)  4. backpropagation
  def __init__(self, timeLimit=0.5):
    self.timeLimit = timeLimit                     # seconds per move
    self.rollouts = []                             # how many random games it played each move (for comparisons)
  def __str__(self):
    return "MCTS Agent"
  def getMove(self, problem):
    startTime = time.time()
    me = (problem.ticks+1)%2                       # 0 if i am player 0, 1 if i am player 1
    root = Node(problem.state, None, None, abs(me-1))
    root.untried = problem.getLegalMoves()
    count = 0
    while time.time() - startTime < self.timeLimit:
      node = root

      # 1. go down the tree picking the child with the best UCB1 score
      while len(node.untried)==0 and len(node.children)>0:
        bestChild = node.children[0]
        bestUCB = -1
        for child in node.children:
          ucb = child.wins/child.visits + math.sqrt(2)*math.sqrt(math.log(node.visits)/child.visits)
          if ucb > bestUCB:
            bestUCB = ucb
            bestChild = child
        node = bestChild

      # 2. add one new child for a move we haven't tried yet
      if len(node.untried)>0:
        move = node.untried.pop(random.randrange(len(node.untried)))
        newState = problem.getSuccessor(move, node.state)
        child = Node(newState, node, move, abs(node.player-1))
        if problem.isTerminal(newState)==False:
          child.untried = problem.getLegalMoves(newState)
        node.children.append(child)
        node = child

      # 3. play random moves until the game ends
      state = node.state
      while problem.isTerminal(state)==False:
        moves = problem.getLegalMoves(state)
        state = problem.getSuccessor(moves[random.randrange(len(moves))], state)
      winner = problem.getWinner(state)

      # 4. go back up and update wins and visits
      while node != None:
        node.visits += 1
        if winner==node.player:
          node.wins += 1
        if winner==-1:
          node.wins += 0.5                         # a draw counts as half a win
        node = node.parent
      count += 1

    self.rollouts.append(count)
    bestChild = root.children[0]                   # pick the move that was tried the most
    for child in root.children:
      if child.visits > bestChild.visits:
        bestChild = child
    return bestChild.move