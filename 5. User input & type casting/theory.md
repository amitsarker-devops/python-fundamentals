# **Python Input, Type Conversion, and Validation**

## **1. The&#x20;**`input()`**&#x20;Function Blocks Execution**

The `input()` function always waits for the user to enter something before Python continues executing the next statement.

For example:

```python
num1 = input("Enter number 1: ")
print(num1)
num2 = input("Enter number 2: ")
print(num2)
```

Python executes this code step by step:

1. Asks for the first number.
2. Waits for the user to enter a value.
3. Prints the first value.
4. Asks for the second number.
5. Waits again.
6. Prints the second value.

**Remember:** `input()` is a blocking function because execution pauses until the user provides input.

## **2.** `input()` **Always Returns a String**

Even if the user enters a number, Python receives it as a string.

```python
num1 = input("Enter first number: ")
num2 = input("Enter second number: ")
print(num1 + num2)
```

If you enter `5` and `7`, the output will be:

```
57
```

**Why?** Because Python concatenates two strings instead of adding two numbers.

## **3. Type Casting**

**Type casting** means converting a value from one data type to another.

Python provides functions such as:

- `int()` – Converts a value to an integer.
- `float()` – Converts a value to a floating-point number.
- `str()` – Converts a value to a string.
- `bool()` – Converts a value to a Boolean.

### **Example: Convert Input to Integer**

```python
num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))
print(num1 + num2)
```

Input:

```
5
7
```

Output:

```
12
```

Now Python performs numerical addition instead of string concatenation.

### **Example: Convert Input to Float**

```python
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))
print(num1 + num2)
```

Input:

```
78
98
```

Output:

```
176.0
```

The values are converted into floating-point numbers.

## **4. Understanding Boolean Type Casting**

The `bool()` function converts values into either `True` or `False`.

Examples:

```python
print(bool(12))       # True
print(bool(0))        # False
print(bool(-5))       # True
print(bool("Hello"))  # True
print(bool(""))       # False
```

**Important rules:**

- Any non-zero number becomes `True`.
- Zero becomes `False`.
- A non-empty string becomes `True`.
- An empty string becomes `False`.

For example:

```python
num1 = bool(input("Enter first number: "))
num2 = bool(input("Enter second number: "))
print(num1 + num2)
```

If you enter `12` and `22`, the output is:

```
2
```

**Why?**

1. `input()` returns `"12"` and `"22"` as strings.
2. Both strings are non-empty.
3. `bool()` converts both into `True`.
4. In Python, `True` behaves like `1` and `False` behaves like `0` in arithmetic.

**Therefore:**

```python
True + True
# 1 + 1 = 2
```

If you press Enter without entering anything, the empty string becomes `False`.

## **5. Integer Conversion of Float Values**

When you convert a float into an integer, Python removes the decimal portion. It does not round the number.

```python
print(int(3.14))  # 3
print(int(3.94))  # 3
print(int(4.94))  # 4
```

**Remember:** `int()` truncates the decimal part; it does not perform normal rounding.

This is important because converting a decimal value into an integer can cause loss of information.

For example, if you need to calculate the area of a circle using π = 3.14, converting π into an integer would produce an incorrect result.

## **6. Type Conversion Can Produce Errors**

Not every value can be converted into every data type.

For example:

```python
print(int(4.94))  # 4
```

This works because Python can directly convert a float into an integer.

But:

```
print(int("4.94"))
```

This produces a `ValueError`.

**Why?**

Because `"4.94"` is a string containing a decimal number, and `int()` cannot directly convert that string into an integer.

**However:**

```python
print(int("4"))  # 4
```

This works because `"4"` contains a valid integer representation.

If you want to convert a decimal string into an integer, first convert it into a float:

```python
value = "4.94"
result = int(float(value))
print(result)  # 4
```

**Important:** Understand the data type before performing type conversion. Incorrect assumptions can cause errors or unexpected results.

## **7. String Concatenation vs Numerical Addition**

The `+` operator behaves differently depending on the data types.

| Data type | Example       | Result   |
| --------- | ------------- | -------- |
| String    | `"10" + "20"` | `"1020"` |
| Integer   | `10 + 20`     | `30`     |
| Float     | `10.5 + 20.5` | `31.0`   |

For strings, `+` performs **concatenation** (joining strings).

For numbers, `+` performs **addition**.

Example:

```python
a = "Rajat"
b = "Paliwal"
print(a + b)
```

Output:

```
RajatPaliwal
```

Another example:

```python
a = 10
b = 20
print(a + b)
```

Output:

```
30
```

## **8. Variables and Objects in Memory**

When you create two variables with the same numerical value, do not automatically assume they are the same object in memory.

Example:

```python
num1 = 42
num2 = 42
num1 = 32
print(num1)  # 32
print(num2)  # 42
```

Output:

```
32
42
```

Changing `num1` does not change `num2`.

Each variable assignment is independent here. Python variables refer to objects, and assigning a new value to one variable does not automatically change the value referenced by another variable.

## **9. Practice Assignments**

Practice the following problems to understand input, type conversion, and string handling.

### **Assignment 1: Temperature Converter**

Take a temperature in Celsius as input and convert it into:

- Fahrenheit
- Kelvin

Use the given formulas:

\\[ F = \frac{9}{5}C + 32 \\]

\\[ K = C + 273.15 \\]

### **Assignment 2: EMI Calculator**

Take these inputs:

- Loan amount
- Annual interest rate
- Loan tenure

Calculate the monthly EMI using the provided formula.

### **Assignment 3: Story Generator**

Take the following inputs:

- Name
- Animal
- Number
- Food
- City

Use these values to generate a story.

The number must be used twice:

- Once as plain text.
- Once inside the story.

This assignment helps you practice input, type conversion, and string handling together.

**Complete these assignments before moving to the next lesson.** Watching tutorials without practising does not help you develop problem-solving skills.

## **10. Introduction to Input Validation**

So far, we can take two numbers as input and perform basic arithmetic operations.

Now consider a more realistic application: taking a user's age.

```
age = int(input("Enter your age: "))print(age)
```

This code accepts an age, but there is a problem.

What happens if the user enters:

```
-32
```

Or:

```
776
```

Python accepts both values because we have not added any validation.

But logically:

- Age cannot be negative.
- An age greater than 150 should probably be treated as invalid.

This is where **input validation** becomes important.

Input validation means checking whether the entered value satisfies the rules of our application before using it.

We will explore how to apply these validation rules in the next part of the lesson.