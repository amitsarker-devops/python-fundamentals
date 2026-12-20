# Python Lists and Tuples

## 1. Lists in Python

A **list** is a data structure used to store multiple values in a single variable.

Lists are useful when you want to store related data together and perform operations such as calculations, searching, sorting, and updating.

Example:

```
marks = [85, 92, 67, 22, 12, 76]
names = ["Amit", "Priya", "Rahul"]
```

Python uses **zero-based indexing**, meaning the first element is at index `0`.

```
print(marks[0])  # 85
print(names[1])  # Priya

```

# Introduction to Python Lists

Now let's understand another important data structure: **Lists**.

### Why Do We Need Lists?

Imagine managing a classroom with 100 students.

You need to store:
- Each student's name.
- Each student's marks.
- Each student's information.

Without lists, you might create separate variables:

```python
student1_name = "Amit"
student1_marks = 85

student2_name = "Priya"
student2_marks = 92

student3_name = "Rahul"
student3_marks = 67
```

Imagine doing this for 100 or 1,000 students!

Managing so many variables would be difficult.

### What Is a List?

A list is a data structure that allows us to store multiple values in a single variable.

**Syntax:**

```python
names = ["Amit", "Priya", "Rahul", "Ramesh"]
```

You can store multiple values inside square brackets `[]`.

### Creating Lists

We can store student names and marks separately.

```python
names = ["Amit", "Priya", "Rahul", "Ramesh"]

marks = [85, 92, 67, 22]
```

Now all names are stored in one list, and all marks are stored in another list.

### Accessing List Elements

Lists use indexing, just like strings.

```python
names = ["Amit", "Priya", "Rahul", "Ramesh"]

print(names[0])  # Amit
print(names[1])  # Priya
print(names[2])  # Rahul
print(names[3])  # Ramesh
```

Python indexing starts from zero.

### Negative Indexing in Lists

Lists also support negative indexing.

```python
print(names[-1])  # Ramesh
print(names[-2])  # Rahul
```

- `0` accesses the first element.
- `-1` accesses the last element.

### Accessing Characters Inside a List Element

Remember that a list can contain strings.

You can first access an element from the list and then access a character from that string.

```python
names = ["Amit", "Priya", "Rahul"]

print(names[0])     # Amit
print(names[0][0])  # A
```

Here:

- `names[0]` accesses the first list element: `"Amit"`.
- `names[0][0]` accesses the first character of `"Amit"`: `"A"`.

### Accessing Student Information

Suppose we want to find the name and marks of student number 4.

```python
names = ["Amit", "Priya", "Rahul", "Ramesh"]

marks = [85, 92, 67, 22]

print(names[3])  # Ramesh
print(marks[3])  # 22
```

We use index `3` because Python starts counting from zero.

If the student has a roll number of 4, the corresponding list index is:

```python
index = 4 - 1
```

Lists make it much easier to organize and access large amounts of data without creating hundreds of separate variables.

---

## 2. Adding Elements to a List

Python provides two important methods.

### append()

Adds an element at the end of the list.

```
marks.append(66)
names.append("Soham")
```

### insert()

Adds an element at a specific position.

```
marks.insert(3, 66)
names.insert(3, "Soham")
```

The first argument is the index, and the second is the value.

**Important:** Every time you run the program, the list is initialized again if it is created from scratch in your code. Therefore, previously appended values will not automatically remain.

## 3. Removing Elements from a List

Python provides three ways to remove elements.

### remove()

Removes an element based on its value.

```
marks.remove(66)
```

### pop()

Removes an element based on its index.

```
marks.pop(3)
```

### del

Deletes an element using its index.

```
del marks[3]
```

**Difference:**

- `remove()` removes by value.
- `pop()` removes by index and returns the removed element.
- `del` deletes by index.

## 4. Updating List Elements

Lists are mutable, meaning their elements can be changed.

```
marks[3] = 96
names[3] = "Rohan"
```

Unlike strings, individual list elements can be modified directly.

Remember:

- Strings are immutable.
- Lists are mutable.

## 5. Looping Through a List

You can use a `for` loop to access every element in a list.

```
marks = [85, 92, 67, 22, 12, 76]

for mark in marks:
    print(mark)
```

The loop runs once for every element.

### Finding the Highest Marks

```
highest_marks = 0

for mark in marks:
    if mark > highest_marks:
        highest_marks = mark

print(highest_marks)
```

Output:

```
92
```

### Calculating the Average

```
total = 0

for mark in marks:
    total += mark

average = total / len(marks)

print(average)
```

`len()` returns the number of elements in a list.

For this example, the average is `59.0`.

**Why use lists?**

Lists allow us to keep related data together. This makes calculations and business logic much easier than maintaining hundreds of separate variables.

## 6. List Slicing

Slicing works similarly to string slicing.

Syntax:

```
list[start:stop:step]
```

Examples:

```
marks[:3]     # First three elements
marks[-3:]    # Last three elements
marks[::2]    # Every second element
marks[::-1]   # Reverse the list
```

Slicing allows you to extract specific portions of a list.

## 7. Sorting Lists

Python provides two common approaches.

### sort()

Sorts the original list.

```
marks.sort()
```

For descending order:

```
marks.sort(reverse=True)
```

### sorted()

Creates and returns a new sorted list without changing the original list.

```
new_marks = sorted(marks)

print(marks)
print(new_marks)
```

For descending order:

```
new_marks = sorted(marks, reverse=True)
```

**Difference:**

| sort()                    | sorted()                          |
| ------------------------- | --------------------------------- |
| Changes the original list | Keeps the original list unchanged |
| Sorts in place            | Returns a new sorted list         |
| Returns None              | Returns a new list                |

Use `sorted()` when you want to preserve your original data.

## 8. Nested Lists (Lists Inside Lists)

Python allows you to store lists inside another list.

Example:

```
students = [
    ["Amit", 92, 1],
    ["Priya", 85, 2],
    ["Rahul", 67, 3]
]
```

Each inner list contains:

1. Student name
2. Marks
3. Roll number

Accessing elements:

```
print(students[0])       # ['Amit', 92, 1]
print(students[0][0])    # Amit
print(students[0][1])    # 92
print(students[2][0])    # Rahul
```

You can have multiple levels of nested lists.

For example:

```
students = [
    [["Amit", "Mishra"], 92, 1],
    [["Priya", "Sangwan"], 85, 2],
    [["Rahul", "Singh"], 67, 3]
]

print(students[2][0][0])
```

Output:

```
Rahul
```

The concept is simple: each additional pair of square brackets accesses another level of the nested structure.

## 9. Tuples in Python

A **tuple** is similar to a list, but it is immutable.

This means you cannot change its elements after creation.

Example:

```
coordinates = (28.6139, 77.2090)
```

Accessing elements:

```
print(coordinates[0])
print(coordinates[1])
```

Trying to modify a tuple will produce an error.

```
coordinates[1] = 78.2098
```

Tuples are useful when you want to store values that should remain unchanged.

For example:

- Latitude and longitude
- Fixed configuration values
- Constant data

### List vs Tuple

| List                         | Tuple                         |
| ---------------------------- | ----------------------------- |
| Uses square brackets `[]`    | Uses parentheses `()`         |
| Mutable                      | Immutable                     |
| Elements can be changed      | Elements cannot be reassigned |
| Suitable for changeable data | Suitable for fixed data       |

### Tuple Unpacking

You can assign tuple values to separate variables.

```
coordinates = (28.6139, 77.2090)

latitude, longitude = coordinates

print(latitude)
print(longitude)
```

Output:

```
28.6139
77.2090
```

This process is called **tuple unpacking**.

## 10. List References and Copying

This is an important Python concept.

Consider:

```
a = [1, 2, 3]

b = a

b.append(4)

print(a)
print(b)
```

Output:

```
[1, 2, 3, 4]
[1, 2, 3, 4]
```

Why did both lists change?

Because `b = a` does not create a new list. Both variables refer to the same list object in memory.

Therefore, modifying the list through `b` also affects `a`.

### Creating an Independent Copy

Use the `copy()` method.

```
a = [1, 2, 3]

b = a.copy()

b.append(4)

print(a)
print(b)
```

Output:

```
[1, 2, 3]
[1, 2, 3, 4]
```

Now both variables refer to separate list objects.

**Remember:**

- `b = a` → Both variables refer to the same list.
- `b = a.copy()` → Creates a separate, shallow copy.

For nested lists, `copy()` does not independently copy the inner lists. A deep copy is needed when you also want independent nested objects.

---

## 11. List and Tuple Assignments

The lesson includes three practical assignments.

### Assignment 1: Manual Statistics

Read five numbers into a list without using built-in `sum()`, `min()`, or `max()`.

Calculate:

1. Sort the numbers in ascending order.
2. Reverse the list.
3. Calculate the sum.
4. Calculate the average.
5. Find the maximum value.
6. Find the minimum value.

### Assignment 2: Student Leaderboard

Take `n` students and store their names and marks in a nested list.

Perform the following operations:

1. Find the top three students.
2. Find the bottom three students.
3. Find students scoring above the class average.
4. Find students scoring below the class average.
5. Display the complete leaderboard from highest to lowest marks.

### Assignment 3: Implement Stack and Queue

Use Python lists to implement two classic data structures.

**Stack (LIFO – Last In, First Out)**

The last element added is the first element removed.

Implement:

- `push()` – Add an element.
- `pop()` – Remove the last element.
- `peek()` – View the top element.

**Queue (FIFO – First In, First Out)**

The first element added is the first element removed.

Implement:

- `enqueue()` – Add an element.
- `dequeue()` – Remove the first element.
- `peek()` – View the first element.

Build a menu-driven program to perform these operations.

---

## Quick Revision

| Concept      | Purpose                            |
| ------------ | ---------------------------------- |
| `append()`   | Add an element at the end          |
| `insert()`   | Add an element at a specific index |
| `remove()`   | Remove an element by value         |
| `pop()`      | Remove an element by index         |
| `del`        | Delete an element by index         |
| `len()`      | Find the number of elements        |
| `sort()`     | Sort the original list             |
| `sorted()`   | Return a new sorted list           |
| Slicing      | Extract a portion of a list        |
| Nested Lists | Store lists inside other lists     |
| Tuple        | Store immutable elements           |
| Unpacking    | Assign tuple elements to variables |
| `copy()`     | Create a shallow copy of a list    |

**Key takeaway:** Lists are useful for storing collections of related data, tuples are useful for fixed data, and dictionaries make data easier to organize and access using meaningful keys.