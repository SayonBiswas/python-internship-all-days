"""
************************* Python internship 2025 *****************************
************************* Assignment Day- 12 **********************************

Problem statement: 
You are given a list of login logs in the format (username, timestamp). 
Write a function to return the most recent login timestamp for each user.


sample input:
logs = [
  ("alice", 1623),
  ("bob", 1610),
  ("alice", 1629),
  ("bob", 1640)
]

sample output:
{'alice': 1629, 'bob': 1640}
"""

def recent_logins(logs):
  logins = {}
  
  for user, time in logs:
    if user not in logins or time > logins[user]:
      logins[user] = time
  
  return logins

def list_input(logs, n):
  for i in range(n):
    entry = input("Enter username and timestamp (comma-separated): ")
    name, time = entry.split(",")
    logs.append((name.strip(), int(time.strip())))
  
  return logs

n = int(input("Enter number of logs: "))
logs = []
list_input(logs, n)
print(logs)

print(recent_logins(logs))
