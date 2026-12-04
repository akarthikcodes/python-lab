# Exception handling in python

# Specific exceptions - handles different exceptions with different messages

# try:
#     x= int("str")
#     inv = 1/x
# except ValueError:
#     print("Not Valid")
# except ZeroDivisionError:
#     print("Zero has no inverse")


# # Multiple exceptions
# a=["10","twenty",30]
# try:
#     total = int(a[0]) + int(a[1])

# except (ValueError, TypeError) as e:
#     print("Error",e)

# except IndexError:
#     print('Index out of range.')

# # catch all handlers and their risks
# try:
#     res="100"/20

# except ArithmeticError:
#     print("Arithmetic problem")

# except:
#     print("Something went wrong.")

# # Raise an exception
# def set(age):
#     if age < 0:
#         raise ValueError("Age cannot be negative.")
#     print(f'Age set to {age}')

# try:
#     set(-5)
# except ValueError as e:
#     print(e)

def analyse_tickets(tickets):
    # if not tickets:
    #     return {"total_effort":0,"processed_tickets":0} 
    total_effort = 0
    processed_tickets = 0

    try:
        for ticket in tickets:
            try:
                effort = int(ticket["effort"])
            except ValueError as e:
                print("Invalid value", e)
            except KeyError as e:
                print("Key not found", e)
            except TypeError as e:
                print("Invalid data type", e)
            else:
                total_effort += effort
                processed_tickets +=1    
    finally:
        print("Ticket analysis attempt completed.")
    return {"total_effort":total_effort,"processed_tickets":processed_tickets}    

import json
tickets ='''[
    {"id":101,"priority":"HIGH","effort":5},
    {"id":102,"priority":"LOW","effort":"3"},
    {"id":103,"priority":"MEDIUM"},
    {"id":104,"priority":"HIGH","effort":8},
    {"id":105,"priority":"LOW","effort":"invalid"}
]'''

#tickets = '''[]'''

data = json.loads(tickets)
print(analyse_tickets(data))
