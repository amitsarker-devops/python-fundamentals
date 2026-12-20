# Python Errors and Exception Handling

## 1. Error vs Bug

**Error:** An issue that Python encounters while executing code and cannot handle.

Examples:

- `ValueError`: Invalid value provided.
- `FileNotFoundError`: Requested file does not exist.
- `KeyError`: Requested dictionary key does not exist.

**Bug:** A mistake in the program's logic written by the developer.

Example:

- You want to apply a 20% discount but write `0.02` instead of `0.2`.
- Python executes the code, but the result is incorrect.

**Remember:**

- Error = Python cannot perform an operation.
- Bug = Your program logic is incorrect.

## 2. Common Python Errors

Python has many built-in exceptions. You don't need to memorize all of them.

### Tier 1 – Very Common

- `SyntaxError`: Incorrect Python syntax.
- `NameError`: Using a variable that is not defined.
- `TypeError`: Performing an operation on an incompatible data type.
- `ValueError`: Providing an invalid value.

### Tier 2 – Common

- `KeyError`: Accessing a dictionary key that does not exist.
- `IndexError`: Accessing a list index outside its range.
- `FileNotFoundError`: Trying to open a file that does not exist.
- `ZeroDivisionError`: Dividing a number by zero.

### Other Common Errors

- `AttributeError`: Using an attribute or method that an object does not have.
- `ImportError`: Unable to import something.
- `ModuleNotFoundError`: Required module cannot be found.

### Python Exception Hierarchy

Python exceptions follow a hierarchy:

- `BaseException`
  - `Exception`
    - `ValueError`
    - `TypeError`
    - `KeyError`
    - `IndexError`
    - `FileNotFoundError`
    - `ZeroDivisionError`
    - `AttributeError`
    - `NameError`
    - And many more.

The tiers above are only learning categories, not official Python classifications.

## 3. How to Understand Errors

You don't need to memorize every error.

When an error occurs:

1. Read and understand the error message.
2. Ask an AI tool to explain the error and identify the problem.
3. Check the official Python documentation.
4. Search Google for additional explanations if needed.

**Important:** Don't just fix errors. Understand why they happen.

With practice, you will recognize common errors and know how to handle them.

## 4. Exception Handling: try and except

Sometimes an error can stop your entire program.

Python provides `try` and `except` to handle exceptions and prevent unexpected program termination.

### Basic Example

```
try:
    num = int(input("Enter a number: "))
    print("Your number is:", num)

except ValueError:
    print("This is not a number. Please enter a number.")
```

- `try`: Contains code that might produce an error.
- `except`: Runs when the specified exception occurs.

If the code inside `try` works, Python skips `except`.

If a `ValueError` occurs, Python executes the `except` block.

## 5. Handling Multiple Exceptions

You can handle different errors separately.

```
try:
    num = int(input("Enter a number: "))
    print(10 / num)

except ValueError:
    print("Please enter a valid number.")

except ZeroDivisionError:
    print("Division by zero is not allowed.")
```

Each exception has its own handling logic.

**Important:** When an exception occurs, Python executes the matching `except` block and exits the `try` block. It does not return to the remaining statements inside `try`.

## 6. Why Specific Exception Handling Matters

Avoid using a generic exception handler when you know which errors might occur.

Bad practice:

```
try:
    num = int(input("Enter a number: "))

except:
    print("Something went wrong.")
```

This is called a **bare except**. It catches almost every exception, including interruptions such as `KeyboardInterrupt`.

Another broad approach:

```
try:
    num = int(input("Enter a number: "))

except Exception:
    print("Something went wrong.")
```

This is better than a bare `except`, but it still does not tell you exactly what went wrong.

**Best practice: Handle specific exceptions whenever possible.**

```
try:
    num = int(input("Enter a number: "))

except ValueError:
    print("Invalid input. Please enter a number.")
```

This makes debugging and troubleshooting easier.

## 7. Using else with try and except

The `else` block executes only when no exception occurs inside `try`.

```
try:
    num = int(input("Enter a number: "))

except ValueError:
    print("Invalid input.")

else:
    print("Square:", num ** 2)
```

Execution:

- Valid input → `else` executes.
- Invalid input → `except` executes.
- `else` does not execute if an exception occurs.

## 8. Using finally

The `finally` block always executes, whether an exception occurs or not.

```
try:
    file = open("data.txt", "r")
    content = file.read()

except FileNotFoundError:
    print("File not found.")

finally:
    print("This will always execute.")
```

The `finally` block is useful for cleanup operations, such as closing files and releasing resources.

## 9. Complete Exception Handling Structure

Python supports four important parts:

```
try:
    # Code that might produce an error

except ValueError:
    # Handle ValueError

except ZeroDivisionError:
    # Handle ZeroDivisionError

else:
    # Execute if no exception occurs

finally:
    # Always execute
```

### Remember

| Block     | When does it execute?            |
| --------- | -------------------------------- |
| `try`     | Executes the main code           |
| `except`  | When a matching exception occurs |
| `else`    | When no exception occurs         |
| `finally` | Always executes                  |

## Key Takeaways

1. Understand the difference between errors and bugs.
2. Learn common Python exceptions through practice, not memorization.
3. Read error messages instead of ignoring them.
4. Use `try` and `except` to handle exceptions.
5. Handle specific exception types whenever possible.
6. Use `else` for code that should run only when no exception occurs.
7. Use `finally` for cleanup operations.
8. Exception handling prevents unexpected crashes, but it does not automatically fix incorrect program logic.

**Remember:** Your goal is not just to prevent errors. Your goal is to understand what went wrong and handle it correctly.