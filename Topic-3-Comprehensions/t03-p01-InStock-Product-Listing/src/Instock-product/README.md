# Store Inventory – Out-of-Stock Item Identification

## Project Description

This Python program identifies items that are out of stock in a store using a list of dictionaries and list comprehension.

- **Store:** Contains a list of items with their names and available stock quantities.
- **Item Details:** Each item is stored as a dictionary containing two keys: `name` and `stock`.
- **Stock Checking:** Uses list comprehension to iterate through the store items and check whether the stock quantity is equal to 0.
- **Filtering:** Selects only the items whose stock is 0.
- **Uppercase Conversion:** Converts the names of out-of-stock items into uppercase using the `upper()` method.
- **Final Output:** Prints the names of all out-of-stock items.

## Sample Output

```text
['WEBCAM']
```

## Concepts Used

- Python Lists
- Dictionaries
- List Comprehension
- Conditional Statements (`if`)
- Dictionary Key Access
- String Methods (`upper()`)

## Conclusion

This program demonstrates how list comprehension can be used to filter out-of-stock products from store inventory efficiently. It checks the stock quantity of each item and displays the names of unavailable products in uppercase.