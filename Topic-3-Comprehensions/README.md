# Python Comprehensions – Industry-Based Coding Challenges

## Overview

This repository contains five Python programming challenges based on real-world industry scenarios. Each program demonstrates how Python comprehensions and built-in functions can simplify data processing, filtering, transformation, and memory optimization.

The problems cover applications in retail inventory management, employee salary processing, cybersecurity log analysis, seating management, and financial data processing.

---

# 1. Store Inventory – Out-of-Stock Item Identification

## Project Description

This Python program identifies items that are out of stock in a store using a list of dictionaries and list comprehension.

### Key Features

- **Store:** Contains a list of items with their names and available stock quantities.
- **Item Details:** Each item is stored as a dictionary containing two keys: `name` and `stock`.
- **Stock Checking:** Uses list comprehension to iterate through the store items and check whether the stock quantity is equal to 0.
- **Filtering:** Selects only the items whose stock is 0.
- **Uppercase Conversion:** Converts the names of out-of-stock items into uppercase using the `upper()` method.
- **Final Output:** Prints the names of all out-of-stock items.

## Sample Output

```text
['WEBCAM']
```

## Concepts Used

- Python Lists
- Dictionaries
- List Comprehension
- Conditional Filtering (`if`)
- Dictionary Key Access
- String Methods (`upper()`)

## Industry Application

This logic can be used in:
- Retail inventory management systems.
- E-commerce product availability tracking.
- Warehouse stock monitoring.
- Automated inventory notification systems.

## Conclusion

This program demonstrates how list comprehension can be used to filter out-of-stock products from store inventory efficiently. It checks the stock quantity of each item and displays the names of unavailable products in uppercase.

---

# 2. Employee Salary Hike – Engineering Department

## Project Description

This Python program identifies employees belonging to the Engineering department and calculates their updated salaries after applying a 10% salary hike. It uses dictionaries, list comprehension, and conditional filtering.

### Key Features

- **Employees:** Contains a list of employees along with their department and current salary details.
- **Employee Details:** Each employee is stored in a dictionary containing their department (`dept`) and salary (`sal`).
- **Department Filtering:** Uses list comprehension to select only employees whose department is `Eng`.
- **Salary Calculation:** Increases the salary of selected employees by 10% using the formula `salary * 1.10`.
- **Dictionary Unpacking:** Uses `**info` to preserve the existing employee details while updating the salary.
- **Type Conversion:** Uses `int()` to convert the updated salary into an integer.
- **Final Output:** Stores and prints the employee details along with their increased salaries.

## Sample Output

```python
[
    {'asha': {'dept': 'Eng', 'sal': 88000}},
    {'meena': {'dept': 'Eng', 'sal': 99000}}
]
```

## Concepts Used

- Python Lists
- Nested Dictionaries
- List Comprehension
- Dictionary Unpacking (`**`)
- Nested For Loops
- Conditional Filtering (`if`)
- Arithmetic Operations
- Type Conversion (`int()`)

## Industry Application

This logic can be used in:
- Human Resource Management Systems (HRMS).
- Employee payroll management.
- Automated salary revision systems.
- Department-wise employee data processing.

## Conclusion

This program demonstrates how list comprehension and dictionary unpacking can be used to filter employees based on their department and update their salaries efficiently. It applies a 10% salary hike only to Engineering employees while preserving their existing department details.

---

# 3. Suspicious IP Extraction from Server Logs

## Project Description

A lightweight Python script demonstrating log analysis fundamentals. It parses raw server logs to identify unique IP addresses generating server-side errors (HTTP status `500` and above) and tallies the total error count per IP using set and dictionary comprehensions.

## Problem Statement

Security analysts often need to isolate problematic traffic from raw web server logs quickly.

Given a list of formatted log entries, this program extracts:

1. A sorted list of unique IP addresses responsible for 5xx server errors.
2. A frequency mapping showing how many errors each flagged IP triggered.

## Prerequisites

- Python 3.6+
- No external libraries required.

## Usage

Save the code in a file named `extract_ips.py`.

```python
logs = [
    '10.0.0.1 GET /home 200',
    '10.0.0.2 POST /pay 500',
    '10.0.0.3 GET /cart 502',
    '10.0.0.2 GET /pay 503',
]

# 1. Parse each line into (ip, status_code)
parsed_logs = [
    (parts[0], int(parts[-1]))
    for line in logs
    for parts in [line.split()]
]

# 2. Set comprehension for unique IPs with status >= 500
unique_ips = {
    ip for ip, status in parsed_logs if status >= 500
}

# 3. Dictionary comprehension for error counts per IP
counts = {
    ip: sum(
        1 for log_ip, status in parsed_logs
        if log_ip == ip and status >= 500
    )
    for ip in unique_ips
}

# Format output
ips = sorted(unique_ips)

print(f"ips = {ips}")
print(f"counts = {counts}")
```

Run the program:

```bash
python extract_ips.py
```

## Example Input

```python
[
    '10.0.0.1 GET /home 200',
    '10.0.0.2 POST /pay 500',
    '10.0.0.3 GET /cart 502',
    '10.0.0.2 GET /pay 503',
]
```

## Sample Output

```text
ips = ['10.0.0.2', '10.0.0.3']
counts = {'10.0.0.2': 2, '10.0.0.3': 1}
```

## How It Works

- **Log Parsing:** Each space-delimited log string is split into tokens, extracting the leading IP address (`parts[0]`) and converting the trailing HTTP status code (`parts[-1]`) to an integer.
- **Set Comprehension:** Filters entries where `status >= 500` and stores IP addresses in a set to automatically eliminate duplicates.
- **Dictionary Comprehension:** Iterates over the unique IP addresses and counts how many 500+ errors each IP produced.
- **Sorting:** Converts the unordered set into a sorted list for clean, deterministic output.

## Concepts Used

- Python Lists
- String Splitting (`split()`)
- List Comprehension
- Set Comprehension
- Dictionary Comprehension
- Tuple Unpacking
- Conditional Filtering
- `sum()` Function
- Sorting (`sorted()`)

## Industry Application

This logic can be used in:
- Cybersecurity monitoring.
- Server log analysis.
- Suspicious traffic identification.
- Web application error monitoring.
- Security incident investigation.

## Conclusion

This program demonstrates how set and dictionary comprehensions can simplify server log analysis by identifying unique IP addresses associated with server errors and calculating their error frequencies.

---

# 4. Seat Occupancy Analysis Using Python

## Project Description

This Python program analyzes a seating grid using nested list comprehensions and 2D list operations. It identifies all available (free) seats, calculates the occupancy percentage of each row, and determines the occupancy percentage of each column using `zip(*grid)`.

## Sample Input

```python
grid = [
    [1, 0, 1],
    [0, 0, 1],
    [1, 1, 0]
]
```

Here:
- `1` represents an occupied seat.
- `0` represents a free seat.

## Sample Output

```text
Free seats: ['A2', 'B1', 'B2', 'C3']
Row occupancy: [66.7, 33.3, 66.7]
Column occupancy: [66.7, 33.3, 66.7]
```

## Key Features

- **2D Lists:** Represent seating arrangements in rows and columns.
- **Nested List Comprehensions:** Identify free seats efficiently.
- **enumerate():** Access row and seat indexes.
- **sum():** Calculate the number of occupied seats.
- **zip(*grid):** Transpose rows into columns for column-wise analysis.
- **round():** Round occupancy percentages to one decimal place.

## How It Works

1. The program represents the seating arrangement using a 2D list.
2. It uses nested list comprehension to identify free seats and generate labels using row letters and seat numbers.
3. It calculates row occupancy by dividing occupied seats by the total seats in each row.
4. It uses `zip(*grid)` to convert rows into columns and calculate column occupancy.

## Concepts Used

- Python Lists
- 2D Lists
- Nested List Comprehensions
- `enumerate()`
- `sum()`
- `zip()`
- Conditional Filtering
- Mathematical Operations
- `round()`

## Industry Application

This logic can be used in:
- Movie theatre seat availability systems.
- Airline seat allocation systems.
- Railway reservation systems.
- Auditorium and event hall management.

## Conclusion

This program demonstrates how nested list comprehensions and 2D list manipulation can be used to identify available seats and calculate row-wise and column-wise occupancy percentages efficiently.

---

# 5. Memory Optimization Using List Comprehension and Generator Expression

## Project Description

This Python program demonstrates memory optimization when processing 1,000,000 financial orders. It calculates the total revenue from orders whose amount is greater than 1000 using both list comprehension and generator expressions.

The `tracemalloc` module is used to measure and compare their peak memory consumption.

## Problem Statement

Processing large financial datasets using list comprehension can consume significant memory because all filtered values are stored in memory.

This program compares list comprehension and generator expressions to understand how lazy evaluation can reduce memory consumption while processing large datasets.

## Sample Input

```python
n = 1_000_000
amount = i % 2000
```

## Sample Output

```text
Total revenue (amount > 1000): 749250000

List comprehension peak memory: ~ 8 MB or more
Generator expression peak memory: < 0.1 MB
```

*Note: Memory values are indicative and depend on the system and Python environment.*

## Key Features

- **List Comprehension:** Creates a complete list of filtered order amounts in memory.
- **Generator Expression:** Generates filtered order amounts one at a time without storing the entire result.
- **sum():** Calculates the total revenue from qualifying orders.
- **tracemalloc:** Tracks Python memory allocations and measures peak memory usage.
- **Lazy Evaluation:** Processes values only when they are needed.

## How It Works

1. Generates 1,000,000 orders using the formula `amount = i % 2000`.
2. Uses list comprehension to filter orders with amounts greater than 1000 and calculates their total revenue.
3. Measures the peak memory consumed by the list comprehension using `tracemalloc`.
4. Uses a generator expression to filter the same orders without creating a complete list.
5. Calculates the total revenue using `sum()` and measures peak memory consumption again.
6. Compares the memory usage of both approaches to understand their efficiency.

## Concepts Used

- Python Lists
- List Comprehension
- Generator Expressions
- Lazy Evaluation
- `sum()`
- `tracemalloc`
- Memory Profiling
- Conditional Filtering

## Industry Application

This technique is useful in:
- Banking and financial transaction processing.
- Large-scale order management systems.
- Big data processing and ETL pipelines.
- Processing large CSV and log files.
- Memory-efficient data analysis.

## Conclusion

This program demonstrates the difference between list comprehension and generator expressions when processing large datasets. It shows how lazy evaluation helps reduce memory consumption and makes Python applications more efficient when handling millions of records.

---

# Overall Learning Outcomes

By completing these five industry-based Python challenges, the following skills are developed:

1. **List Comprehension:** Filtering and transforming data efficiently.
2. **Dictionary Comprehension:** Processing structured employee and inventory data.
3. **Set Comprehension:** Identifying unique values from large datasets.
4. **Nested Comprehensions:** Working with multidimensional data structures.
5. **Generator Expressions:** Processing large datasets with lower memory consumption.
6. **Data Processing:** Applying Python built-in functions to solve practical industry problems.
7. **Memory Profiling:** Measuring and comparing memory usage with `tracemalloc`.
8. **Problem Solving:** Translating real-world business requirements into efficient Python programs.

## Technologies Used

- **Programming Language:** Python
- **Python Version:** Python 3.6+ (or a newer version)
- **Libraries:** `tracemalloc` (standard library)
- **External Dependencies:** None

---

**Author:** Akhil Durgesh

**Repository Focus:** Industry-Based Python Coding Challenges

**Objective:** Developing practical Python programming skills through real-world problem-solving scenarios.