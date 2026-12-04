# Memory Optimization Using List Comprehension and Generator Expression

## Description
This Python program demonstrates memory optimization when processing 1,000,000 financial orders. It calculates the total revenue from orders whose amount is greater than 1000 using both list comprehension and generator expressions. The `tracemalloc` module is used to measure and compare their peak memory consumption.

## Concepts Used
- **List Comprehension:** Creates a complete list of filtered order amounts in memory.
- **Generator Expression:** Generates filtered order amounts one at a time without storing the entire result.
- **sum():** Calculates the total revenue from qualifying orders.
- **tracemalloc:** Tracks Python memory allocations and measures peak memory usage.
- **Lazy Evaluation:** Processes values only when they are needed.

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

## How It Works
1. Generates 1,000,000 orders using the formula `amount = i % 2000`.
2. Uses list comprehension to filter orders with amounts greater than 1000 and calculates their total revenue.
3. Measures the peak memory consumed by the list comprehension using `tracemalloc`.
4. Uses a generator expression to filter the same orders without creating a complete list.
5. Calculates the total revenue using `sum()` and measures peak memory consumption again.
6. Compares the memory usage of both approaches to understand their efficiency.

## Industry Application
This technique is useful in:
- Banking and financial transaction processing.
- Large-scale order management systems.
- Big data processing and ETL pipelines.
- Processing large CSV and log files.
- Memory-efficient data analysis.

## Learning Outcome
Understanding the difference between list comprehension and generator expressions, learning lazy evaluation, and using `tracemalloc` to measure memory consumption. This helps develop memory-efficient Python applications capable of handling large datasets.