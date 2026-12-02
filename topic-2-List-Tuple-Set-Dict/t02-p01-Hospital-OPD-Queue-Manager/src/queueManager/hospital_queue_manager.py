
served_list = []  #list to store served patients
waiting = []  #list to store waiting patients

choice = 1   

while choice != 0:
    print("Register the patient")
    type = input("Enter the type of patient: ")   #name of the patient
    if(type == "register" or type == "emergency" or type == "cancel"):   #check the type of the patient
        name = input("Enter the name of the patient: ")  #if patient type is register or emergency or cancel , take the name as input from user

    if(type == "register"):
        waiting.append(name)  # if register add to waiting list
    elif(type == "emergency"):
        waiting.insert(0,name)   #if emergency add at first
    elif(type == "next"):
        served_list.append(waiting[0])   # for serving remove from waiting and add into served
        waiting.pop(0)
    elif(type == "cancel"):
        if name in waiting:
            waiting.remove(name)   #for cancel: cancel the patient from the list
        else:
            print("Patient not found")   #prints if patient not found
    else:
        print("Enter the valid type")

    choice = int(input("Enter the choice to continue: (0/1)"))  #taking choice to register again


print("Waiting List: ",waiting)  #prints waiting list
print("Served List: ",served_list)  #prints served list
