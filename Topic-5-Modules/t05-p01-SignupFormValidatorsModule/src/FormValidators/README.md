# User Signup Validation System Using Python Modules

## 📌 Project Description

This Python project demonstrates a modular user signup validation system using separate Python files.

It consists of two modules: `validators.py`, which contains reusable email and password validation functions, and `signup.py`, which imports these functions and combines their validation results.

The program checks whether an email address is valid and whether a password satisfies the required security conditions before returning the signup result.

## 🎯 Key Features

- **Email Validation:** Checks whether the provided email follows a basic email address format.
- **Password Strength Validation:** Ensures the password satisfies the required security conditions.
- **Minimum Password Length:** Requires at least 8 characters.
- **Uppercase Validation:** Requires at least one uppercase letter.
- **Digit Validation:** Requires at least one numeric digit.
- **Symbol Validation:** Requires at least one special character.
- **Modular Programming:** Separates validation logic into an independent Python module.
- **Module Importing:** Uses Python's `import` statement to reuse validation functions.
- **Combined Validation:** Returns all validation errors in a single dictionary.

## 📂 Project Structure

```text
SignupValidation/
│
├── validators.py
│
└── signup.py
```

### 1. `validators.py`

Contains two reusable validation functions:

**`is_valid_email(text)`**

- Accepts an email address as input.
- Uses a regular expression to check the email format.
- Returns `True` if the format is valid; otherwise, returns `False`.

**`is_strong_password(text)`**

- Accepts a password as input.
- Checks whether it contains at least 8 characters.
- Checks for at least one uppercase letter.
- Checks for at least one digit.
- Checks for at least one special symbol.
- Returns `True` if all conditions are satisfied; otherwise, returns `False`.

### 2. `signup.py`

Imports the validation functions from `validators.py` and implements the main signup function.

**`signup(email, password)`**

- Accepts an email address and password.
- Calls the email validation function.
- Calls the password validation function.
- Collects validation errors in a list.
- Returns a dictionary containing the signup status and errors.

## 💻 Sample Input

```python
signup('asha@x.com', 'Passw0rd!')

signup('asha', 'abc')
```

## 📤 Sample Output

```python
{'ok': True, 'errors': []}

{'ok': False, 'errors': ['invalid_email', 'weak_password']}
```

## 🔄 How It Works

1. The `signup()` function receives an email and password.
2. It calls `is_valid_email()` from the imported `validators` module.
3. If the email is invalid, it adds `invalid_email` to the errors list.
4. It calls `is_strong_password()` to verify the password requirements.
5. If the password is weak, it adds `weak_password` to the errors list.
6. The function checks whether the errors list is empty.
7. If there are no errors, it returns `True` for the `ok` field.
8. Otherwise, it returns `False` along with all identified validation errors.

## 🧠 Concepts Covered

- Python Modules
- Module Importing
- Code Reusability
- Modular Programming
- User Input Validation
- Python Functions
- Regular Expressions (`re` module)
- Conditional Statements
- Lists and Dictionaries
- Boolean Return Values
- String Handling

## 🚀 How to Run

1. Install Python 3.
2. Create a project folder named `SignupValidation`.
3. Create two Python files: `validators.py` and `signup.py`.
4. Add the respective program code to each file.
5. Open the terminal inside the project directory.
6. Execute the following command:

```bash
python3 signup.py
```

**Note:** Both Python files must be present in the same directory for the import to work correctly.

## 🌍 Industry Applications

This validation logic can be used in:

- User registration systems.
- E-commerce account creation.
- Banking application signup pages.
- Employee management portals.
- Online learning platforms.
- Web application authentication systems.

## 🏁 Conclusion

This project demonstrates how Python modules can be used to organize code into separate files and reuse functions across different programs.

By separating validation logic from signup processing, the application becomes easier to maintain, test, and extend.

## 📚 Learning Outcome

Understanding Python modules, importing functions, regular expressions, modular programming, input validation, and reusable functions. These concepts are useful when developing structured applications with multiple Python files.