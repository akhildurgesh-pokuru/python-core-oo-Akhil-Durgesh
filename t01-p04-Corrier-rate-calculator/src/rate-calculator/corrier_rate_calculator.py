
from decimal import Decimal

type = input("Enter the service type(standard, express): ").strip().lower()
weight = float(input("Enter the weight: "))
literal = input("Enter the literal: ").strip().lower()
insured = input("Enter the insured(true/false): ").strip().lower()


def ship_cost(type, weight, literal, insured):
    if type == "base":
        result = (40 + weight * 12)
        if literal == "national":
            result = result*1.5
        
        if insured == "true":
            result = result * 1.02
        return Decimal(result).quantize(Decimal("0.01"))
    
    elif type == "express":
        result = (90 + weight * 20)
        if literal == "national":
            result = result * 1.5

        if insured == "true":
            result = result * 1.02
        return Decimal(result).quantize(Decimal("0.01"))
    
    else:
        return "Invalid Service"


result  = ship_cost(type, weight, literal, insured)

print(result)