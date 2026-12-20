# Python File Handling and Error Handling

## 1. Writing data to a file

So far, the contacts dictionary existed only while the Python program was running. When the program stopped, the dictionary disappeared because it was stored in memory.

To keep the data even after the program closes, we can save it in a file. This is called **persistence**.

Python provides the `open()` function to work with files. For example:

```python
with open("contacts.txt", "w") as f:
    f.write("Amit: 9809089801\n")
    f.write("Priya: 8897898000\n")
```

Here:

- `contacts.txt` is the file name.
- `"w"` means write mode.
- `as f` gives the opened file a short name (`f`) that we can use.
- `f.write()` writes text into the file.
- `\n` moves the next text to a new line.

Run the program and Python creates the file if it does not already exist. The entries remain in the file even after the program stops. They will remain there until the file is deleted or its contents are changed.

This is the main purpose of file handling: **data can remain available after a program has finished running**. Databases provide persistence in a similar way.

## 2. Why use `with open()`?

When Python works with a file, it uses system resources to open and access it. Those resources should be released when the work is finished.

The `with` statement automatically closes the file when the indented block ends:

```python
with open("data.txt", "w") as f:
    f.write("Hello")
```

This is safer than opening a file and remembering to close it manually.

You can also write code like this:

```python
f = open("data.txt", "w")
f.write("Hello")
f.close()
```

However, if an error occurs before `f.close()` runs, the file may remain open. That can leave resources occupied and cause problems if it happens repeatedly.

Using `with` helps ensure that the file is closed even if an error occurs inside the block. Therefore, it is the recommended approach.

## 3. Write mode replaces existing content

Be careful when using `"w"` mode.

```python
with open("data.txt", "w") as f:
    f.write("Hello World")
```

If `data.txt` already contains information, write mode **overwrites the existing content**. It does not simply add new text.

For example, if the file previously contained `Hello`, running the code above changes it to `Hello World`.

## 4. Reading a file

To read a file, open it in `"r"` mode:

```python
with open("data.txt", "r") as f:
    content = f.read()
    print(content)
```

`f.read()` reads the entire file and returns its content as a string.

You can also read the file one line at a time:

```python
with open("data.txt", "r") as f:
    for line in f:
        print(line.strip())
```

The `strip()` method removes leading and trailing whitespace, including the newline character at the end of a line.

This is useful when a file contains multiple records and you want to process each record separately.

## 5. Reading all lines into a list

Python also provides `readlines()`:

```python
with open("data.txt", "r") as f:
    lines = f.readlines()

print(lines)
```

`readlines()` returns a list in which each item represents a line from the file.

You can access individual items by their index, such as `lines[0]` or `lines[1]`. Remember that list indexing starts at zero.

Choose the reading method according to what you need:

- `read()` — read the whole file as one string.
- `readline()` — read one line.
- `readlines()` — read all lines into a list.
- `for line in f` — process the file line by line.

For many data files, processing one line at a time is useful because each line may represent a separate record.

## 6. File modes: read, write, and append

The main file modes covered in this lesson are:

| Mode | Purpose | What happens to existing content? |
|---|---|---|
| `"r"` | Read a file | Preserved |
| `"w"` | Write to a file | Replaced |
| `"a"` | Append to a file | Preserved; new content is added at the end |
| `"r+"` | Read and write | Preserved; allows both operations |

The default mode is read mode.

Use append mode when you want to add new records without deleting the existing ones.

For example:

```python
with open("contacts.txt", "a") as f:
    f.write("Rahul: 1231231231\n")
```

If the file already contains Amit and Priya, Rahul's information is added after them.

This solves the problem caused by write mode, which would otherwise replace the earlier contacts.

## 7. Working with CSV files

CSV stands for **Comma-Separated Values**. It is a common format for storing tabular data.

For example, a `students.csv` file might contain:

```text
name,marks,city
Amit,85,Pune
Priya,92,Mumbai
Rahul,88,Delhi
```

You can create this file using write mode:

```python
with open("students.csv", "w") as f:
    f.write("name,marks,city\n")
    f.write("Amit,85,Pune\n")
    f.write("Priya,92,Mumbai\n")
```

To add another student without replacing the existing records, use append mode:

```python
with open("students.csv", "a") as f:
    f.write("Rahul,88,Delhi\n")
```

Now the file contains the header and all three student records.

Be consistent with commas and spaces when writing CSV data. Extra spaces can make later processing less convenient.

## 8. Reading and parsing CSV data manually

A simple way to read a CSV file is to split each line at the commas:

```python
with open("students.csv", "r") as f:
    header = f.readline().strip().split(",")
    print(header)

    for line in f:
        values = line.strip().split(",")
        print(values)
```

What happens here?

1. `readline()` reads the first line, which contains the column names.
2. `strip()` removes the newline and surrounding whitespace.
3. `split(",")` separates the line wherever a comma appears.
4. The remaining lines are processed one by one.

The header becomes:

```python
["name", "marks", "city"]
```

Each student row becomes a list of values.

You can then turn those values into dictionaries and store them in a list:

```python
students = []

with open("students.csv", "r") as f:
    header = f.readline().strip().split(",")

    for line in f:
        values = line.strip().split(",")

        student = {
            "name": values[0],
            "marks": values[1],
            "city": values[2]
        }

        students.append(student)

print(students)
```

The result is a list of dictionaries, similar to:

```python
[
    {"name": "Amit", "marks": "85", "city": "Pune"},
    {"name": "Priya", "marks": "92", "city": "Mumbai"},
    {"name": "Rahul", "marks": "88", "city": "Delhi"}
]
```

Once the data is in a Python list of dictionaries, you can use the Python concepts you have already learned. For example, you can loop through the students and find the highest marks.

This demonstrates an important workflow:

1. Read data from a file.
2. Convert it into a Python data structure.
3. Process or analyse the data.
4. Save the result if needed.

For real projects, Python's built-in `csv` module is usually a better choice than manually splitting lines. It handles CSV formatting more reliably, including cases where values contain commas.

## 9. Reusing code through functions and modules

As your programs become larger, you should avoid repeating the same file-processing code everywhere.

You can place repeated operations inside functions. For example, one function can read student records and another can save them.

You can also organize reusable functions into your own modules so that other parts of your project or your team can use them.

Python already provides modules for common tasks. For example, the `csv` module handles CSV files, and the `json` module handles JSON data.

Using an existing library saves time. However, if your project needs behaviour that the library does not provide, you can write your own functions and utilities.

## 10. Working with JSON files

JSON is a common format for storing structured data. It is especially useful when working with dictionaries, lists, APIs, and applications.

Python provides a built-in `json` module.

```python
import json
```

Suppose you have a contacts dictionary:

```python
contacts = {
    "Amit": "9878767654",
    "Rahul": "1231231232"
}
```

You can save it to a JSON file using `json.dump()`:

```python
with open("contacts.json", "w") as f:
    json.dump(contacts, f, indent=2)
```

- `json.dump()` writes Python data into a JSON file.
- `contacts` is the data being saved.
- `f` is the opened file.
- `indent=2` makes the JSON easier to read by adding indentation.

To load the data later, use `json.load()`:

```python
with open("contacts.json", "r") as f:
    contacts = json.load(f)

print(contacts)
```

The JSON module converts the saved JSON data back into Python data structures.

## 11. Creating reusable load and save functions

Instead of writing the same JSON operations repeatedly, create functions:

```python
import json

def load_contacts():
    try:
        with open("contacts.json", "r") as f:
            return json.load(f)
    except FileNotFoundError:
        return {}

def save_contacts(contacts):
    with open("contacts.json", "w") as f:
        json.dump(contacts, f, indent=2)
```

You can now use these functions in your program:

```python
contacts = load_contacts()

contacts["Amit"] = "9878767654"

save_contacts(contacts)
```

The first function loads existing contacts. If the file does not exist, it returns an empty dictionary. The second function saves the updated dictionary.

This is a simple example of how a program can keep its data between runs.

JSON files are useful for many applications. Databases often store or exchange structured data in formats that resemble JSON. Working with JSON gives you a basic understanding of how structured data is stored and transferred.

## 12. Quick review of file handling

The key ideas from this section are:

- Data stored only in variables, lists, or dictionaries in memory is lost when the program ends.
- Files allow data to persist after the program closes.
- Use `with open(...)` to work with files safely.
- Use `"r"` to read, `"w"` to write or replace content, and `"a"` to append.
- Use `read()`, `readline()`, and `readlines()` according to your needs.
- CSV files store tabular data; the `csv` module can help process them.
- JSON files store structured data; use `json.dump()` and `json.load()`.
- Convert file data into Python lists or dictionaries to process it using normal Python logic.

Practise by reading files, changing the data, calculating results, and saving the output. For example, try loading records for 1,000 students and finding the student with the highest marks.

## 13. File-handling assignments

### Assignment 1: CSV Writer

Create a CSV file containing records such as student names, marks, and cities.

Write the header first, then add several student records. Display the resulting data.

### Assignment 2: Expense Tracker with Persistence

Build a menu-driven expense tracker that saves its data in a JSON file.

It should allow the user to:

- Add an expense.
- View all expenses.
- View expenses by category.
- Show total spending.
- Save and exit.

When the program starts, load existing expenses from the JSON file if it exists.

Do not use write mode to load the file, because `"w"` would erase the existing data. Load it in read mode, and save updated data when required.

For example, a user might add:

- 250 — Food — Lunch
- 1,200 — Travel — Cab

The program should store the expenses and calculate the total spending.

### Assignment 3: Log File Analyzer

Build a program that reads a log file and creates a summary report.

A log file records events that happen inside an application. For example, it may record:

- A user successfully logging in.
- A warning.
- An application error.
- A database timeout.

Logs are important in real software systems. Imagine an application with 100,000 users. If the application fails for 100 users, developers need evidence to understand what went wrong.

They inspect the logs to determine whether the issue came from the code, configuration, data, or another part of the system.

Your analyzer should:

- Read the log file.
- Count the `INFO`, `WARNING`, and `ERROR` entries.
- Display every error with its timestamp.
- Identify the hour in which the most errors occurred.

This is a practical, production-related exercise. Give it a serious attempt. It combines file reading, string processing, loops, dictionaries, and data analysis.

## 14. Introduction to error handling

Now consider a simple calculator.

The program asks the user for two numbers and an operation:

```python
num1 = float(input("Enter the first number: "))
num2 = float(input("Enter the second number: "))
operation = input("Enter an operation (+ or /): ")

if operation == "+":
    print(num1 + num2)
elif operation == "/":
    print(num1 / num2)
```

This works when the user enters valid numbers and a supported operation.

But what happens if the user enters `hello` instead of a number?

Python cannot convert `"hello"` into a float, so it raises a `ValueError` and the program stops.

This is an example of a program crash. The program expected a number, but it received text that could not be converted.

In real software development, you cannot assume that every user will enter the correct information. Users may enter unexpected values, files may be missing, and other problems may occur.

A developer's job is not only to write code that works in ideal conditions. The developer must also prepare the program to deal with errors without crashing unexpectedly.

## 15. Why error handling matters

Imagine an online service used by thousands of people. If unexpected input causes the application to stop working, users may lose access to the service.

A program should anticipate possible problems and respond in a controlled way.

For example:

- If the user enters text instead of a number, handle the `ValueError`.
- If a file does not exist, handle the `FileNotFoundError`.
- If a dictionary key does not exist, handle the `KeyError`.
- If the program tries to divide by zero, handle the relevant division error.

The exact response depends on the situation. The important point is to prevent unexpected errors from causing an uncontrolled failure.

## 16. Examples of common errors

### ValueError

This can happen when a value has the wrong form for an operation:

```python
number = float("hello")
```

Python raises a `ValueError` because `"hello"` cannot be converted into a number.

### FileNotFoundError

This happens when you try to open a file that does not exist:

```python
with open("missing.csv", "r") as f:
    print(f.read())
```

Python raises a `FileNotFoundError`.

### KeyError

This happens when you try to access a dictionary key that is not present:

```python
contacts = {
    "Amit": "9877899871",
    "Priya": "9877899872"
}

name = input("Whose number do you want? ")
print(contacts[name])
```

If the user enters `Amit`, the program prints Amit's number.

If the user enters `Rahul`, the dictionary does not contain that key, so Python raises a `KeyError`.

These examples show that different operations can produce different types of errors.

## 17. What comes next?

The next topic is how to catch and handle these errors so that a program can respond gracefully instead of crashing.

The lesson will explore how to identify possible errors, handle them appropriately, and keep the program operating safely when users provide unexpected input or when files and dictionary keys are unavailable.