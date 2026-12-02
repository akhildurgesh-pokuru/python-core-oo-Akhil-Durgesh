units = int(input("Enter the units: "))

def calculateCost(units):
    fixed_charge = 50
    total = 0
    if(units<=100):
        total = 0
    elif(units>100 and units<=200):
        total = ((units-100)*2.50)
    else:
        total = total + (100*2.50)
        remaining = units-200
        total = total + (remaining*4.00)

    print(f"Total Units: {units}")
    print(f"Energy Charge: {total}")
    print(f"Fixed Charge: {fixed_charge}")
    print(f"Final Price: {(total+fixed_charge)}")


calculateCost(units)