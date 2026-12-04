
import tracemalloc

n = 1_000_000

# Generate orders using amount = i % 2000
orders = (i % 2000 for i in range(n))


# Function to measure memory usage of list comprehension
tracemalloc.start()

list_orders = [amount for amount in orders if amount > 1000]
total_list = sum(list_orders)

current, peak_list = tracemalloc.get_traced_memory()
tracemalloc.stop()


# Generate orders again for generator expression
orders = (i % 2000 for i in range(n))

tracemalloc.start()

generator_orders = (amount for amount in orders if amount > 1000)
total_generator = sum(generator_orders)

current, peak_generator = tracemalloc.get_traced_memory()
tracemalloc.stop()


# Display results
print("Total revenue (amount > 1000):", total_list)
print("List comprehension peak memory:",
      round(peak_list / (1024 * 1024), 2), "MB")

print("Generator expression peak memory:",
      round(peak_generator / (1024 * 1024), 4), "MB")

print("Generator saved memory:",
      round((peak_list - peak_generator) / (1024 * 1024), 2), "MB")
