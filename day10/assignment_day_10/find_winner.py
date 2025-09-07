"""
************************* Python internship 2025 *****************************
************************* Assignment Day- 10 **********************************

Problem statement: 
You are given a list of votes (each vote is represented by a candidate's name). 
Each element in the list represents a vote cast for a candidate.
Write a Python function to determine the winner, i.e., the candidate who received the most votes.

sample input:
votes = [
    "Alice",
    "Bob",
    "Alice",
    "Charlie",
    "Bob",
    "Alice"
]

sample output:
Alice # because she received the most votes
"""

def count_votes(li):
    result = {}
    
    for i in li:
        if i in result:
            result[i] += 1
        else:
            result[i] = 1
    
    winner = None
    max_votes = 0
    
    for candidates in result:
        if result[candidates] > max_votes:
            max_votes = result[candidates]
            winner = candidates
    
    return winner

votes = [i for i in input("Enter the votes with comma: ").split(",")]
print(votes)

print(f"The person most number of votes is {count_votes(votes)}")

