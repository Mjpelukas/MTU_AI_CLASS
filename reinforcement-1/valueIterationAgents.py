# valueIterationAgents.py
# -----------------------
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


# valueIterationAgents.py
# -----------------------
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


import mdp, util

from learningAgents import ValueEstimationAgent
import collections

class ValueIterationAgent(ValueEstimationAgent):
    """
        * Please read learningAgents.py before reading this.*

        A ValueIterationAgent takes a Markov decision process
        (see mdp.py) on initialization and runs value iteration
        for a given number of iterations using the supplied
        discount factor.
    """
    def __init__(self, mdp, discount = 0.9, iterations = 100):
        """
          Your value iteration agent should take an mdp on
          construction, run the indicated number of iterations
          and then act according to the resulting policy.

          Some useful mdp methods you will use:
              mdp.getStates()
              mdp.getPossibleActions(state)
              mdp.getTransitionStatesAndProbs(state, action)
              mdp.getReward(state, action, nextState)
              mdp.isTerminal(state)
        """
        self.mdp = mdp
        self.discount = discount
        self.iterations = iterations
        self.values = util.Counter() # A Counter is a dict with default 0
        self.runValueIteration()

    # *********************
    #    Question 1
    # *********************
    def runValueIteration(self):
        # Write value iteration code here
        """ 
        Question 1: runValueIteration method 
        """
        "*** YOUR CODE HERE ***"

        #Iterations for depth k
        for i in range(self.iterations):
            newValues = self.values.copy()
            #new q values for each possible successor state
            for possibleSucc in self.mdp.getStates():
                #use this beacuse " with argMax: the actual argmax you want may be a key not in the counter!"
                qVals = []
                qVals.append(float('-inf')) #add most minimum value possible
                terminalState = self.mdp.isTerminal(possibleSucc)
                #if not terminal
                if not terminalState: 
                #get the legal actions
                    legalActions = self.mdp.getPossibleActions(possibleSucc)
                    for possibleAction in legalActions:
                        #add to qval list
                        qVals.append(self.getQValue(possibleSucc, possibleAction))
                    #update self values to largest possible q value
                    newValues[possibleSucc] = max(qVals)
                #if terminal state
                else:
                    #set value to zero
                    newValues[possibleSucc] = 0
            #update the values
            self.values = newValues

    def getValue(self, state):
        """
          Return the value of the state (computed in __init__).
        """
        return self.values[state]

    # *********************
    #    Question 1
    # *********************
    def computeQValueFromValues(self, state, action):
        """
        Question 1 

          Compute the Q-value of action in state from the
          value function stored in self.values.
        """
        "*** YOUR CODE HERE ***"
        #Does the value iteration based on the formula on the canvas page
        transStatesAndProbs = self.mdp.getTransitionStatesAndProbs(state, action)
        contributions = []
        
        for nextState, prob in transStatesAndProbs:
             reward = self.mdp.getReward(state, action, nextState)
             #discount times value
             gammaVal = self.discount * self.values[nextState]
             #add to values list with simplified bellman
             contributions.append(prob * (reward + gammaVal))
        #return the qval
        return sum(contributions)

    # *********************
    #    Question 1 
    # *********************
    def computeActionFromValues(self, state):
        """
        Question 1 

          The policy is the best action in the given state
          according to the values currently stored in self.values.

          You may break ties any way you see fit.  Note that if
          there are no legal actions, which is the case at the
          terminal state, you should return None.
        """
        "*** YOUR CODE HERE ***"
        #util.raiseNotDefined()
        legalActions = self.mdp.getPossibleActions(state)
        #if nothing legal return none
        if len(legalActions) == 0:
            return None
        #initialize empty array
        actionAndQvals = [] 
        #for possible actions
        for possibleAction in legalActions:
             qVal = self.getQValue(state, possibleAction)
             #add tuple to list
             actionAndQvals.append((possibleAction, qVal))
        #compare using second iterable of the tuple then returns the action
        bestAction = max(actionAndQvals, key = lambda tuplePos: tuplePos[1])[0]
        #return best action
        return bestAction

    def getPolicy(self, state):
        return self.computeActionFromValues(state)

    def getAction(self, state):
        "Returns the policy at the state (no exploration)."
        return self.computeActionFromValues(state)

    def getQValue(self, state, action):
        return self.computeQValueFromValues(state, action)

class AsynchronousValueIterationAgent(ValueIterationAgent):
    """
        * Please read learningAgents.py before reading this.*

        An AsynchronousValueIterationAgent takes a Markov decision process
        (see mdp.py) on initialization and runs cyclic value iteration
        for a given number of iterations using the supplied
        discount factor.
    """
    def __init__(self, mdp, discount = 0.9, iterations = 1000):
        """
          Your cyclic value iteration agent should take an mdp on
          construction, run the indicated number of iterations,
          and then act according to the resulting policy. Each iteration
          updates the value of only one state, which cycles through
          the states list. If the chosen state is terminal, nothing
          happens in that iteration.

          Some useful mdp methods you will use:
              mdp.getStates()
              mdp.getPossibleActions(state)
              mdp.getTransitionStatesAndProbs(state, action)
              mdp.getReward(state)
              mdp.isTerminal(state)
        """
        ValueIterationAgent.__init__(self, mdp, discount, iterations)

    # *********************
    #    Question 4
    # *********************
    def runValueIteration(self):
        """
        Question 4
        """
        "*** YOUR CODE HERE ***"
        #get states
        states = self.mdp.getStates()
        #get number of states
        numOfStates = len(states)
        
        #go through the iterations
        for iteration in range(self.iterations):
            #sets state to update given current cycle
            stateIndex = iteration % numOfStates
            iterationState = states[stateIndex]
            #check if state terminal
            isStateTerminal = self.mdp.isTerminal(iterationState)
            #only do somehting if state isnt terminal
            if not isStateTerminal:
                #calculate action given all of the direction info
                iterationAction = self.getAction(iterationState)
                #get qval based on action taken this iteration
                iterationQVal = self.getQValue(iterationState, iterationAction)
                #update value of that state for this iterations
                self.values[iterationState] = iterationQVal


class PrioritizedSweepingValueIterationAgent(AsynchronousValueIterationAgent):
    """
        * Please read learningAgents.py before reading this.*

        A PrioritizedSweepingValueIterationAgent takes a Markov decision process
        (see mdp.py) on initialization and runs prioritized sweeping value iteration
        for a given number of iterations using the supplied parameters.
    """
    def __init__(self, mdp, discount = 0.9, iterations = 100, theta = 1e-5):
        """
          Your prioritized sweeping value iteration agent should take an mdp on
          construction, run the indicated number of iterations,
          and then act according to the resulting policy.
        """
        self.theta = theta
        ValueIterationAgent.__init__(self, mdp, discount, iterations)

    # *********************
    #    Question 5 
    # *********************
    def runValueIteration(self):
        """
        Question 5 - Extra Credit
        """
        "*** YOUR CODE HERE ***"
        #go through sstates
        
        states = self.mdp.getStates()
        #!Compute predecessors of all states
        predecessors = {}
        for s in states:
            statePredSet = set()
            #continue if the state is not terminal
            if not self.mdp.isTerminal(s):
                for pred in states:
                    #checks and does nothing predecessor if terminal
                    if not self.mdp.isTerminal(pred):
                        #for possibleAction in legal actions
                        for possibleAction in self.mdp.getPossibleActions(pred):
                            #get transition states and probs (to check if they are preds
                            transStatesAndProbs = self.mdp.getTransitionStatesAndProbs(pred, possibleAction)
                            #goes through all transStateAndProbs to check if hey are predecessors to s
                            for transState, prob in transStatesAndProbs:
                                if (transState == s) and (prob > 0):
                                    statePredSet.add(pred)
            predecessors[s] = statePredSet 
            
            
        #use prio queue now
        prioQueue = util.PriorityQueue()
        for s in states:
            isStateTerminal = self.mdp.isTerminal(s)
            #only runs if not terminal
            if not isStateTerminal:
                curStateVal = self.values[s]
                #look through all possible actions for qvals
                possibleQvals = [self.getQValue(s, possibleAction) for possibleAction in self.mdp.getPossibleActions(s)]
                #take the max of that
                highestQval = max(possibleQvals) 
                diff = abs(curStateVal - highestQval)
                #!Push s into the priority queue with priority -diff 
                prioQueue.push(s, -diff)

        #!For iteration in 0, 1, 2, ..., self.iterations-1 do
        for iteration in range(self.iterations):
            #If the priority queue is empty, then terminate.
            if prioQueue.isEmpty():
                return
            #!Pop a state s off the priority queue.
            s = prioQueue.pop()
            #!Update the value of s (if it is not a terminal state) in self.values
            #look through all possible actions for qvals
            possibleQvals = [self.getQValue(s, possibleAction) for possibleAction in self.mdp.getPossibleActions(s)]
            #take the max of that
            highestQval = max(possibleQvals) 
            self.values[s] = highestQval
            
            #!For each predecessor p of s, do
            for p in predecessors[s]:
                #get te diff
                curStateVal = self.values[p]
                #look through all possible actions for qvals
                possibleQvals = [self.getQValue(p, possibleAction) for possibleAction in self.mdp.getPossibleActions(p)]
                #take the max of that
                highestQval = max(possibleQvals) 
                diff = abs(curStateVal - highestQval)
                if diff > self.theta:
                    #!push p into the priority queue with priority -diff
                    prioQueue.update(p, -diff)#uses the util.PriorityQueue.update() function like suggested on canvas