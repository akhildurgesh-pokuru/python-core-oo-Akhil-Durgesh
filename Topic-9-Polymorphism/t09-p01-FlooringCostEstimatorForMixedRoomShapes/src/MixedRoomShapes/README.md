
# Flooring Cost Estimator

## Problem Statement
Create a Shape base class with an area() method.

Implement Rectangle, Circle and Triangle subclasses.
Calculate the total flooring cost without checking
the type of each shape.

## Features
- Calculate rectangle area.
- Calculate circle area.
- Calculate triangle area.
- Calculate total area.
- Estimate flooring cost.

## Concepts Used
- Polymorphism
- Inheritance
- Method Overriding
- Common Interface
- List Comprehension

## Sample Input
```python
shapes = [
    Rectangle(5, 4),
    Circle(2),
    Triangle(base=6, height=3)
]

estimate_cost(shapes, rate_per_sqm=50)
```

## Sample Output
```text
areas = [20.0, 12.57, 9.0]
total_area = 41.57
cost = 2078.32
```

## Expected Result
The program calculates the area of different shapes
using the same area() method.

The total flooring cost is calculated using
the combined unrounded area.

## Important Note
Each shape provides its own area() implementation.

The estimate_cost() function does not need to
check whether an object is a rectangle, circle or triangle.
