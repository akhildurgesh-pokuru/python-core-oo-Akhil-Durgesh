
def convert(amount, from_cur='USD', to_cur='INR', rates=None, *, fee_pct=0.0):

    # Default currency exchange rates
    if rates is None:
        rates = {
            ('USD', 'INR'): 83.0,
            ('INR', 'USD'): 1 / 83.0
        }

    # Get the exchange rate
    rate = rates[(from_cur, to_cur)]

    # Calculate converted amount
    converted = amount * rate

    # Apply service fee
    converted = converted * (1 - fee_pct / 100)

    # Return amount rounded to 2 decimal places
    return round(converted, 2)


# Function calls
print(f"{convert(100):.2f}")
print(f"{convert(100, fee_pct=1.5):.2f}")
