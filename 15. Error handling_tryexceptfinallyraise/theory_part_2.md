# Python Error Handling – Advanced Concepts

## 1. The `finally` Block

The `finally` block always executes, regardless of whether an exception occurs or the `try` block succeeds.

Use `finally` when you need to perform an operation that must happen in every situation.

**Common use cases:**

- Closing files.
- Releasing resources.
- Cleaning up temporary objects.
- Preventing resource leaks.

```
try:
    file = open("data.txt", "r")
    content = file.read()

except FileNotFoundError:
    print("File not found.")

finally:
    print("Operation completed.")
```

The `finally` block runs even if an exception occurs.

## 2. When to Use `else`

The `else` block executes only when the `try` block completes successfully without raising an exception.

A good practice is to keep only potentially failing operations inside `try`. Put the remaining operations in `else`.

This makes your code easier to understand and prevents unrelated errors from being caught accidentally.

```
try:
    number = int(input("Enter a number: "))

except ValueError:
    print("Please enter a valid number.")

else:
    print("You entered:", number)

finally:
    print("Program completed.")
```

## 3. Using `try`, `except`, `else`, and `finally` Together

Let's build a simple division calculator.

```
try:
    number = int(input("Enter a number: "))

except ValueError:
    print("That is not a valid number.")

else:
    try:
        result = 100 / number

    except ZeroDivisionError:
        print("Cannot divide by zero.")

    else:
        print("Result:", result)

finally:
    print("Calculation completed.")
```

**Execution flow:**

- If the input is not a number, `ValueError` is handled.
- If the number is zero, `ZeroDivisionError` is handled.
- If everything succeeds, the result is printed.
- The `finally` block always executes.

## 4. Raising Exceptions Manually

Python automatically raises exceptions when something goes wrong. However, sometimes you need to raise an exception yourself when an input or operation violates your requirements.

Use the `raise` keyword.

```
def set_age(age):
    if age < 0:
        raise ValueError("Age cannot be negative.")

    if age > 150:
        raise ValueError("Age cannot be greater than 150.")

    return age


age = set_age(25)
print(age)
```

If someone passes `-5`, Python raises a `ValueError`.

If someone passes `178`, Python also raises a `ValueError`.

This is useful when creating functions or libraries that other developers will use. Your function can notify the caller that the supplied input is invalid.

## 5. Handling Manually Raised Exceptions

You can catch exceptions raised by your own functions using `try` and `except`.

```
def set_age(age):
    if age < 0:
        raise ValueError("Age cannot be negative.")

    if age > 150:
        raise ValueError("Age cannot be greater than 150.")

    return age


try:
    user_age = int(input("Enter your age: "))
    age = set_age(user_age)

    print("Age:", age)

except ValueError as e:
    print("Error:", e)
```

Here, two things can raise a `ValueError`:

1. `int()` can raise an exception if the input is not a valid integer.
2. `set_age()` can raise an exception if the age is outside the accepted range.

Both are handled by the same `except` block.

**Important:** Use `raise` to report an invalid condition. Use `return` to return a valid result. They serve different purposes.

## 6. EAFP vs. LBYL

These are two common programming approaches to handling potential errors.

### EAFP – Easier to Ask Forgiveness Than Permission

Instead of checking everything beforehand, perform the operation and handle the exception if it fails.

```
try:
    with open("data.txt", "r") as file:
        content = file.read()

except FileNotFoundError:
    print("File not found.")

except PermissionError:
    print("Permission denied.")
```

You attempt to open and read the file. If something goes wrong, you handle the exception.

### LBYL – Look Before You Leap

Check whether an operation is safe before performing it.

```
import os

file_name = "data.txt"

if os.path.exists(file_name) and os.access(file_name, os.R_OK):
    with open(file_name, "r") as file:
        content = file.read()
else:
    print("File does not exist or cannot be read.")
```

You check the file's existence and readability before opening it.

### Which Approach Should You Use?

Python commonly favors EAFP.

However, both approaches have their uses:

| EAFP                                  | LBYL                                          |
| ------------------------------------- | --------------------------------------------- |
| Attempt the operation first.          | Check conditions first.                       |
| Handle exceptions if something fails. | Avoid operations when conditions are not met. |
| Common in Python code.                | Useful when preliminary checks make sense.    |
| Uses `try` and `except`.              | Uses conditions such as `if`.                 |

One limitation of LBYL is that conditions can change between checking and performing an operation. This can lead to race conditions.

---

# Python Error Handling Assignments

Practice the following three assignments to strengthen your understanding.

## Bronze: Crash-Proof Calculator

Build a calculator that supports basic arithmetic operations.

Requirements:

- Support addition, subtraction, multiplication, and division.
- Handle division by zero.
- Handle non-numeric input.
- Use a loop to ask for input again when an error occurs.
- Allow a maximum of five retries.
- Stop asking for input after the retry limit is reached.

## Silver: Configuration Reader

Build a function that reads a JSON configuration file and always returns a usable configuration.

Requirements:

- Create a default configuration.
- Read configuration from a JSON file.
- Handle `FileNotFoundError`.
- Handle invalid JSON and display a warning.
- Fill missing keys with default values.
- Replace values with incorrect data types using defaults.

For example, if a numeric value is expected but the configuration contains a string, replace it with the default value.

## Gold: Data Validation Framework

Build a data validation framework using a schema.

The schema should define:

- Field names.
- Expected data types.
- Whether a field is required.
- Minimum and maximum values.
- Minimum and maximum string lengths.

Create a `validate()` function that checks a dictionary against the schema and returns a list of validation errors.

Define custom exceptions:

- `ValidationError`
- `MissingFieldError`
- `TypeMismatchError`

This assignment combines many Python concepts and is a good exercise in writing modular, maintainable code.

---

# Learning Roadmap

## Part 1: Python Fundamentals

You have covered:

- Variables and data types.
- Loops and functions.
- Data structures: lists, dictionaries, tuples, and sets.
- File handling.
- Reading and writing data.
- Error and exception handling.

You can now write scripts and functional Python programs.

## Part 2: Object-Oriented Programming

Next, you will learn:

- Classes and objects.
- Inheritance.
- Polymorphism.
- How to combine data and functions inside objects.
- Modules and packages.
- Installing libraries with `pip`.
- Creating virtual environments.
- Organizing code across multiple files.

The goal is to write professionally structured Python code that other developers can understand, maintain, and work with.

## Part 3: Building a Real Application

You will build a complete application from scratch.

Topics will include:

- Understanding the problem statement.
- Software Development Life Cycle (SDLC).
- Planning and designing software.
- Building a backend and frontend.
- Decorators and generators when needed.
- Using AI tools during development.
- Building and deploying a working application.

The goal is to finish with a real deployed project that you can demonstrate.

## Final Advice

Before starting Part 2:

1. Complete all Part 1 assignments.
2. Start with Bronze.
3. Attempt Silver.
4. Work towards Gold.
5. Move forward when you can solve the Gold assignment comfortably.

If an assignment is unclear, make reasonable assumptions and ask questions when needed. You can also use AI tools to clarify requirements and improve your implementation.

Remember: the goal is not simply to write a few lines of code. The goal is to become a good developer and engineer.

**Code, break, debug, and repeat.**