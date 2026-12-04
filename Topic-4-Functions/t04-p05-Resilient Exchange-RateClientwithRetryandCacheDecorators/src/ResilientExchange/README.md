# Retry Decorator and TTL Cache Using Closures

## 📌 Project Description

This Python program demonstrates the implementation of custom decorators using **closures and `functools.wraps`**.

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

- **Clock function:** Controls the current time and helps test cache expiration.
- **Sleep function:** Controls waiting between retry attempts without requiring actual delays.

### 5. `get_rate(currency)`

Simulates an exchange-rate API request.

The function fails twice and succeeds on the third attempt, returning `83.2`. Subsequent calls within the cache validity period return the cached result.

## 💻 Sample Input

```python
get_rate('USD')

# Call again after 10 seconds
get_rate('USD')
```

## 📤 Expected Output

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

## 🚀 How to Run

1. Install Python 3.
2. Save the program in a file named `retry_ttl_cache.py`.
3. Open the terminal in the project directory.
4. Run the following command:

```bash
python3 retry_ttl_cache.py
```

## 🌍 Real-World Applications

This implementation can be used in real-world applications such as:

- **Payment Gateways:** Retry failed payment service requests.
- **Weather Applications:** Cache weather API responses to reduce repeated requests.
- **Currency Conversion:** Cache exchange rates temporarily to avoid unnecessary API calls.
- **E-commerce Applications:** Handle temporary failures while communicating with external services.
- **Microservices:** Reduce repeated network requests and improve application efficiency.

## 🏁 Conclusion

This project demonstrates how custom decorators can improve code reusability and efficiency.

The retry decorator handles temporary failures, while the TTL cache avoids unnecessary repeated function executions. Dependency injection makes both decorators easier to test and maintain.