
def paymentEvent(event_id, amount, currency):
    print("Event ID: Expected Str, got ",type(event_id))
    print("Amount: Expected int, got",type(amount))
    print("Currency: Expected IND or USD, got",currency)


paymentEvent(123, "500", "EUR")