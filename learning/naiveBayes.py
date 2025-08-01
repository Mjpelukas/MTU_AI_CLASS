# naiveBayes.py
# -------------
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


import util
import classificationMethod
import math

class NaiveBayesClassifier(classificationMethod.ClassificationMethod):
    """
    See the project description for the specifications of the Naive Bayes classifier.

    Note that the variable 'datum' in this code refers to a counter of features
    (not to a raw samples.Datum).
    """
    def __init__(self, legalLabels):
        self.legalLabels = legalLabels
        self.type = "naivebayes"
        self.k = 1 # this is the smoothing parameter, ** use it in your train method **
        self.automaticTuning = False # Look at this flag to decide whether to choose k automatically ** use this in your train method **

    def setSmoothing(self, k):
        """
        This is used by the main method to change the smoothing parameter before training.
        Do not modify this method.
        """
        self.k = k

    def train(self, trainingData, trainingLabels, validationData, validationLabels):
        """
        Outside shell to call your method. Do not modify this method.
        """

        # might be useful in your code later...
        # this is a list of all features in the training set.
        self.features = list(set([ f for datum in trainingData for f in datum.keys() ]))

        if (self.automaticTuning):
            kgrid = [0.001, 0.01, 0.05, 0.1, 0.5, 1, 5, 10, 20, 50]
        else:
            kgrid = [self.k]

        self.trainAndTune(trainingData, trainingLabels, validationData, validationLabels, kgrid)

    def trainAndTune(self, trainingData, trainingLabels, validationData, validationLabels, kgrid):
        """
        Trains the classifier by collecting counts over the training data, and
        stores the Laplace smoothed estimates so that they can be used to classify.
        Evaluate each value of k in kgrid to choose the smoothing parameter
        that gives the best accuracy on the held-out validationData.

        trainingData and validationData are lists of feature Counters.  The corresponding
        label lists contain the correct label for each datum.

        To get the list of all possible features or labels, use self.features and
        self.legalLabels.
        """
        # ************
        #  Question 0
        # ************
        "*** YOUR CODE HERE ***"
        # Calculate the prior probability of each label from the training data
        labelCounts = util.Counter()
        for label in trainingLabels:
            labelCounts[label] += 1
        labelCounts.normalize()
        self.lblcnts = labelCounts
        
        # Initialize data structures to store feature occurrence counts and totals for each label
        featureCounts = {}
        featureTotals = {}
        for feature in self.features:
            # For each feature, maintain separate counts for when the feature value is 0 or 1
            featureCounts[feature] = {
                0: util.Counter(),
                1: util.Counter()
            }
            # Also track the total occurrences of each feature (regardless of value) per label
            featureTotals[feature] = util.Counter()
        
        # Populate feature counts and totals using the given training data
        for i, dataPoint in enumerate(trainingData):
            currentLabel = trainingLabels[i]
            for feat, val in dataPoint.items():
                # Increase count for the observed feature value under the current label
                featureCounts[feat][val][currentLabel] += 1.0
                # Increase total occurrences of this feature for the current label
                featureTotals[feat][currentLabel] += 1.0
        
        # Initialize variables to keep track of the best conditional probabilities found
        # and their associated classification accuracy
        optimalConditionals = {}
        greatestAccuracy = float('-inf')
        
        # Try each candidate smoothing parameter (k) from kgrid.
        # If kgrid is empty, only try k=0.0 (no smoothing)
        for smoothingK in kgrid or [0.0]:
            # Compute conditional probabilities P(feature_value|label) with Laplace smoothing
            currentConditionals = {}
            for feat in self.features:
                currentConditionals[feat] = {0: util.Counter(), 1: util.Counter()}
                for val in [0, 1]:
                    for lbl in self.legalLabels:
                        numerator = featureCounts[feat][val][lbl] + smoothingK
                        denominator = featureTotals[feat][lbl] + (2 * smoothingK)
                        currentConditionals[feat][val][lbl] = numerator / denominator
            
            # Use the current conditional probabilities to classify validation data
            self.conds = currentConditionals
            predictions = self.classify(validationData)
            
            # Calculate the accuracy on the validation set
            correctCount = sum((1.0 if predictions[j] == validationLabels[j] else 0.0)
                               for j in range(len(predictions)))
            accuracy = correctCount / len(predictions)
            
            # If this set of conditionals yields better accuracy, update our best parameters
            if accuracy > greatestAccuracy:
                greatestAccuracy = accuracy
                optimalConditionals = currentConditionals
                self.k = smoothingK
        
        # After checking all candidates, store the optimal conditional probabilities
        self.conds = optimalConditionals


    def classify(self, testData):
        """
        Classify the data based on the posterior distribution over labels.

        You shouldn't modify this method.
        """
        guesses = []
        self.posteriors = [] # Log posteriors are stored for later data analysis (autograder).
        for datum in testData:
            posterior = self.calculateLogJointProbabilities(datum)
            guesses.append(posterior.argMax())
            self.posteriors.append(posterior)
        return guesses

    def calculateLogJointProbabilities(self, datum):
        """
        Returns the log-joint distribution over legal labels and the datum.
        Each log-probability should be stored in the log-joint counter, e.g.
        logJoint[3] = <Estimate of log( P(Label = 3, datum) )>

        To get the list of all possible features or labels, use self.features and
        self.legalLabels.
        """
        logJoint = util.Counter()
        # ************
        #  Question 0
        # ************
        "*** YOUR CODE HERE ***"
        for i in self.legalLabels:
          logJoint[i] = math.log(self.lblcnts[i])
          #for all j in the conditions
          for j in self.conds:
              #get the logjoint probability
              ljprob = self.conds[j][datum[j]][i]
              if ljprob > 0:
                  logJoint[i] += math.log(ljprob)
              else:
                  #0.0 if not greater than 0
                  logJoint[i] += 0.0
        return logJoint