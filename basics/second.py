#from operator import itemgetter

# def analyse_employees(employees):
#     data = json.loads(employees)

#     emp_by_dept = {"IT":{"employee_count":0,"total_tasks":0,"average_tasks":0},
#                    "HR":{"employee_count":0,"total_tasks":0,"average_tasks":0}}
#     for emp in data:
#         emp_by_dept[emp['department'].upper()]['employee_count'] += 1
#         emp_by_dept[emp['department'].upper()]['total_tasks'] += emp['tasks_completed']

#     for key,value in emp_by_dept.items():
#         emp_by_dept[key]['average_tasks'] = emp_by_dept[key]['total_tasks']/emp_by_dept[key]['employee_count']
  
#     # top = max(data,key=itemgetter("tasks_completed"))
#     top_performer = max(data,key=lambda x:x["tasks_completed"])
#     emp_by_dept['top_performer'] = top_performer
#     print(emp_by_dept)

# import json
# employees = '''[{"name":"Arun","department":"IT","tasks_completed":18},
# {"name":"Priya","department":"HR","tasks_completed":12},
# {"name":"Rahul","department":"IT","tasks_completed":8},
# {"name":"Sneha","department":"HR","tasks_completed":20},
# {"name":"Kiran","department":"IT","tasks_completed":15}]'''

# # employees = '''[]'''

# analyse_employees(employees)

def analyse_employees(employees):
    #check for empty list
    if not employees:
        return {"top_performer":None}
    
    emp_by_dept={}

    for emp in employees:
        dept = emp["department"].upper()
        # if dept not in emp_by_dept:
        #     emp_by_dept[dept]={"employee_count":0,"total_tasks":0,"average_tasks":0}
                
        emp_by_dept.setdefault(dept,{"employee_count":0,"total_tasks":0,"average_tasks":0})

        emp_by_dept[dept]["employee_count"] += 1
        emp_by_dept[dept]["total_tasks"] += emp["tasks_completed"]
    
    for dept,details in emp_by_dept.items():
        details["average_tasks"] = round(details["total_tasks"]/details["employee_count"],2)
    
    top = max(employees,key=lambda x:x["tasks_completed"])

    emp_by_dept["top_performer"] = {"name":top["name"],"tasks_completed":top["tasks_completed"]}

    return emp_by_dept

import json
employees = '''[{"name":"Arun","department":"IT","tasks_completed":18},
{"name":"Priya","department":"HR","tasks_completed":12},
{"name":"Rahul","department":"IT","tasks_completed":8},
{"name":"Sneha","department":"HR","tasks_completed":20},
{"name":"Kiran","department":"IT","tasks_completed":15}]'''

data = json.loads(employees)

print(analyse_employees(data))

