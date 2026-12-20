# **Python Study Notes: Comprehensions, Lambda,**`map()`**,**`filter()`**, and File Handling**

## **1. List Comprehensions**

A **list comprehension** is a shorter way to create a new list from an existing iterable, such as a list or range.

It can replace a traditional `for` loop that uses `append()`.

### **Traditional approach**

```python
marks = [85, 92, 67, 78, 95, 43, 88]

high_marks = []

for mark in marks:
    if mark > 80:
        high_marks.append(mark)

print(high_marks)
# [85, 92, 95, 88]
```


### **List comprehension approach**

```python
high_marks = [mark for mark in marks if mark > 80]

print(high_marks)
# [85, 92, 95, 88]
```

Both approaches produce the same result.

### **General syntax**

```python
new_list = [expression for item in iterable if condition]
```

| Part         | Meaning                                   |
| ------------ | ----------------------------------------- |
| `expression` | What you want to store in the new list    |
| `item`       | Current element                           |
| `iterable`   | Collection you want to loop through       |
| `condition`  | Optional condition for filtering elements |

### **Example 1: Square numbers**

```python
numbers = [1, 2, 3, 4, 5, 6]

squares = [n ** 2 for n in numbers]

print(squares)
# [1, 4, 9, 16, 25, 36]
```

### **Example 2: Convert names to uppercase**

```python
names = ["Amit", "Priya", "Rahul"]

upper_names = [name.upper() for name in names]

print(upper_names)
# ['AMIT', 'PRIYA', 'RAHUL']
```

### **Example 3: Get even numbers**

```python
evens = [n for n in range(100) if n % 2 == 0]

print(evens)
```

- `range(100)` generates numbers from 0 to 99.
- `%` is the modulus operator, which returns the remainder.
- `n % 2 == 0` checks whether a number is even.

## **2. Dictionary Comprehensions**

A dictionary comprehension creates a dictionary in a concise way.

### **Example 1: Convert parallel lists into a dictionary**

Suppose we have two lists:

```python
names = ["Amit", "Priya", "Rahul"]
marks = [88, 98, 68]
```

We want to create a dictionary where names are keys and marks are values.

First, understand `zip()`.

### **What is **`zip()`**?**

The `zip()` function combines corresponding elements from multiple iterables.

```python
result = zip(names, marks)

print(list(result))
```

Output:

```
[('Amit', 88), ('Priya', 98), ('Rahul', 68)]
```

It pairs the first name with the first mark, the second name with the second mark, and so on.

Now we can use `zip()` inside a dictionary comprehension.

```python
result = {
    name: mark
    for name, mark in zip(names, marks)
}

print(result)
```

Output:

```
{
    'Amit': 88,
    'Priya': 98,
    'Rahul': 68
}
```

**Important points about**`zip()`**:**

- It combines corresponding elements from multiple iterables.
- It returns a `zip` object, not a list.
- Use `list(zip(...))` to see all the pairs.
- Pairing stops when the shortest iterable runs out of elements.

### **Example 2: Calculate word lengths**

```python
words = ["Python", "is", "awesome"]

word_lengths = {
    word: len(word)
    for word in words
}

print(word_lengths)
```

Output:

```
{
    'Python': 6,
    'is': 2,
    'awesome': 7
}
```

Here:

- Each word becomes a dictionary key.
- `len(word)` calculates the word's length.
- The length becomes the corresponding value.

### **When should you use comprehensions?**

Use comprehensions when they make your code shorter and easier to understand.

For example:

```python
high_marks = [mark for mark in marks if mark > 80]
```

This is simple and readable.

However, avoid putting complicated logic into a single comprehension. Multiple nested loops and conditions can make code difficult to understand and maintain.

**Remember:** Readability is more important than writing fewer lines of code.

## **3. Lambda Functions**

A **lambda function** is a small anonymous function.

Anonymous means the function does not have a regular function name.

Lambda is useful when you need a small function for a particular operation without defining a complete function using `def`.

### **Normal function**

```python
def double(x):
    return x * 2

print(double(4))
# 8
```

### **Equivalent lambda function**

```python
double = lambda x: x * 2

print(double(4))
# 8

print(double(8))
# 16
```

### **General syntax**

```python
lambda arguments: expression
```

- `lambda` is the keyword.
- `arguments` are the input parameters.
- The expression after the colon is evaluated and returned automatically.

A lambda function contains only one expression. You do not need to write `return`.

### **Lambda with sorting**

Suppose we have student names and marks:

```python
students = [
    ("Amit", 85),
    ("Priya", 92),
    ("Rahul", 67)
]
```

We want to sort students according to their marks.

Python provides the `sort()` method.

```python
students.sort(key=lambda s: s[1])
print(students)
```

Output:

```
[
    ('Rahul', 67),
    ('Amit', 85),
    ('Priya', 92)
]
```

**How does it work?**

- `sort()` sorts the list.
- `key` tells Python which value to use for sorting.
- `lambda s: s[1]` returns the second element of each student tuple.
- The second element contains the student's marks.

Python uses those marks to sort the students.

**When should you use lambda?**

Use lambda for small operations such as:

- Simple calculations.
- Sorting.
- Passing a small function to another function.
- Reducing unnecessary function definitions.

For complicated logic, use a normal function with a meaningful name.

## **4. The**`map()`**Function**

The `map()` function applies a function to every element of an iterable.

### **General syntax**

```python
map(function, iterable)
```

For example, suppose we want to double every mark.

```python
marks = [85, 92, 67, 78]

doubled = map(lambda x: x * 2, marks)

print(list(doubled))
```

Output:

```
[170, 184, 134, 156]
```

### **How does it work?**

1. `map()` receives a function.
2. It receives an iterable, such as a list.
3. It applies the function to every element.
4. It returns a map object containing the transformed values.

Because `map()` returns an iterator, we use `list()` to see the values as a list.

### **Using a normal function instead of lambda**

```python
def double(x):
    return x * 2

doubled = map(double, marks)

print(list(doubled))
```

Both approaches produce the same result.

**Remember:** `map()` transforms every element. It does not modify the original list.

## **5. The&#x20;**`filter()`**Function**

The `filter()` function checks each element against a condition and keeps only the elements that satisfy that condition.

### **General syntax**

```python
filter(function, iterable)
```

Suppose we want to find students who passed an exam. Anyone scoring 60 or above has passed.

```python
marks = [85, 92, 67, 78, 95, 43, 88]

passed = filter(lambda x: x >= 60, marks)

print(list(passed))
```

Output:

```
[85, 92, 67, 78, 95, 88]
```

### **How does it work?**

The lambda function checks:

```python
lambda x: x >= 60
```

This condition returns either `True` or `False`.

- If the condition is `True`, the value is included.
- If the condition is `False`, the value is excluded.

### **Another example: Marks greater than or equal to 80**

```python
high_marks = filter(lambda x: x >= 80, marks)

print(list(high_marks))
```

Output:

```
[85, 92, 95, 88]
```

### **Difference between**`map()`**and**`filter()`

| `map()`                    | `filter()`                            |
| -------------------------- | ------------------------------------- |
| Transforms every element   | Selects elements based on a condition |
| Applies an operation       | Checks True or False                  |
| Example: Double every mark | Example: Keep marks above 80          |

### **Keeping original data unchanged**

```python
marks = [85, 92, 67, 78]

doubled = list(map(lambda x: x * 2, marks))

passed = list(filter(lambda x: x >= 80, marks))

print(marks)
print(doubled)
print(passed)
```

Output:

```
[85, 92, 67, 78][170, 184, 134, 156][85, 92]
```

The original `marks` list remains unchanged.

This is useful because modifying original data accidentally can create problems in other parts of a program.

## **6. Assignments: Comprehensions and Lambda**

### **Assignment 1: Basic List Comprehensions**

Using numbers from 1 to 50, create:

1. A list containing the square of every number.
2. A list containing only even numbers.
3. A list of prime and non-prime tuples.

**Remember:**

A prime number has exactly two positive divisors: 1 and itself.

Examples:

- 2 is prime.
- 3 is prime.
- 5 is prime.
- 4 is not prime.
- 1 is not prime.

### **Assignment 2: Student Data Transformer**

Create a list of student dictionaries.

Each student should have:

- Name
- City
- Marks
- Department

Use comprehensions to create:

1. A dictionary containing student names and their grades.
2. A filtered list of students from a selected city whose marks are above a particular cutoff.
3. A list of student names sorted by marks.
4. A dictionary containing departments and their average marks.

You can decide the grading system.

For example:

- Marks above 80: Grade A.
- Other marks: Assign grades according to your own rules.

### **Assignment 3: Build a Data Pipeline**

Suppose you receive raw CSV-like data in string format.

Example:

```python
data = [
    "Ana,23,88",
    "Ben,19,45",
    "Cara,31,72"
]
```

Build a pipeline that:

1. Parses each row into a dictionary.
2. Filters out invalid records.
3. Sorts records by a selected field.
4. Formats the final output.

You can use the output of one comprehension as the input to another.

**Practice advice:** If the assignment is difficult, first solve it using normal `for` loops. Once you understand the logic, convert it into comprehensions and lambda expressions.

## **7. Introduction to File Handling**

### **The problem: Data disappears when a program stops**

Consider a phone book stored in a Python dictionary.

```python
contacts = {
    "Amit": "9809089801",
    "Priya": "8897898000"
}
```

The dictionary exists in the program's memory while the program is running.

But what happens when the program stops?

The dictionary is no longer available from that running program.

This type of temporary data is called **ephemeral**.

### **What is persistence?**

**Persistence** means that data remains stored even after a program stops running.

For example, if you save a contact in a file, the contact remains available even after closing your Python program.

There are different ways to store data persistently:

- Files on a hard disk.
- Databases such as MySQL.
- Databases such as PostgreSQL.
- Databases such as MongoDB.

### **Why do we need file handling?**

File handling allows Python programs to read and write data in files.

Common use cases include:

1. Reading input from a CSV file.
2. Saving program results.
3. Generating reports.
4. Processing data and saving the output.
5. Keeping information available between program executions.

### **Real-world example**

Imagine an application that needs to generate a report.

The application might:

1. Retrieve data from a database.
2. Process the data using Python.
3. Generate a report.
4. Save the report into a file.
5. Send the report to another system or application.

For this type of task, you need to understand file handling.

### **In-memory objects vs persistent storage**

| In-memory objects                  | Persistent storage              |
| ---------------------------------- | ------------------------------- |
| Exist while the program is running | Remain after the program stops  |
| Example: Python dictionary         | Example: File or database       |
| Temporary                          | Stored until changed or deleted |

**Important:** A file is not the only way to achieve persistence. Databases also provide persistent storage.

## **8. Quick Revision**

| Concept                  | What it does                                            |
| ------------------------ | ------------------------------------------------------- |
| List comprehension       | Creates a list using a concise expression               |
| Dictionary comprehension | Creates a dictionary using key-value expressions        |
| `zip()`                  | Combines corresponding elements from multiple iterables |
| Lambda                   | Creates a small anonymous function                      |
| `map()`                  | Applies a function to every element                     |
| `filter()`               | Keeps elements that satisfy a condition                 |
| Persistence              | Keeps data available after a program stops              |
| File handling            | Allows a program to read and write files                |

## **9. What to Practise Next**

Before moving forward, make sure you can:

- Write a list comprehension from a normal `for` loop.
- Create a dictionary using a dictionary comprehension.
- Explain how `zip()` pairs elements.
- Write and call a lambda function.
- Use `map()` to transform data.
- Use `filter()` to select data.
- Explain why persistence is needed.
- Explain the difference between in-memory data and persistent storage.

**Next topic:** Learn how to create, open, read, write, and update files using Python.