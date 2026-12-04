# Unit Conversion Module Using Python Packages

## 📌 Project Description

This Python program demonstrates how to create a reusable unit conversion module using Python packages and module execution.

It contains two conversion functions: `km_to_miles()` for converting kilometers into miles and `kg_to_lb()` for converting kilograms into pounds.

The program uses module-level constants to store conversion rates and implements a `main()` function to handle command-line arguments.

It also uses the `if __name__ == "__main__"` guard to ensure that the program executes only when the module is run directly, preventing unwanted output when imported into another Python file.

## 🎯 Key Features

- **Module Constants:** Stores conversion factors as reusable constants.
- **Kilometer Conversion:** Converts kilometers into miles.
- **Kilogram Conversion:** Converts kilograms into pounds.
- **Reusable Functions:** Separates conversion logic into independent functions.
- **Command-Line Arguments:** Accepts values and units through the terminal.
- **Main Function:** Handles input processing and displays conversion results.
- **Main Guard:** Uses `if __name__ == "__main__"` to control program execution.
- **Python Packages:** Organizes the module inside a `logistics` package.
- **Formatted Output:** Displays conversion results rounded to two decimal places.

## 📂 Project Structure

```text
PythonProject/
│
└── logistics/
    ├── __init__.py
    └── units.py
```

### 1. `__init__.py`

An empty initialization file that identifies the `logistics` directory as a Python package.

### 2. `units.py`

Contains the conversion constants and functions.

**Constants:**

- `KM_TO_MILES = 0.621371`
- `KG_TO_LB = 2.20462`

**Functions:**

- `km_to_miles(km)`: Converts kilometers into miles.
- `kg_to_lb(kg)`: Converts kilograms into pounds.
- `main()`: Reads command-line arguments, performs the appropriate conversion, and displays the result.

## 📐 Conversion Formulas

**Kilometers to Miles**

```text
Miles = Kilometers × 0.621371
```

**Kilograms to Pounds**

```text
Pounds = Kilograms × 2.20462
```

## 💻 Sample Input

```bash
python -m logistics.units 5 km
```

## 📤 Sample Output

```text
3.11 miles
```

### Additional Example

**Input:**

```bash
python -m logistics.units 10 kg
```

**Output:**

```text
22.05 pounds
```

## 🔄 How It Works

1. The program defines conversion constants at the module level.
2. The `km_to_miles()` function multiplies the given kilometer value by the kilometer-to-mile conversion factor.
3. The `kg_to_lb()` function multiplies the given kilogram value by the kilogram-to-pound conversion factor.
4. The `main()` function reads the input value and unit from command-line arguments using `sys.argv`.
5. It checks the supplied unit and calls the appropriate conversion function.
6. The result is displayed using an f-string with two decimal places.
7. The `if __name__ == "__main__"` condition ensures that `main()` executes only when the module is run as a program.

## 🧠 Concepts Covered

- Python Modules
- Python Packages
- Module-Level Constants
- User-Defined Functions
- Code Reusability
- Command-Line Arguments (`sys.argv`)
- Main Function
- Main Execution Guard (`if __name__ == "__main__"`)
- Module Importing
- Conditional Statements
- Arithmetic Operations
- F-Strings
- Number Formatting
- Module Execution Using `-m`

## 🚀 How to Run

1. Install Python 3.
2. Create a project directory named `PythonProject`.
3. Inside it, create a folder named `logistics`.
4. Create an empty `__init__.py` file inside the `logistics` folder.
5. Create `units.py` and add the program code.
6. Open the terminal in the `PythonProject` directory.
7. Execute the following command:

```bash
python3 -m logistics.units 5 km
```

**Important:** Run the command from the parent directory containing the `logistics` package.

## 📦 Importing the Module

The conversion functions can also be imported into another Python file.

Example:

```python
from logistics.units import km_to_miles, kg_to_lb

print(km_to_miles(5))
print(kg_to_lb(10))
```

Importing the module does not execute `main()` or print any output because of the main guard.

## 🌍 Industry Applications

This logic can be used in:

- Logistics and transportation applications.
- Shipping and delivery management systems.
- Warehouse management software.
- Travel and distance calculation applications.
- Fitness and weight tracking applications.
- International measurement conversion tools.

## 🏁 Conclusion

This project demonstrates how Python modules and packages can be used to organize reusable conversion functions.

It also explains the importance of the `if __name__ == "__main__"` guard, which allows a Python file to work both as an independently executable program and as an importable module without producing unwanted output.

## 📚 Learning Outcome

Understanding Python modules, packages, module constants, command-line arguments, reusable functions, and the main execution guard. These concepts help develop organized, modular, and maintainable Python applications.