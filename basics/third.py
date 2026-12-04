# # Python Dictionary Comprehension

# # example to create a dictionary wheer numbers 1 to 5 are used as keys and their squares are stored as values
# sq = {x: x**2 for x in range(1,6)}
# print(sq)

# # example to create a dictionary by pairing each item from one list with the matching item from another list using zip()
# # If items are more or less in one of the list, dictionary is created only for available pairs, ignoring the orphans
# keys = ['a','b','c','d','e']
# values = [1,2,3,4,5]
# d = {k:v for (k,v) in zip(keys,values)}
# print(d)

# # The fromKeys() method creates a dictionary by taking a group of keys and assigning the same value to all of them
# d= dict.fromkeys(range(5),True)
# print(d)

# # example to create a dictionary by transforming and repeating characters from a string
# b={x.upper():x*3 for x in 'coding'}
# print(b)

# # map list of fruits to their lengths
# c={fruit:len(fruit) for fruit in ['apple','mango','cherry','pineapple']}
# print(c)

# # dictionary comprehension with conditional statements
# d = {x:x**3 for x in range(10) if x**3%4 == 0}
# print(d)

# seq={'a','b','c','d'}
# d = dict.fromkeys(seq,None)
# print(d)

def analyseTickets(data):
    print("Raw data:")
    print(data)

    # Tickets by id
    data1 = {ticket['id']: ticket['priority'].upper() for ticket in data}
    
    # Open tickets by id
    data2 = {ticket['id']:ticket['priority'].upper() for ticket in data if ticket['status'].upper()=="OPEN"}

    # Count of tickets by priority
    data3={}
    for ticket in data:
        p = ticket['priority'].upper()
        data3.setdefault(p, 0)
        data3[p] +=1

    return {
        "tickets_by_id":data1,
        "open_tickets":data2,
        "priority_count":data3
    }

import json
tickets = '''[
    {"id":101,"priority":"HIGH","status":"OPEN"},
    {"id":102,"priority":"LOW","status":"OPEN"},
    {"id":103,"priority":"HIGH","status":"CLOSED"},
    {"id":104,"priority":"HIGH","status":"CLOSED"},
    {"id":105,"priority":"LOW","status":"CLOSED"},
    {"id":106,"priority":"MEDIUM","status":"OPEN"}
]'''

data = json.loads(tickets)

print(analyseTickets(data))
