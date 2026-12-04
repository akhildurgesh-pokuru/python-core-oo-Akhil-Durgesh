# Currency Converter with Optional Service Fee – Python

## Project Description

This Python program converts an amount from one currency to another using predefined exchange rates. It also supports an optional service fee charged by a payment partner.

The program uses a Python function with default arguments and keyword-only arguments to make currency conversion flexible and reusable.

## Key Features

- **Currency Conversion:** Converts an amount from a source currency to a target currency using exchange rates.
- **Default Arguments:** Uses USD as the default source currency and INR as the default target currency.
- **Default Exchange Rate:** Uses 83.0 as the default USD-to-INR exchange rate.
- **Custom Rate Table:** Accepts a user-defined dictionary containing currency exchange rates.
- **Optional Service Fee:** Applies a percentage-based service fee when specified.
- **Keyword-only Argument:** Uses `*` to ensure that `fee_pct` must be passed using its parameter name.
- **Rounding:** Returns the converted amount rounded to two decimal places.

## Function Definition

```python
def convert(amount, from_cur='USD', to_cur='INR',
            rates=None, *, fee_pct=0.0):
```

## Sample Input

```python
convert(100)

convert(100, fee_pct=1.5)
```

## Sample Output

```text
8300.00
8175.50
```

## How It Works

1. The `convert()` function accepts the amount, source currency, target currency, exchange rate dictionary, and optional service fee.
2. If no custom exchange rate dictionary is provided, the program uses the default exchange rate table.
3. It retrieves the appropriate exchange rate using the source and target currency codes.
4. It multiplies the input amount by the exchange rate to calculate the converted amount.
5. If a service fee is specified, it deducts the fee percentage from the converted amount.
6. Finally, it rounds the result to two decimal places and returns the converted amount.

## Concepts Used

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

## Industry Application

This logic can be used in:

- International travel booking platforms.
- Online payment gateways.
- Foreign currency conversion systems.
- International e-commerce applications.
- Banking and financial transaction systems.

## Conclusion

This program demonstrates how Python functions with default and keyword-only arguments can simplify currency conversion operations. It also shows how dictionaries can store exchange rates and how optional service fees can be applied to converted amounts.

## Learning Outcome

Understanding Python function parameters, default values, keyword-only arguments, dictionary-based data handling, and percentage calculations. These concepts help develop reusable and flexible financial applications.