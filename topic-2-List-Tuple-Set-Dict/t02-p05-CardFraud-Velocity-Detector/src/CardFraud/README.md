# Credit Card Fraud Detection Using Sliding Windows

## Project Description

**Industry Scenario:** A payments company monitors card transactions to identify suspicious activities based on transaction frequency and device usage.

- **Transactions:** Contains transaction ID, card ID, device ID, and timestamp.
- **Velocity Detection:** Uses a dictionary of deques to store transactions for each card and checks whether more than 3 transactions occur within 60 seconds.
- **Device Hopping Detection:** Uses sets and dictionaries to track distinct devices used by each card within a 10-minute (600 seconds) window.
- **Sliding Window:** Removes expired transactions from the deque when they fall outside the specified time limits.
- **Threshold:** Sets the transaction threshold to more than 3 transactions within 60 seconds and 3 or more distinct devices within 10 minutes.
- **Alert Generation:** Emits the first transaction that violates each rule and identifies it as either `VELOCITY` or `DEVICE_HOPPING`.
- **Duplicate Prevention:** Uses sets to ensure that each card generates only one alert for each rule.
- **Final Output:** Prints the transaction ID and corresponding fraud detection alert.

## Sample Output

```text
[('T4', 'VELOCITY'), ('T7', 'DEVICE_HOPPING')]
```

## Concepts Used

- Python Dictionaries (`defaultdict`)
- Deque (`collections.deque`)
- Sets
- Sliding Window Technique
- Nested Dictionaries
- Conditional Statements
- Sorting and Lambda Functions
- Queue Operations (`append()`, `popleft()`)

## Conclusion

This program demonstrates a basic real-time credit card fraud detection approach using sliding windows and efficient data structures. It identifies suspicious transaction patterns by monitoring transaction frequency and distinct device usage within predefined time intervals.