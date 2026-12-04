
import sys

# Conversion constants
KM_TO_MILES = 0.621371
KG_TO_LB = 2.20462


# Convert kilometers to miles
def km_to_miles(km):
    return km * KM_TO_MILES


# Convert kilograms to pounds
def kg_to_lb(kg):
    return kg * KG_TO_LB


# Handle command-line arguments
def main():
    if len(sys.argv) != 3:
        print("Usage: python -m logistics.units <value> <unit>")
        return

    value = float(sys.argv[1])
    unit = sys.argv[2].lower()

    if unit == "km":
        result = km_to_miles(value)
        print(f"{result:.2f} miles")

    elif unit == "kg":
        result = kg_to_lb(value)
        print(f"{result:.2f} pounds")

    else:
        print("Invalid unit. Use km or kg.")


# Execute main only when the module is run directly
if __name__ == "__main__":
    main()
