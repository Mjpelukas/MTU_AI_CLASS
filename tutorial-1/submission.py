# submission.py
# ----------------
# Attribution Information: This part of the project was adapted from CS221 and 
# the PacMan Projects. 
# For the PacMan Projects: 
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
# 08-2020
 

from __future__ import print_function
import math 
import collections
import shop


############################################################
# Question 1 - addition 

def add(a, b): 
    "Return the sum of a and b"
    "*** YOUR CODE HERE ***"
    # BEGIN_YOUR_CODE 
    return a + b #returns a + b
    # END_YOUR_CODE


############################################################
# Question 2 - buyLotsOfFruit 
fruitPrices = {'apples':2.00, 'oranges': 1.50, 'pears': 1.75,
              'limes':0.75, 'strawberries':1.00}

def buyLotsOfFruit(orderList):
    """
        orderList: List of (fruit, numPounds) tuples

    Returns cost of order. If some fruit is not in list, print an error 
    message and return None.
    """
    totalCost = 0.0
    "*** YOUR CODE HERE ***"
    # BEGIN_YOUR_CODE
    for fruit, numPounds in orderList: #for tuples in the order
        if fruit in fruitPrices: #if fruit exist in the price list
            totalCost += fruitPrices[fruit] * numPounds #adds price of fruit * amount of fruit to total cost
        else:
             print("Error: we don\'t have %s" (fruit)) #fruit errir
             return None #returns none
    return totalCost
    # END_YOUR_CODE


############################################################
# Question 3 - shopSmart 

def shopSmart(orderList, fruitShops):
    """
        orderList: List of (fruit, numPound) tuples
        fruitShops: List of FruitShops

    Return the FruitShop where your order costs the least.
    """
    "*** YOUR CODE HERE ***"
    # BEGIN_YOUR_CODE
    cheapestShop = None #declare variable
    leastCost = float('inf') #delcar leastcost as max float value

    for shop in fruitShops: #goes through all shops
        cost = shop.getPriceOfOrder(orderList) #cost based on current shop
        if leastCost > cost: #if leastcost bigger than current cost then do
            leastCost = cost #sets leastcost to cost
            cheapestShop = shop #sets cheapest shop to current shop
    return cheapestShop
    # END_YOUR_CODE


############################################################
# Question 4 - findAlphabetLastWord 

def findAlphabetLastWord(text):
    """
    Given a string |text|, return the word in |text| that comes last
    alphabetically (that is, the word that would appear last in a dictionary).
    A word is defined by a maximal sequence of characters without whitespaces.
    You might find max() and list comprehensions handy here.
    """
    "*** YOUR CODE HERE ***"
    # BEGIN_YOUR_CODE (our solution is 1 line of code, but don't worry if you deviate from this)
    words = text.split() #splits text into words
    return max(words) #returns last entry in the words dicitonary
    # END_YOUR_CODE


############################################################
# Question 5 - euclideanDistance 

def euclideanDistance(loc1, loc2):
    """
    Return the Euclidean distance between two locations, where the locations
    are pairs of numbers (e.g., (3, 5)).
    """
    "*** YOUR CODE HERE ***"
    # BEGIN_YOUR_CODE (our solution is 1 line of code, but don't worry if you deviate from this)
    xDifference = loc1[0] - loc2[0]#difference of xs
    yDifference = loc1[1] - loc2[1]#difference of ys

    distance = math.sqrt((xDifference ** 2) + (yDifference ** 2))
    return distance
    # END_YOUR_CODE


############################################################
# Question 6 - findSingletonWords

def findSingletonWords(text):
    """
    Splits the string |text| by whitespace and returns the set of words that
    occur exactly once.
    If no singleton words exist return the emptyset.
    """
    "*** YOUR CODE HERE ***"
    # BEGIN_YOUR_CODE (our solution is 4 lines of code, but don't worry if you deviate from this)
    words = text.split() #splits into words
    wordCount = {}
    for word in words: #for loop of all words in words
        wordCount[word] = wordCount.get(word, 0) + 1 #adds 1 to dictionary value of word, starts at zero for default
    return {word for word, count in wordCount.items() if count == 1} #returns dict by go through and each word where count is 1
    # END_YOUR_CODE


############################################################
# Question 7 - lenLongestPalindrome

def lenLongestPalindrome(text): 
    """
    A palindrome is a string that is equal to its reverse (e.g., 'ana'). 
    Computer the length of the longest palindrome that can be obtained by 
    deleting letters from text. 
    Do not try a brute force approach on this function.  Your algorithm should 
    run in O(len(text)^2) time. 
    Consider defining a recurrence before you begin coding. 
    """
    "*** YOUR CODE HERE ***"
    # BEGIN_YOUR_CODE 
    textLen = len(text)
    dp = [[0] * textLen for x in range(textLen)] #make dynamic programming table
    for i in range(textLen): #fill the diagnol
        dp[i][i]= 1 #default 1
    for substringLen in range(2, textLen + 1): #for the length of the substring
        for i in range(textLen - substringLen + 1):
            j = i + substringLen - 1 #gets the index at the end of substring

            if text[i] == text[j]: # if the char of i in the text is the same as 
                dp[i][j] = 2 + dp[i+1][j-1] #adds 2 to the lenght of palindrome
            else:
                dp[i][j] = max(dp[i + 1][j], dp[i][j - 1]) #get max of 1 right in table vs 1 down in table
    return dp[0][textLen-1]
    #END_YOUR_CODE    


############################################################
#  Extra Functions you may want to define