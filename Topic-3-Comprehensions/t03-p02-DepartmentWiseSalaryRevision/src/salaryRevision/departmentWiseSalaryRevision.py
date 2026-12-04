#Employees with their details 
employees = [   
    {"asha": {"dept": "Eng", "sal": 80000}}, 
    {"ravi": {"dept": "hr", "sal": 50000}},
    {"meena": {"dept": "Eng", "sal": 90000}},
]

#Stores hiked Employees
hiked_employees = [ 

    {name: {**info, "sal": int(info["sal"] * 1.10)}}  #calculating salary by incresing 10 percentage
     for employee in employees 
     for name, info in employee.items()
     if info["dept"] == "Eng"  #condition to filter only Engineering Employees
    ]

print(hiked_employees)   #print the hiked employees