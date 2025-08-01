'''cluedo.py - project skeleton for a propositional reasoner
for the game of Clue.  Unimplemented portions have the comment "TO
BE IMPLEMENTED AS AN EXERCISE".  The reasoner does not include
knowledge of how many cards each player holds.
Originally by Todd Neller
Ported to Python by Dave Musicant
Adapted to course needs by Laura Brown

Copyright (C) 2008 Dave Musicant

This program is free software; you can redistribute it and/or
modify it under the terms of the GNU General Public License
as published by the Free Software Foundation; either version 2
of the License, or (at your option) any later version.

This program is distributed in the hope that it will be useful,
but WITHOUT ANY WARRANTY; without even the implied warranty of
MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
GNU General Public License for more details.

Information about the GNU General Public License is available online at:
  http://www.gnu.org/licenses/
To receive a copy of the GNU General Public License, write to the Free
Software Foundation, Inc., 59 Temple Place - Suite 330, Boston, MA
02111-1307, USA.'''

import cnf

class Cluedo:
    suspects = ['sc', 'mu', 'wh', 'gr', 'pe', 'pl']
    weapons  = ['kn', 'cs', 're', 'ro', 'pi', 'wr']
    rooms    = ['ha', 'lo', 'di', 'ki', 'ba', 'co', 'bi', 'li', 'st']
    casefile = "cf"
    hands    = suspects + [casefile]
    cards    = suspects + weapons + rooms

    """
    Return ID for player/card pair from player/card indicies
    """
    @staticmethod
    def getIdentifierFromIndicies(hand, card):
        return hand * len(Cluedo.cards) + card + 1

    """
    Return ID for player/card pair from player/card names
    """
    @staticmethod
    def getIdentifierFromNames(hand, card):
        return Cluedo.getIdentifierFromIndicies(Cluedo.hands.index(hand), Cluedo.cards.index(card))


#**************
#  Question 6 
#**************
def deal(hand, cards):
    "Construct the CNF clauses for the given cards being in the specified hand"
    "*** YOUR CODE HERE ***"
    clauses = []
    for card in cards:
        clauses.append([Cluedo.getIdentifierFromNames(hand, card)])
    return clauses


#**************
#  Question 7 
#**************
def axiom_card_exists():
    """
    Construct the CNF clauses which represents:
        'Each card is in at least one place'
    """
    "*** YOUR CODE HERE ***"
    clauses = []
    
    #For each card in the game
    for card in Cluedo.cards:
        #Create a clause representing that this card must be in at least one place
        #This is a disjunction (OR) of the card being in any player's hand or the case file
        clause = []
        for hand in Cluedo.hands:  #Cluedo.hands includes both player hands and case file
            clause.append(Cluedo.getIdentifierFromNames(hand, card))
        clauses.append(clause)
    
    return clauses


#**************
#  Question 7 
#**************
def axiom_card_unique():
    """
    Construct the CNF clauses which represents:
        'If a card is in one place, it can not be in another place'
    """
    "*** YOUR CODE HERE ***"
    clauses = []
    
    #For each card, create pairs of hands specify that it can only be in the one place
    for card in Cluedo.cards:
        #For each hand
        for i in range(len(Cluedo.hands)):
            clauses.append([
                Cluedo.getIdentifierFromNames(Cluedo.hands[i], card),
                -Cluedo.getIdentifierFromNames(Cluedo.hands[i], card)
            ])

    return clauses


#**************
#  Question 7 
#**************
def axiom_casefile_exists():
    """
    Construct the CNF clauses which represents:
        'At least one card of each category is in the case file'
    """
    "*** YOUR CODE HERE ***"
    clauses = []
    
    #For suspects
    suspect_clause = []
    for suspect in Cluedo.suspects:
        suspect_clause.append(Cluedo.getIdentifierFromNames(Cluedo.casefile, suspect))
    clauses.append(suspect_clause)
    
    #For weapons
    weapon_clause = []
    for weapon in Cluedo.weapons:
        weapon_clause.append(Cluedo.getIdentifierFromNames(Cluedo.casefile, weapon))
    clauses.append(weapon_clause)
    
    #For rooms
    room_clause = []
    for room in Cluedo.rooms:
        room_clause.append(Cluedo.getIdentifierFromNames(Cluedo.casefile, room))
    clauses.append(room_clause)
    
    return clauses


#**************
#  Question 7 
#**************
def axiom_casefile_unique():
    """
    Construct the CNF clauses which represents:
        'No two cards in each category are in the case file'
    """
    "*** YOUR CODE HERE ***"
    clauses = []
    
    #At least one suspect must be in the case file
    for suspect in Cluedo.suspects:
        clauses.append([Cluedo.getIdentifierFromNames(Cluedo.casefile, suspect), -Cluedo.getIdentifierFromNames(Cluedo.casefile, suspect)])
    
    #At least one weapon must be in the case file
    for weapon in Cluedo.weapons:
       clauses.append([Cluedo.getIdentifierFromNames(Cluedo.casefile, weapon), -Cluedo.getIdentifierFromNames(Cluedo.casefile, weapon)])

    
    #At least one room must be in the case file
    for room in Cluedo.rooms:
        clauses.append([Cluedo.getIdentifierFromNames(Cluedo.casefile, room), -Cluedo.getIdentifierFromNames(Cluedo.casefile, room)])
    
    return clauses


#**************
#  Question 8 
#**************
def suggest(suggester, card1, card2, card3, refuter, cardShown):
    clauses = []
    suggested_cards = [card1, card2, card3]
    
    #Find the index of the suggester
    suggester_index = Cluedo.suspects.index(suggester)
    
    if refuter is None:
        #Case 3: No refutation
        #All players except suggester don't have any of the suggested cards
        for player in Cluedo.suspects:
            if player != suggester:
                for card in suggested_cards:
                    clauses.append([-Cluedo.getIdentifierFromNames(player, card)])
    
    else:
        #Find index of refuter
        refuter_index = Cluedo.suspects.index(refuter)
        
        #Get the players between suggester and refuter (clockwise)
        current_index = (suggester_index + 1) % len(Cluedo.suspects)
        while current_index != refuter_index:
            #These players must not have any of the suggested cards
            for card in suggested_cards:
                clauses.append([-Cluedo.getIdentifierFromNames(Cluedo.suspects[current_index], card)])
            current_index = (current_index + 1) % len(Cluedo.suspects)
        
        if cardShown is not None:
            #Case 1: We know which card was shown
            #We know the refuter has this specific card
            clauses.append([Cluedo.getIdentifierFromNames(refuter, cardShown)])
        else:
            #Case 2: We don't know which card was shown
            #Refuter must have at least one of the suggested cards
            refuter_clause = []
            for card in suggested_cards:
                refuter_clause.append(Cluedo.getIdentifierFromNames(refuter, card))
            clauses.append(refuter_clause)
    
    return clauses


#**************
#  Question 9 
#**************
def accuse(accuser, card1, card2, card3, correct):
    clauses = []
    if correct:
        #If the accusation is correct, we know exactly what's in the case file
        clauses.append([Cluedo.getIdentifierFromNames(Cluedo.casefile, card1)])
        clauses.append([Cluedo.getIdentifierFromNames(Cluedo.casefile, card2)])
        clauses.append([Cluedo.getIdentifierFromNames(Cluedo.casefile, card3)])
    else:
        #If the accusation is incorrect, at least one of the cards is not in the case file
        clauses.append([
            -Cluedo.getIdentifierFromNames(Cluedo.casefile, card1),
            -Cluedo.getIdentifierFromNames(Cluedo.casefile, card2),
            -Cluedo.getIdentifierFromNames(Cluedo.casefile, card3)
        ])
        #Append Accuser CNF
        clauses.append([Cluedo.getIdentifierFromNames(accuser, card1)])
        clauses.append([Cluedo.getIdentifierFromNames(accuser, card2)])
        clauses.append([Cluedo.getIdentifierFromNames(accuser, card3)])
    return clauses