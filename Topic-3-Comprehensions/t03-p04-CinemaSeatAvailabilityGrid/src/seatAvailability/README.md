# Seat Occupancy Analysis Using Python

## Description
This Python program analyzes a seating grid using nested list comprehensions and 2D list operations. It identifies all available (free) seats, calculates the occupancy percentage of each row, and determines the occupancy percentage of each column using `zip(*grid)`.

## Concepts Used
- **2D Lists:** Represent seating arrangements in rows and columns.
- **Nested List Comprehensions:** Identify free seats efficiently.
- **enumerate():** Access row and seat indexes.
- **sum():** Calculate the number of occupied seats.
- **zip(*grid):** Transpose rows into columns for column-wise analysis.
- **round():** Round occupancy percentages to one decimal place.

## Sample Input
```python
grid = [
    [1, 0, 1],
    [0, 0, 1],
    [1, 1, 0]
]
```

## Sample Output
```text
Free seats: ['A2', 'B1', 'B2', 'C3']
Row occupancy: [66.7, 33.3, 66.7]
Column occupancy: [66.7, 33.3, 66.7]
```

## How It Works
1. The program represents the seating arrangement using a 2D list.
2. It uses nested list comprehension to identify free seats and generate labels using row letters and seat numbers.
3. It calculates row occupancy by dividing occupied seats by the total seats in each row.
4. It uses `zip(*grid)` to convert rows into columns and calculate column occupancy.

## Industry Application
This logic can be used in:
- Movie theatre seat availability systems.
- Airline seat allocation systems.
- Railway reservation systems.
- Auditorium and event hall management.

## Learning Outcome
Understanding nested list comprehensions, 2D list manipulation, data transformation using `zip()`, and calculating occupancy percentages efficiently in Python.