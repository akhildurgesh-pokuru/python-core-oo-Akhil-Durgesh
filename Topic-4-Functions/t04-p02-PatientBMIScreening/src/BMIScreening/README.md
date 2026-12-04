# BMI Calculator and Category Classification – Python

## Project Description

This Python program calculates the Body Mass Index (BMI) of a person using their weight in kilograms and height in meters. Based on the calculated BMI value, it classifies the person into one of four categories: Underweight, Normal, Overweight, or Obese.

The program uses a Python function, conditional statements, type hints, and exception handling to perform BMI calculations and validate user inputs.

## Key Features

- **BMI Calculation:** Calculates BMI using the formula `weight / (height ** 2)`.
- **Category Classification:** Identifies the BMI category based on predefined BMI ranges.
- **Input Validation:** Rejects zero or negative weight and height values.
- **Exception Handling:** Raises `ValueError` when invalid inputs are provided.
- **Type Hints:** Uses `tuple[float, str]` to indicate the expected return type.
- **Rounding:** Rounds the BMI value to two decimal places.

## BMI Formula

```text
BMI = Weight (kg) / Height (m)²
```

## BMI Categories

| BMI Range | Category |
|---|---|
| Below 18.5 | Underweight |
| 18.5 to below 25 | Normal |
| 25 to below 30 | Overweight |
| 30 and above | Obese |

## Sample Input

```python
bmi_and_category(70, 1.75)
bmi_and_category(95, 1.70)
```

## Sample Output

```text
(22.86, 'Normal')
(32.87, 'Obese')
```

## How It Works

1. The `bmi_and_category()` function accepts weight in kilograms and height in meters.
2. It checks whether the given weight and height are positive values.
3. If either value is zero or negative, it raises a `ValueError`.
4. It calculates BMI using the standard BMI formula.
5. It uses conditional statements (`if`, `elif`, and `else`) to identify the BMI category.
6. Finally, it returns the BMI rounded to two decimal places along with the corresponding category as a tuple.

## Concepts Used

- Python Functions
- Function Parameters
- Type Hints
- Tuple Return Type
- Conditional Statements (`if`, `elif`, `else`)
- Arithmetic Operations
- Input Validation
- Exception Handling (`ValueError`)
- `round()` Function

## Industry Application

This logic can be used in:

- Fitness and wellness applications.
- Health and fitness tracking platforms.
- Personal fitness calculators.
- Gym membership management systems.
- Health monitoring applications.

## Conclusion

This program demonstrates how Python functions and conditional statements can be used to calculate BMI and classify individuals based on their BMI values. It also implements input validation using `ValueError` to prevent invalid calculations.

## Learning Outcome

Understanding Python functions, return type annotations, tuple handling, conditional logic, mathematical calculations, and exception handling. These concepts help develop reliable and reusable Python applications.