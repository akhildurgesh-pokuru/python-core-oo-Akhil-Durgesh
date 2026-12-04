# Python Functional Programming and Function-Based Coding Challenges

## 📌 Project Overview

This repository contains four Python programming challenges designed to demonstrate practical applications of Python functions, decorators, closures, and functional programming concepts.

Each program solves a different real-world problem using reusable functions, flexible arguments, dictionaries, higher-order functions, and exception handling.

## 📂 Projects Included

1. Currency Converter with Optional Service Fee
2. BMI Calculator and Category Classification
3. Flexible Notification Dispatch System
4. Factory Functions – Discount Calculator
5. Retry Decorator and TTL Cache Using Closures

---

# 1. Currency Converter with Optional Service Fee

## 📌 Project Description

This Python program converts an amount from one currency to another using predefined exchange rates. It also supports an optional service fee charged by a payment partner.

The program uses Python functions with default arguments and keyword-only arguments to make currency conversion flexible and reusable.

## 🎯 Key Features

- **Currency Conversion:** Converts an amount from a source currency to a target currency using exchange rates.
- **Default Arguments:** Uses USD as the default source currency and INR as the default target currency.
- **Default Exchange Rate:** Uses 83.0 as the default USD-to-INR exchange rate.
- **Custom Rate Table:** Accepts a user-defined dictionary containing currency exchange rates.
- **Optional Service Fee:** Applies a percentage-based service fee when specified.
- **Keyword-only Argument:** Uses `*` to ensure that `fee_pct` must be passed using its parameter name.
- **Rounding:** Returns the converted amount rounded to two decimal places.

## ⚙️ Function Definition

```python
def convert(amount, from_cur='USD', to_cur='INR',
            rates=None, *, fee_pct=0.0):
```

## 💻 Sample Input

```python
convert(100)

convert(100, fee_pct=1.5)
```

## 📤 Sample Output

```text
8300.00
8175.50
```

## 🔄 How It Works

1. The `convert()` function accepts the amount, source currency, target currency, exchange rate dictionary, and optional service fee.
2. If no custom exchange rate dictionary is provided, the program uses the default exchange rate table.
3. It retrieves the appropriate exchange rate using the source and target currency codes.
4. It multiplies the input amount by the exchange rate to calculate the converted amount.
5. If a service fee is specified, it deducts the fee percentage from the converted amount.
6. Finally, it rounds the result to two decimal places and returns the converted amount.

## 🧠 Concepts Used

- Python Functions
- Default Arguments
- Keyword-only Arguments (`*`)
- Dictionaries
- Dictionary Key Access
- Conditional Statements (`if`)
- Arithmetic Operations
- Percentage Calculations
- `round()` Function
- F-Strings

## 🌍 Industry Applications

- International travel booking platforms.
- Online payment gateways.
- Foreign currency conversion systems.
- International e-commerce applications.
- Banking and financial transaction systems.

## 🏁 Conclusion

This program demonstrates how Python functions with default and keyword-only arguments can simplify currency conversion operations. It also shows how dictionaries can store exchange rates and how optional service fees can be applied to converted amounts.

## 📚 Learning Outcome

Understanding Python function parameters, default values, keyword-only arguments, dictionary-based data handling, and percentage calculations. These concepts help develop reusable and flexible financial applications.

---

# 2. BMI Calculator and Category Classification

## 📌 Project Description

This Python program calculates the Body Mass Index (BMI) of a person using their weight in kilograms and height in meters. Based on the calculated BMI value, it classifies the person into one of four categories: Underweight, Normal, Overweight, or Obese.

The program uses Python functions, conditional statements, type hints, and exception handling to perform BMI calculations and validate user inputs.

## 🎯 Key Features

- **BMI Calculation:** Calculates BMI using the formula `weight / (height ** 2)`.
- **Category Classification:** Identifies the BMI category based on predefined BMI ranges.
- **Input Validation:** Rejects zero or negative weight and height values.
- **Exception Handling:** Raises `ValueError` when invalid inputs are provided.
- **Type Hints:** Uses `tuple[float, str]` to indicate the expected return type.
- **Rounding:** Rounds the BMI value to two decimal places.

## 📐 BMI Formula

```text
BMI = Weight (kg) / Height (m)²
```

## 📊 BMI Categories

| BMI Range | Category |
|---|---|
| Below 18.5 | Underweight |
| 18.5 to below 25 | Normal |
| 25 to below 30 | Overweight |
| 30 and above | Obese |

## 💻 Sample Input

```python
bmi_and_category(70, 1.75)
bmi_and_category(95, 1.70)
```

## 📤 Sample Output

```text
(22.86, 'Normal')
(32.87, 'Obese')
```

## 🔄 How It Works

1. The `bmi_and_category()` function accepts weight in kilograms and height in meters.
2. It checks whether the given weight and height are positive values.
3. If either value is zero or negative, it raises a `ValueError`.
4. It calculates BMI using the standard BMI formula.
5. It uses conditional statements (`if`, `elif`, and `else`) to identify the BMI category.
6. Finally, it returns the BMI rounded to two decimal places along with the corresponding category as a tuple.

## 🧠 Concepts Used

- Python Functions
- Function Parameters
- Type Hints
- Tuple Return Type
- Conditional Statements (`if`, `elif`, `else`)
- Arithmetic Operations
- Input Validation
- Exception Handling (`ValueError`)
- `round()` Function

## 🌍 Industry Applications

- Fitness and wellness applications.
- Health and fitness tracking platforms.
- Personal fitness calculators.
- Gym membership management systems.
- Health monitoring applications.

## 🏁 Conclusion

This program demonstrates how Python functions and conditional statements can be used to calculate BMI and classify individuals based on their BMI values. It also implements input validation using `ValueError` to prevent invalid calculations.

## 📚 Learning Outcome

Understanding Python functions, return type annotations, tuple handling, conditional logic, mathematical calculations, and exception handling. These concepts help develop reliable and reusable Python applications.

---

# 3. Flexible Notification Dispatch System

## 📌 Project Description

This Python program demonstrates a flexible notification dispatch system that generates individual notification records for multiple recipients. It accepts a notification channel, message, multiple recipients, priority level, and additional metadata.

The program uses `*args` and `**kwargs` to handle a variable number of recipients and additional keyword arguments. It creates a separate dictionary for each recipient while maintaining the same notification details and metadata.

## 🎯 Key Features

- **Notification Channel:** Accepts notification channels such as SMS, Email, or Push notifications.
- **Message Handling:** Accepts the notification message that needs to be dispatched.
- **Multiple Recipients:** Uses `*recipients` to accept any number of recipients.
- **Priority Management:** Uses a default priority of `normal`, which can be changed when calling the function.
- **Flexible Metadata:** Uses `**metadata` to accept additional keyword arguments such as region, department, or service name.
- **Dictionary Unpacking:** Uses `**metadata` to copy additional metadata into every dispatch record.
- **List Comprehension:** Generates one notification record for each recipient.
- **Return Type:** Returns a list of dictionaries containing notification details.

## ⚙️ Function Definition

```python
def notify(channel, message, *recipients,
           priority='normal', **metadata) -> list[dict]:
```

## 💻 Sample Input

```python
notify(
    'sms',
    'Server down',
    'ops1',
    'ops2',
    priority='high',
    region='south'
)
```

## 📤 Sample Output

```python
[
    {
        'channel': 'sms',
        'to': 'ops1',
        'msg': 'Server down',
        'priority': 'high',
        'region': 'south'
    },
    {
        'channel': 'sms',
        'to': 'ops2',
        'msg': 'Server down',
        'priority': 'high',
        'region': 'south'
    }
]
```

## 🔄 How It Works

1. The `notify()` function accepts the notification channel and message as required positional arguments.
2. The `*recipients` parameter collects multiple recipient names into a tuple.
3. The `priority` parameter uses `normal` as its default value but allows the caller to specify a different priority.
4. The `**metadata` parameter collects additional keyword arguments into a dictionary.
5. List comprehension iterates through each recipient and creates an individual notification record.
6. Dictionary unpacking (`**metadata`) copies the metadata into every notification record.
7. Finally, the function returns a list containing all generated dispatch records.

## 🧠 Concepts Used

- Python Functions
- Variable-Length Positional Arguments (`*args`)
- Variable-Length Keyword Arguments (`**kwargs`)
- Keyword-Only Arguments
- Default Arguments
- List Comprehension
- Dictionaries
- Dictionary Unpacking (`**`)
- Type Hints
- Tuple and Dictionary Handling

## 🌍 Industry Applications

- SMS notification systems.
- Email notification services.
- Server monitoring and alert systems.
- Cloud infrastructure monitoring.
- Employee communication platforms.
- Automated incident management systems.

## 🏁 Conclusion

This program demonstrates how `*args` and `**kwargs` make Python functions flexible by allowing them to accept a variable number of recipients and additional metadata. It creates individual dispatch records while maintaining consistent notification details across all recipients.

## 📚 Learning Outcome

Understanding variable-length positional arguments, variable-length keyword arguments, keyword-only parameters, dictionary unpacking, and list comprehension. These concepts are useful when developing flexible internal APIs and notification management systems.

---

# 4. Factory Functions – Discount Calculator

## 📌 Project Description

This Python program demonstrates the concept of Factory Functions and Higher-Order Functions using a discount calculation system.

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

**Example:** `flat_off(100)` reduces the price by 100 currency units.

### 3. `min_price(floor)`

Creates a function that ensures the final price does not fall below the specified minimum price.

**Example:** `min_price(500)` ensures that the price is at least 500 currency units.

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

## 📤 Sample Output

```text
1700.0
500
```

## 🔄 How It Works

1. The `percent_off()` factory function creates a percentage discount rule.
2. The `flat_off()` factory function creates a fixed discount rule.
3. The `min_price()` factory function creates a minimum price restriction.
4. The `apply_discounts()` function accepts the original price and a list of discount functions.
5. Each discount rule is executed sequentially using a loop.
6. The minimum price rule ensures that the price does not fall below the specified floor.
7. Finally, the result is rounded to two decimal places.

## 🧠 Concepts Covered

- Factory Functions
- Nested Functions
- Closures
- Higher-Order Functions
- Function Composition
- Sequential Function Execution
- Python `max()` and `round()` functions

## 🌍 Real-World Applications

This program can be used in e-commerce applications and online shopping platforms where multiple discount rules need to be applied to product prices.

For example, an online shopping platform may offer:

- 10% seasonal discount.
- 100 currency-unit promotional discount.
- A minimum selling price of 500 currency units.

The program applies these rules in sequence and calculates the final product price.

## 🏁 Conclusion

This project demonstrates how factory functions can dynamically create reusable functions and how higher-order functions can simplify the implementation of flexible discount systems in Python.

## 📚 Learning Outcome

Understanding factory functions, closures, nested functions, and higher-order functions. These concepts help build reusable and flexible business logic.

---

# 5. Retry Decorator and TTL Cache Using Closures

## 📌 Project Description

This Python program demonstrates the implementation of custom decorators using closures and `functools.wraps`.

It implements two decorator factories: `retry(times=3)` to automatically retry failed function calls and `ttl_cache(seconds=60)` to cache successful results for a specified time period.

The program also uses dependency injection to provide customizable clock and sleep functions, making the decorators easy to test without depending on real time delays.

## 🎯 Objectives

- Understand decorator factories in Python.
- Implement decorators using nested functions and closures.
- Learn how to use `functools.wraps`.
- Implement automatic retry mechanisms.
- Cache function results using Time-To-Live (TTL).
- Inject clock and sleep functions for testing.
- Count actual calls made to the underlying function.

## ⚙️ Functions and Decorators Used

### 1. `retry(times=3)`

A decorator factory that retries a function when it raises an exception.

**Features:**

- Allows a maximum of 3 attempts by default.
- Prints the failed attempt number.
- Uses an injected sleep function between retries.
- Raises the exception if all attempts fail.

### 2. `ttl_cache(seconds=60)`

A decorator factory that temporarily stores successful function results.

**Features:**

- Stores results in a dictionary.
- Uses function arguments as cache keys.
- Returns cached results when called within the TTL period.
- Executes the underlying function again when the cache expires.

### 3. `functools.wraps`

Preserves the original function's metadata, including its name and documentation, when decorators are applied.

### 4. Dependency Injection

The program injects two functions:

- **Clock Function:** Controls the current time and helps test cache expiration.
- **Sleep Function:** Controls waiting between retry attempts without requiring actual delays.

### 5. `get_rate(currency)`

Simulates an exchange-rate API request.

The function fails twice and succeeds on the third attempt, returning `83.2`. Subsequent calls within the cache validity period return the cached result.

## 💻 Sample Input

```python
# First call: underlying function fails twice, then succeeds
get_rate('USD')

# Second call: 10 seconds later
get_rate('USD')
```

## 📤 Sample Output

```text
attempt 1 failed
attempt 2 failed
83.2
cache hit83.2
83.2
underlying calls = 3
```

## 🔄 Execution Workflow

1. The first call to `get_rate('USD')` checks the cache.
2. Since no cached result exists, the retry decorator executes the function.
3. The first attempt fails.
4. The second attempt also fails.
5. The third attempt succeeds and returns `83.2`.
6. The successful result is stored in the cache.
7. The second call occurs after 10 seconds.
8. Since 10 seconds is less than the 60-second TTL, the cached result is returned.
9. The underlying function is executed only 3 times.

## 🧠 Concepts Covered

- Decorators and Decorator Factories
- Closures and Nested Functions
- Higher-Order Functions
- `functools.wraps`
- Exception Handling
- Retry Mechanism
- TTL-Based Caching
- Dictionary-Based Cache Management
- Dependency Injection
- Function Call Counting

## 🌍 Real-World Applications

- **Payment Gateways:** Retry failed payment service requests.
- **Weather Applications:** Cache weather API responses to reduce repeated requests.
- **Currency Conversion:** Cache exchange rates temporarily to avoid unnecessary API calls.
- **E-commerce Applications:** Handle temporary failures while communicating with external services.
- **Microservices:** Reduce repeated network requests and improve application efficiency.

## 🏁 Conclusion

This project demonstrates how custom decorators can improve code reusability and efficiency.

The retry decorator handles temporary failures, while the TTL cache avoids unnecessary repeated function executions. Dependency injection makes both decorators easier to test and maintain.

## 📚 Learning Outcome

Understanding custom decorators, decorator factories, closures, exception handling, caching mechanisms, dependency injection, and function metadata preservation.

---

# 🛠️ General Setup and Execution

## Requirements

- Python 3.9 or later.
- VS Code, PyCharm, or any Python-compatible IDE.
- Basic understanding of Python programming.

No external libraries are required for these programs. The retry and caching implementation uses Python's built-in `functools` and `time` modules.

## Running the Programs

1. Clone or download the repository.
2. Open the project folder in VS Code or your preferred IDE.
3. Navigate to the Python file you want to execute.
4. Open the terminal.
5. Run the program using:

```bash
python3 filename.py
```

---

# 🎓 Overall Learning Outcomes

By completing these five programming challenges, you will gain practical experience in:

1. Writing reusable Python functions.
2. Working with default and keyword-only arguments.
3. Handling variable-length positional and keyword arguments.
4. Using dictionaries, tuples, and list comprehensions.
5. Implementing input validation and exception handling.
6. Understanding nested functions and closures.
7. Creating factory functions and higher-order functions.
8. Building custom decorators.
9. Implementing retry mechanisms and TTL-based caching.
10. Using dependency injection for testable code.

# 🏁 Final Conclusion

These programming challenges demonstrate how Python functions can be applied to solve practical problems across different domains, including finance, healthcare, e-commerce, communication systems, and API management.

The programs progress from basic function parameters to advanced functional programming concepts such as closures, factory functions, decorators, caching, and dependency injection.

Together, these challenges provide a strong foundation for writing modular, reusable, flexible, and maintainable Python applications.