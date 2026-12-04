
import time
from functools import wraps


# Decorator factory for retrying failed function calls
def retry(times=3, sleep_func=time.sleep):

    def decorator(func):

        @wraps(func)
        def wrapper(*args, **kwargs):

            for attempt in range(1, times + 1):
                try:
                    return func(*args, **kwargs)

                except Exception:
                    print(f"attempt {attempt} failed")

                    if attempt == times:
                        raise

                    sleep_func(1)

        return wrapper

    return decorator


# Decorator factory for caching results with TTL
def ttl_cache(seconds=60, clock=time.time):

    def decorator(func):

        cache = {}

        @wraps(func)
        def wrapper(*args, **kwargs):

            key = (args, tuple(sorted(kwargs.items())))
            current_time = clock()

            if key in cache:
                result, timestamp = cache[key]

                if current_time - timestamp < seconds:
                    print(f"cache hit{result}")
                    return result

            result = func(*args, **kwargs)

            cache[key] = (result, current_time)

            return result

        return wrapper

    return decorator


# Count actual calls to the underlying function
underlying_calls = 0
failures = 2


@ttl_cache(seconds=60)
@retry(times=3)
def get_rate(currency):

    global underlying_calls, failures

    underlying_calls += 1

    if failures > 0:
        failures -= 1
        raise ValueError("API request failed")

    return 83.2


# First call: fails twice, succeeds on third attempt
print(get_rate('USD'))

# Second call: returns cached result
print(get_rate('USD'))

print("underlying calls =", underlying_calls)
