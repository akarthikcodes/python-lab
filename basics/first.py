#---------------------------------------------
# ticket_id=101
# employee_name="Archie"
# issue="Unable to access email"
# priority="high"
# is_resolved=False
# response_time=15.5


# CTRL + /
# print(type(ticket_id))
# print(type(issue))
# print(type(is_resolved))
# print(type(response_time))

# if isinstance(priority,str):
#     priority_u = priority.upper()
# else:
#     priority_u = priority

# Ternary
# priority_u = priority.upper() if isinstance(priority,str) else priority

# if (priority_u) == "HIGH":
#     print("Escalate immediately")
# elif priority_u == "MEDIUM":
#     print("Process within 4 hours")
# else:
#     print("Process normally")

#---------------------------------------------
# import json

# tickets = '''[
#     {"id":101,"issue":"Email not working","priority":"high"},
#     {"id":102,"issue":"VPN issue","priority":"medium"},
#     {"id":103,"issue":"System unavailable","priority":"high"},
#     {"id":104,"issue":"Password reset","priority":"Medium"},
#     {"id":105,"issue":"Application error","priority":"low"}
# ]'''
# data = json.loads(tickets)

# high_priority_count = 0

# for ticket in data:
#     # is_high = True if ticket['priority'].upper() == "HIGH" else False
#     is_high = ticket['priority'].upper() == "HIGH"
#     status = " - URGENT" if (is_high) else ""
#     # print("Ticket",ticket['id'],":",ticket['issue'],"URGENT" if is_high == True else "")
#     # high_priority_count = high_priority_count + 1 if is_high == True else high_priority_count
#     print(f'Ticket {ticket['id']}: {ticket['issue']}{status}')
#     if is_high:
#         high_priority_count += 1

# print(f'Total high priority tickets: {high_priority_count}')
#---------------------------------------------
# import json
# tickets = '''[
#     {"id":101,"issue":"Email not working","priority":"high"},
#     {"id":102,"issue":"VPN issue","priority":"medium"},
#     {"id":103,"issue":"System unavailable","priority":"high"},
#     {"id":104,"issue":"Password reset","priority":"Medium"},
#     {"id":105,"issue":"Application error","priority":"low"}
# ]'''

# data = json.loads(tickets)
# high_count = 0
# low_count = 0
# medium_count = 0

# for ticket in data:
#     match ticket['priority'].upper():
#         case "HIGH":
#             high_count += 1
#         case "LOW":
#             low_count += 1
#         case "MEDIUM":
#             medium_count += 1

# print(f'variable count approach')
# print(f'High priority tickets: {high_count}')       
# print(f'Low priority tickets: {low_count}')       
# print(f'Medium priority tickets: {medium_count}')   


# priority_count = {'HIGH':0,"MEDIUM":0,"LOW":0}

# for ticket in data:
#     priority_u = ticket['priority'].upper()
#     priority_count[priority_u] += 1


# print(f'dictionary approach')
# print(f'High priority tickets: {priority_count["HIGH"]}')       
# print(f'Low priority tickets: {priority_count["LOW"]}')       
# print(f'Medium priority tickets: {priority_count["MEDIUM"]}') 

# print(f'High: {(priority_count["HIGH"]/len(data)) * 100}%')       
# print(f'Low: {(priority_count["LOW"]/len(data)) * 100}%')       
# print(f'Medium: {(priority_count["MEDIUM"]/len(data)) * 100}%') 

# def calc_percentage(count, total):
#     if(total > 0):
#         return (count/total) * 100
#     else:
#         return 0

# for priority,count in priority_count.items():
#     percentage = calc_percentage(count, len(data))
#     print(f'{priority}: {percentage:.1f}%')
#---------------------------------------------
# Accept list of tickets
# count tickets by priority
# calculate percentage for each priority
# return the summary as a dictionary

def calc_percentage(count, total):
    return (count/total) * 100 if total > 0 else 0

def analyse_tickets(tickets):  
    data = json.loads(tickets)
    priority_count = {"HIGH": {"count":0,"percentage":0}, 
                      "MEDIUM": {"count":0,"percentage":0},
                      "LOW": {"count":0,"percentage":0}
                      }
    for ticket in data:
        priority = ticket['priority'].upper()
        priority_count[priority]['count'] += 1
    
    # no need to iterate thru original list again.. u may iterate thru the priority count
    # for ticket in data:
    #     priority = ticket['priority'].upper()
    #     priority_count[priority]['percentage'] = calc_percentage(priority_count[priority]['count'], len(data))

    total = len(data)
    for key,value in priority_count.items():
        # print(value)
        percentage = calc_percentage(priority_count[key]['count'],total)
        priority_count[key]['percentage'] = percentage

    print(priority_count)

import json
tickets = '''[
    {"id":101,"issue":"Email not working","priority":"high"},
    {"id":102,"issue":"VPN issue","priority":"medium"},
    {"id":103,"issue":"System unavailable","priority":"high"},
    {"id":104,"issue":"Password reset","priority":"Medium"},
    {"id":105,"issue":"Application error","priority":"low"}
]'''
# tickets = '''[]'''
analyse_tickets(tickets)
#---------------------------------------------

