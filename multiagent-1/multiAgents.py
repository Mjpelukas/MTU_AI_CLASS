# multiAgents.py
# --------------
# Licensing Information:  You are free to use or extend these projects for
# educational purposes provided that (1) you do not distribute or publish
# solutions, (2) you retain this notice, and (3) you provide clear
# attribution to UC Berkeley, including a link to http://ai.berkeley.edu.
# 
# Attribution Information: The Pacman AI projects were developed at UC Berkeley.
# The core projects and autograders were primarily created by John DeNero
# (denero@cs.berkeley.edu) and Dan Klein (klein@cs.berkeley.edu).
# Student side autograding was added by Brad Miller, Nick Hay, and
# Pieter Abbeel (pabbeel@cs.berkeley.edu).


from util import manhattanDistance
from game import Directions
import random, util

from game import Agent

#from searchAgents import mazeDistance
class ReflexAgent(Agent):
    """
    A reflex agent chooses an action at each choice point by examining
    its alternatives via a state evaluation function.

    The code below is provided as a guide.  You are welcome to change
    it in any way you see fit, so long as you don't touch our method
    headers.
    """


    def getAction(self, gameState):
        """
        You do not need to change this method, but you're welcome to.

        getAction chooses among the best options according to the evaluation function.

        Just like in the previous project, getAction takes a GameState and returns
        some Directions.X for some X in the set {NORTH, SOUTH, WEST, EAST, STOP}
        """
        # Collect legal moves and successor states
        legalMoves = gameState.getLegalActions()

        # Choose one of the best actions
        scores = [self.evaluationFunction(gameState, action) for action in legalMoves]
        bestScore = max(scores)
        bestIndices = [index for index in range(len(scores)) if scores[index] == bestScore]
        chosenIndex = random.choice(bestIndices) # Pick randomly among the best

        "Add more of your code here if you want to"

        return legalMoves[chosenIndex]

    def evaluationFunction(self, currentGameState, action):
        """
        Design a better evaluation function here.

        The evaluation function takes in the current and proposed successor
        GameStates (pacman.py) and returns a number, where higher numbers are better.

        The code below extracts some useful information from the state, like the
        remaining food (newFood) and Pacman position after moving (newPos).
        newScaredTimes holds the number of moves that each ghost will remain
        scared because of Pacman having eaten a power pellet.

        Print out these variables to see what you're getting, then combine them
        to create a masterful evaluation function.
        """
        # Useful information you can extract from a GameState (pacman.py)
        successorGameState = currentGameState.generatePacmanSuccessor(action)
        newPos = successorGameState.getPacmanPosition()
        newFood = successorGameState.getFood()
        newGhostStates = successorGameState.getGhostStates()
        newScaredTimes = [ghostState.scaredTimer for ghostState in newGhostStates]

        "*** YOUR CODE HERE ***"
        foodList = newFood.asList() #make into list
        nearestFoodDistance = float('inf') #!!LARGE VALUE MIGHT NEED TO INCREASE
        #fill in actual food distance
        for food in foodList: 
            nearestFoodDistance = min(nearestFoodDistance, manhattanDistance(newPos, food))
        #set to zero via falsy if no food exists
        if not foodList:
            nearestFoodDistance = 0
        #do ghosts now
        nearestGhostDistance = float('inf') #!!LARGE VALUE MIGHT NEED TO INCREASE
        #fill out the actual ghost distnace
        for ghostState in newGhostStates:
            if ghostState.scaredTimer == 0: #if not scared
                nearestGhostDistance = min(nearestGhostDistance, manhattanDistance(newPos, ghostState.getPosition()))
        #define some penalties changing values until it good
        foodDistancePenalty = nearestFoodDistance / 2
        ghostDistancePenalty = 5 / (nearestGhostDistance +1)
        # returns successor score minus penalty
        return successorGameState.getScore() - foodDistancePenalty - ghostDistancePenalty

def scoreEvaluationFunction(currentGameState):
    """
    This default evaluation function just returns the score of the state.
    The score is the same one displayed in the Pacman GUI.

    This evaluation function is meant for use with adversarial search agents
    (not reflex agents).
    """
    return currentGameState.getScore()

class MultiAgentSearchAgent(Agent):
    """
    This class provides some common elements to all of your
    multi-agent searchers.  Any methods defined here will be available
    to the MinimaxPacmanAgent, AlphaBetaPacmanAgent & ExpectimaxPacmanAgent.

    You *do not* need to make any changes here, but you can if you want to
    add functionality to all your adversarial search agents.  Please do not
    remove anything, however.

    Note: this is an abstract class: one that should not be instantiated.  It's
    only partially specified, and designed to be extended.  Agent (game.py)
    is another abstract class.
    """

    def __init__(self, evalFn = 'scoreEvaluationFunction', depth = '2'):
        self.index = 0 # Pacman is always agent index 0
        self.evaluationFunction = util.lookup(evalFn, globals())
        self.depth = int(depth)

class MinimaxAgent(MultiAgentSearchAgent):
    """
    Your minimax agent (question 2)
    """

    def getAction(self, gameState):
        """
        Returns the minimax action from the current gameState using self.depth
        and self.evaluationFunction.

        Here are some method calls that might be useful when implementing minimax.

        gameState.getLegalActions(agentIndex):
        Returns a list of legal actions for an agent
        agentIndex=0 means Pacman, ghosts are >= 1

        gameState.generateSuccessor(agentIndex, action):
        Returns the successor game state after an agent takes an action

        gameState.getNumAgents():
        Returns the total number of agents in the game

        gameState.isWin():
        Returns whether or not the game state is a winning state

        gameState.isLose():
        Returns whether or not the game state is a losing state
        """
        "*** YOUR CODE HERE ***"

        return self.minimaxAlgorithm(gameState, self.depth, 0)[0] #only grabs minimax action
        
    #recurvsive minimax algorithm
    def minimaxAlgorithm(self, gameState, depth, agentIndex):
    #if nothing can be done stop
        minimaxAction = Directions.STOP 
        if depth == 0 or gameState.isWin() or gameState.isLose():
            minimaxAction, minimaxScore = Directions.STOP, self.evaluationFunction(gameState) #tell to stop and return current evaluation
        elif agentIndex == 0 :            #if pacman
            minimaxAction, minimaxScore = self.maximizing(gameState, depth, agentIndex) #maximize
        else: #ghost
            minimaxScore = self.minimizing(gameState, depth, agentIndex) #minimize
        return minimaxAction, minimaxScore
    
    #does the pacman moves
    def maximizing(self, gameState, depth, agentIndex):
        availActions = gameState.getLegalActions(agentIndex) #get the available actions for agent
        maxAction = Directions.STOP
        maxScore = -(10 ** 10) #negative 10 billion
        #find the action now
        for actionChoice in availActions:
            successorGameState = gameState.generateSuccessor(agentIndex, actionChoice) #generate successor based on the chosen action
            successorScore = self.minimaxAlgorithm(successorGameState, depth, agentIndex + 1)[1] #gets the minimax score based on successor
            if maxScore < successorScore: # if max less than the successor
                maxAction, maxScore = actionChoice, successorScore
        return maxAction, maxScore
    
    #does the ghost stuff
    def minimizing(self, gameState, depth, agentIndex):
        availActions = gameState.getLegalActions(agentIndex) #get the available actions for agent
        successorDepth, successorAgentIndex = depth, agentIndex + 1 #default vals
        if agentIndex == gameState.getNumAgents() - 1: #on last ghost
            successorDepth, successorAgentIndex = depth -1 , 0 #changes depth and goes to pacman
        #set placeholder returns
        minScore = 10 ** 10 # 10 billion
        #find the action now
        for actionChoice in availActions:
            successorGameState = gameState.generateSuccessor(agentIndex, actionChoice) #generate successor based on the chosen action
            successorScore = self.minimaxAlgorithm(successorGameState, successorDepth, successorAgentIndex)[1] #gets the minimax score based on successor
            if minScore > successorScore: # if min more than the successor
                minScore = successorScore
        return minScore


class AlphaBetaAgent(MultiAgentSearchAgent):
    """
    Your minimax agent with alpha-beta pruning (question 3)
    """

    def getAction(self, gameState):
        """
        Returns the minimax action using self.depth and self.evaluationFunction
        """
        "*** YOUR CODE HERE ***"
        return self.alphabetaAlgorithm(gameState, self.depth, 0, -(float('inf')), (float('inf')))[0]
    
        #recurvsive minimax algorithm
    def alphabetaAlgorithm(self, gameState, depth, agentIndex, alpha, beta):
    #if nothing can be done stop
        alphabetaAction = Directions.STOP #default
        if depth == 0 or gameState.isWin() or gameState.isLose():
            alphabetaAction, alphabetaScore = Directions.STOP, self.evaluationFunction(gameState) #tell to stop and return current evaluation
        #if we are looking at pacman
        elif agentIndex == 0 :            
            alphabetaAction, alphabetaScore = self.alphaHelper(gameState, depth, agentIndex, alpha, beta) #maximize
        else: #ghost
            alphabetaScore= self.betaHelper(gameState, depth, agentIndex, alpha, beta) #minimize
        return alphabetaAction, alphabetaScore
    
    #does the pacman moves
    def alphaHelper(self, gameState, depth, agentIndex, alpha, beta):
        availActions = gameState.getLegalActions(agentIndex) #get the available actions for agent
        maxAction = Directions.STOP
        maxScore = -(10 ** 10) #negative 10 billion
        #find the action now
        for actionChoice in availActions:
            successorGameState = gameState.generateSuccessor(agentIndex, actionChoice) #generate successor based on the chosen action
            successorScore = self.alphabetaAlgorithm(successorGameState, depth, agentIndex + 1, alpha, beta)[1] #gets the minimax score based on successor
            if maxScore < successorScore: # if max less than the successor
                maxAction, maxScore = actionChoice, successorScore
            #actual changes from minimax here
            if maxScore > beta:
                return maxAction, maxScore
            alpha = max(alpha, maxScore)
        return maxAction, maxScore
    
    #does the ghost stuff
    def betaHelper(self, gameState, depth, agentIndex, alpha, beta):
        availActions = gameState.getLegalActions(agentIndex) #get the available actions for agent
        successorDepth, successorAgentIndex = depth, agentIndex + 1 #default vals
        if agentIndex == gameState.getNumAgents() - 1: #on last ghost
            successorDepth, successorAgentIndex = depth -1 , 0 #changes depth and goes to pacman
        #set placeholder returns
        minScore = 10 ** 10 # 10 billion
        #find the action now
        for actionChoice in availActions:
            successorGameState = gameState.generateSuccessor(agentIndex, actionChoice) #generate successor based on the chosen action
            successorScore = self.alphabetaAlgorithm(successorGameState, successorDepth, successorAgentIndex, alpha, beta)[1] #gets the minimax score based on successor
            if minScore > successorScore: # if min more than the successor
                minScore = successorScore
            #actual changes from minimax here
            if minScore < alpha:
                return minScore
            beta = min(beta, minScore)
        return minScore

class ExpectimaxAgent(MultiAgentSearchAgent):
    """
      Your expectimax agent (question 4)
    """

    def getAction(self, gameState):
        """
        Returns the expectimax action using self.depth and self.evaluationFunction

        All ghosts should be modeled as choosing uniformly at random from their
        legal moves.
        """
        "*** YOUR CODE HERE ***"
        return self.expectimaxAlgorithm(gameState, self.depth, 0)[0]
    # recursive expectimax
    def expectimaxAlgorithm(self, gameState, depth, agentIndex):
    #if nothing can be done stop
        expectimaxAction = Directions.STOP #default
        if depth == 0 or gameState.isWin() or gameState.isLose():
            expectimaxAction, expectimaxScore = Directions.STOP, self.evaluationFunction(gameState) #tell to stop and return current evaluation
        #does the stuff for pacman
        elif agentIndex == 0 :
            expectimaxAction, expectimaxScore = self.maximizing(gameState, depth, agentIndex) #maximize
        else: #ghost
            expectimaxScore = self.expectiRandom(gameState, depth, agentIndex) #minimize
        return expectimaxAction, expectimaxScore
    
    #does the pacman moves
    def maximizing(self, gameState, depth, agentIndex):
        availActions = gameState.getLegalActions(agentIndex) #get the available actions for agent
        maxAction = Directions.STOP
        maxScore = -(10 ** 10) #negative 10 billion
        #find the action now
        for actionChoice in availActions:
            successorGameState = gameState.generateSuccessor(agentIndex, actionChoice) #generate successor based on the chosen action
            successorScore = self.expectimaxAlgorithm(successorGameState, depth, agentIndex + 1)[1] #gets the minimax score based on successor
            if maxScore < successorScore: # if max less than the successor
                maxAction, maxScore = actionChoice, successorScore
        return maxAction, maxScore
    #random for the ghosts
    def expectiRandom(self, gameState, depth, agentIndex):
        availActions = gameState.getLegalActions(agentIndex) #get the available actions for agent
        successorDepth, successorAgentIndex = depth, agentIndex + 1 #default vals
        if agentIndex == gameState.getNumAgents() - 1: #on last ghost
            successorDepth, successorAgentIndex = depth -1 , 0 #changes depth and goes to pacman
        #set placeholder returns
        unirandAction = Directions.STOP
        unirandScore = 0 # set to zero 
        #find the action now
        for actionChoice in availActions:
            successorGameState = gameState.generateSuccessor(agentIndex, actionChoice) #generate successor based on the chosen action
            #add up the total assuming they could make any move at random
            unirandScore += self.expectimaxAlgorithm(successorGameState, successorDepth, successorAgentIndex)[1] #gets the minimax score based on successor
        return unirandScore / len(availActions)

def betterEvaluationFunction(currentGameState):
    """
    Your extreme ghost-hunting, pellet-nabbing, food-gobbling, unstoppable
    evaluation function (question 5).

    DESCRIPTION: I simply used mahattan distance to look at the distance between the ghosts and the food pellets. I tried to have it go after the ghosts
    if they were scared whenever possile. But other than that it is pretty much the reflex agent
    """
    "*** YOUR CODE HERE ***"
    #same info from reflex agent
    pacPos = currentGameState.getPacmanPosition()
    foodState = currentGameState.getFood()
    foodList = foodState.asList()
    ghostStates = currentGameState.getGhostStates()
    scaredTimes = [ghostState.scaredTimer for ghostState in ghostStates]
    #set default food distance to infinity
    nearestFoodDistance = float('inf')
    for food in foodList: 
        nearestFoodDistance = min(nearestFoodDistance, manhattanDistance(pacPos, food))
        #set to zero via falsy if no food exists
    if not foodList:
        nearestFoodDistance = 0
    #do ghosts now
    nearestGhostDistance = float('inf') #!!LARGE VALUE MIGHT NEED TO INCREASE
    nearestEatableGhost = float('inf')
    #fill out the actual ghost distnace
    for ghost in ghostStates:
        if ghost.scaredTimer == 0: #if not scared
            nearestGhostDistance = min(nearestGhostDistance, manhattanDistance(pacPos, ghost.getPosition()))
        elif ghost.scaredTimer > manhattanDistance(pacPos, ghost.getPosition()):
            nearestEatableGhost = min(nearestEatableGhost, manhattanDistance(pacPos, ghost.getPosition()))
            nearestGhostDistance = -5

    foodDistancePenalty = nearestFoodDistance / 2
    ghostDistancePenalty = 6 / (nearestGhostDistance +1)
    ghostEatingBonus = 10 / (nearestEatableGhost + 1)
    # returns successor score minus penalty
    return currentGameState.getScore() - foodDistancePenalty - ghostDistancePenalty + ghostEatingBonus 
# Abbreviation
better = betterEvaluationFunction
