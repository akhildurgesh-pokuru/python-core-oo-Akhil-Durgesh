
grid = [
    [1, 0, 1],
    [0, 0, 1],
    [1, 1, 0]
]

rows = ['A', 'B', 'C']

# Find all free seats using nested list comprehension
free = [
    rows[i] + str(j + 1)
    for i, row in enumerate(grid)
    for j, seat in enumerate(row)
    if seat == 0
]

# Calculate row occupancy percentages
row_occupancy = [
    round((sum(row) / len(row)) * 100, 1)
    for row in grid
]

# Calculate column occupancy using zip(*grid)
column_occupancy = [
    round((sum(column) / len(column)) * 100, 1)
    for column in zip(*grid)
]

print("Free seats:", free)
print("Row occupancy:", row_occupancy)
print("Column occupancy:", column_occupancy)
