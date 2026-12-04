# Factory Functions – Discount Calculator

## 📌 Project Description
This Python program demonstrates the concept of **Factory Functions and Higher-Order Functions** using a discount calculation system.

It provides different discount rules, such as percentage discounts, fixed amount discounts, and minimum price restrictions. These rules are created dynamically using factory functions and applied to the product price in the given order.

## 🎯 Objectives
- Understand and implement factory functions in Python.
- Learn how to use nested functions and closures.
- Implement higher-order functions by passing functions as arguments.
- Apply multiple discount rules sequentially.
- Ensure the final price does not fall below a specified minimum value.

## ⚙️ Functions Used

### 1. `percent_off(pct)`
Creates a discount function that reduces the price by a specified percentage.

**Example:** `percent_off(10)` applies a 10% discount.

### 2. `flat_off(amount)`
Creates a discount function that subtracts a fixed amount from the price.

**Example:** `flat_off(100)` reduces the price by ₹100.

### 3. `min_price(floor)`
Creates a function that ensures the final price does not fall below the specified minimum price.

**Example:** `min_price(500)` ensures that the price is at least ₹500.

### 4. `apply_discounts(price, rules)`
Accepts the original price and a list of discount functions. It applies each rule sequentially and returns the final price rounded to two decimal places.

## 💻 Sample Input

```python
result1 = apply_discounts(
    2000.0,
    [percent_off(10), flat_off(100), min_price(500)]
)

result2 = apply_discounts(
    550.0,
    [percent_off(10), flat_off(100), min_price(500)]
)
```

## 📤 Expected Output

```text
1700.0
500
```

## 🧠 Concepts Covered
- Factory Functions
- Nested Functions
- Closures
- Higher-Order Functions
- Function Composition
- Lambda-like functional programming concepts
- Sequential Function Execution
- Python `max()` and `round()` functions

## 🚀 How to Run

1. Make sure Python 3 is installed.
2. Copy the program into a Python file named `discount_calculator.py`.
3. Open the terminal in the project directory.
4. Execute the following command:

```bash
python3 discount_calculator.py
```

## 🌍 Real-World Application
This program can be used in **e-commerce applications and online shopping platforms** where multiple discount rules need to be applied to product prices.

For example, an online shopping platform may offer:
- 10% seasonal discount.
- ₹100 promotional discount.
- A minimum selling price of ₹500.

The program applies these rules in sequence and calculates the final product price.

## 🏁 Conclusion
This project demonstrates how factory functions can dynamically create reusable functions and how higher-order functions can simplify the implementation of flexible discount systems in Python.