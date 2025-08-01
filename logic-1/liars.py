'''
The salt has been eaten!
Well, it was found that the culprit was either the Caterpillar, Bill the Lizard or the Cheshire Cat.
The three were tried and made the following statements in court:
  CATERPILLAR: Bill the Lizard ate the salt.
  BILL THE LIZARD: That is true!
  CHESHIRE CAT: I never ate the salt.
  As it happened, at least one of them lied and at least one told the truth. Who ate the salt?

Let 1 be CATERPILLAR tells the truth
Let 2 be BILL THE LIZARD tells the truth
Let 3 be CHESHIRE CAT tells the truth
Let 4 be CATERPILLAR ate the salt
Let 5 be BILL THE LIZARD ate the salt
Let 6 be CHESHIRE CAT ate the salt
'''

# **************
#  Question 5 
# **************
def rule_caterpillar():
    "Return the CNF form of CATERPILLAR's statement"
    "*** YOUR CODE HERE ***"
    """
    Caterpillar says: "Bill the Lizard ate the salt"
    If Caterpillar (1) tells truth, then Bill (5) ate salt
    If Caterpillar lies, then Bill didn't eat salt
    """
    #If 1 is true (Caterpillar tells truth), then 5 must be true (Bill ate salt)
    #CNF: (1, -5 and) (!1 v 5)
    return [[1,-5],[-1, 5]]

def rule_bill():
    "Return the CNF form of BILL THE LIZARD's statement"
    "*** YOUR CODE HERE ***"
    """Bill says: "That is true" (agreeing with Caterpillar)
    If Bill (2) tells truth, then Caterpillar's statement (5) is true
    If Bill lies, then Caterpillar's statement is false
    """
    #If 2 is true (Bill tells truth), then 5 must be true (Bill ate salt)
    #CNF: (2, !5) and (!2 v 5)
    return [[2,-5],[-2, 5]]

def rule_cheshire():
    "Return the CNF form of CHESHIRE CAT's statement"
    "*** YOUR CODE HERE ***"
    """Cheshire says: "I never ate the salt"
    If Cheshire (3) tells truth, then Cheshire (6) didn't eat salt
    If Cheshire lies, then Cheshire did eat salt
    """
    #If 3 is true (Cheshire tells truth), then 6 must be false (Cheshire didn't eat salt)
    #And if 3 is false (Cheshire lies), then 6 must be true (Cheshire ate salt)
    #CNF: (3 v 6) and (!3 v !6)
    return [ [3, 6], [-3, -6]]

def rule_truth():
    "Return the CNF form of 'at least one of them lied and at least one told the truth'"
    "*** YOUR CODE HERE ***"
    """At least one of variables 1,2,3 must be true (told truth)
    At least one of variables 1,2,3 must be false (lied)
    """
    #At least one tells truth: (1 v 2 v 3)
    #At least one lies: (!1 v !2 v !3)
    return [[1, 2, 3], [-1, -2, -3]]

def rule_salt():
    "Return the CNF form of 'the salt has been eaten'"
    "HINT: one (and only one) culprit ate the salt"
    "*** YOUR CODE HERE ***"
    # At least one ate salt: (4 v 5 v 6)
    # No two could have eaten it:
    # (!4 v !5) and (!4 v !6) and (!5 v !6)
    #Explains all of the return vals:
        #Someone ate it
        #Not both Caterpillar and Bill
        #Not both Caterpillar and Cheshire
        #Not both Bill and Cheshire
    return [[4, 5, 6],[-4, -5], [-4, -6], [-5, -6]]  
