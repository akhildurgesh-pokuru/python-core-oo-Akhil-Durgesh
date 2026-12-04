
def bmi_and_category(weight_kg, height_m) -> tuple[float, str]:

    # Validate input values
    if weight_kg <= 0 or height_m <= 0:
        raise ValueError("Weight and height must be positive values")

    # Calculate BMI
    bmi = weight_kg / (height_m ** 2)

    # Determine BMI category
    if bmi < 18.5:
        category = "Underweight"
    elif bmi < 25:
        category = "Normal"
    elif bmi < 30:
        category = "Overweight"
    else:
        category = "Obese"

    # Return BMI rounded to 2 decimal places and category
    return round(bmi, 2), category


# Function calls
print(bmi_and_category(70, 1.75))
print(bmi_and_category(95, 1.70))
