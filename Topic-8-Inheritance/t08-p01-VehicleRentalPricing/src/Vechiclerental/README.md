
# Vehicle Rental Pricing

## Problem Statement
Create a Vehicle base class with name and daily rental rate.

Create Car and Bike subclasses.
Cars have an additional insurance charge of Rs. 300 per day.
Bikes do not have insurance charges.

## Features
- Store vehicle name and daily rate.
- Calculate rental cost.
- Add insurance charges for cars.
- Reuse parent class methods.

## Concepts Used
- Inheritance
- Parent and Child Classes
- super()
- Method Overriding
- Constructors

## Sample Input
```python
Car('Swift').rent_cost(3)
Bike('Splendor').rent_cost(3)
```

## Sample Output
```text
6900
1500
```

## Calculation
Car = (2000 + 300) × 3 = Rs. 6900

Bike = 500 × 3 = Rs. 1500

## Expected Result
Car includes mandatory daily insurance.
Bike uses only its daily rental rate.
