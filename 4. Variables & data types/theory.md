# **Python Variables and Data Types**

## **1. Checking Variable Types**

Python provides the `type()` function to identify a variable's data type.

```python
a = "Raj"
b = 12
c = 12.76
d = True
print(type(a))  
# <class 'str'>
# print(type(b))  # # <class 'int'>
# print(type(c))  # # <class 'float'>
# print(type(d))  # # <class 'bool'>
```

Python supports four basic data types:

| Data Type | Meaning         | Example         |
| --------- | --------------- | --------------- |
| `str`     | Text or string  | `"Raj"`         |
| `int`     | Whole numbers   | `12`, `-5`, `0` |
| `float`   | Decimal numbers | `12.76`         |
| `bool`    | True or False   | `True`, `False` |

## **2. Addition: Numbers vs Strings**

The `+` operator behaves differently depending on the data types.

**With numbers:** It performs mathematical addition.

```python
print(10 + 5)  # 15
```

**With strings:** It joins the strings together. This is called *concatenation*.

```python
print("10" + "5")  # 105
```

**Remember:**

- Integer + Integer = Mathematical addition.
- String + String = String concatenation.

Python follows the data types, not our assumptions.

## **3. Variable Reassignment**

You can change the value and data type of an existing variable in Python.

```python
a = "Raj"
print(a)  
# Raja = 12.76
# print(a)  # # 12.76
# a = True
# print(a)  # True
```

This is called **reassignment**.

Python allows you to assign a new value of a different data type without explicitly converting the previous value.

**Important:** After reassignment, the variable holds the new value, not the old one.

## **4. Rules for Naming Variables**

Python has some rules for variable names:

| Rule                         | Example         |
| ---------------------------- | --------------- |
| Can start with a letter      | `name = "Raj"`  |
| Can start with underscore    | `_name = "Raj"` |
| Can contain numbers          | `name1 = "Raj"` |
| Cannot start with a number   | `1name` ❌       |
| Cannot contain hyphens       | `first-name` ❌  |
| Cannot use reserved keywords | `class` ❌       |

Use underscores to separate words.

```python
first_name = "Raj"
employee_salary = 50000
```

Python conventionally uses **snake_case** for variable names.

Avoid using reserved keywords such as `class`, `if`, `for`, and `while`.

## **5. Assigning Multiple Variables at Once**

Python allows you to assign multiple values to multiple variables in one statement.

```python
a, b, c = 1, 2, 3
print(a)  # 1
print(b)  # 2
print(c)  # 3
```

The number of variables must match the number of values.

```python
a, b, c = 1, 2, 3, 4
```

This produces a `ValueError` because there are four values but only three variables.

```
Traceback (most recent call last):
  File "/Users/rajatpaliwal/Documents/Tab47-Python/basics.py", line 25, in <module>
    a, b, c = 1, 2, 3, 4
ValueError: too many values to unpack (expected 3)
```

## **6. Displaying Variables with print()**

You can display multiple values using commas.

```python
name = "Raj"
age = 25
print("Name:", name)
print("Age:", age)
```

You can also use an **f-string**:

```
print(f"My name is {name} and I am {age} years old.")
```

F-strings allow you to insert variable values directly inside a string using `{}`.

## **7. How Variable Assignment Works**

Consider this example:

```python
x = 10
y = x
print(x)  # 10
print(y)  # 10
x = 32
print(x)  # 32
print(y)  # 10
```

When Python executes `y = x`, it assigns the current value of `x` to `y`.

Later, when `x` changes to `32`, the value of `y` remains unchanged.

**Remember**: Reassigning one variable does not automatically change another variable that previously received its value.

---

## **8. Getting User Input with input()**

So far, we have assigned values directly in our code.

But what if we want users to enter values themselves?

Python provides the `input()` function.

```
name = input("Enter your name: ")print("Hello", name)
```

When the program runs, it waits for the user to enter a value.

### **Important: input() Always Returns a String**

Even if the user enters a number, `input()` returns it as a string.

```
a = input("Enter first number: ")b = input("Enter second number: ")print(a + b)
```

If the user enters `5` and `7`, the output will be:

```
57
```

Why? Because both inputs are strings, so Python concatenates them instead of adding them mathematically.

### **Converting Input into Numbers**

Use `int()` for whole numbers and `float()` for decimal numbers.

```python
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
result = a + b
print(result)
```

**Example output:**

```
Enter first number: 5
Enter second number: 7
12
```

For decimal numbers:

```
a = float(input("Enter a number: "))
```

## **Quick Revision**

| Concept          | Remember                              |
| ---------------- | ------------------------------------- |
| `type()`         | Checks the data type                  |
| `str`            | Stores text                           |
| `int`            | Stores whole numbers                  |
| `float`          | Stores decimal numbers                |
| `bool`           | Stores `True` or `False`              |
| `+` with numbers | Performs addition                     |
| `+` with strings | Joins strings                         |
| Reassignment     | Changes a variable's value            |
| `input()`        | Gets input from the user              |
| `int()`          | Converts a value to an integer        |
| `float()`        | Converts a value to a float           |
| `snake_case`     | Python's common variable naming style |

## **Practice Assignments**

1. **Simple Interest Calculator:** Calculate simple interest using principal, rate, and time.

   Formula: `SI = (Principal * Rate * Time) / 100`
2. **Unit Converter:** Convert miles to kilometers, meters to centimeters, and other units.
3. **Variable Rotation:** Given `a = 10`, `b = 20`, and `c = 30`, rotate their values so that:
   - `a = 30`
   - `b = 10`
   - `c = 20`
4. **Addition Calculator:** Take two numbers from the user and display their sum.

**Beginner tip:** Practice these examples yourself. Try changing values and data types, and observe how Python behaves.