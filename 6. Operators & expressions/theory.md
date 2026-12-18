# **Python Operators, Expressions, and Conditional Statements**

## **1. Introduction to Operators**

Operators are special symbols used to perform operations on values and variables.

Python provides different types of operators:

1. Arithmetic operators
2. Comparison operators
3. Logical operators
4. Assignment operators

These operators help us perform calculations, compare values, and build program logic.

## **2. Arithmetic Operators**

Arithmetic operators are used to perform mathematical calculations.

| Operator | Name           | Example   | Result     |
| -------- | -------------- | --------- | ---------- |
| `+`      | Addition       | `10 + 3`  | `13`       |
| `-`      | Subtraction    | `10 - 3`  | `7`        |
| `*`      | Multiplication | `10 * 3`  | `30`       |
| `/`      | Division       | `10 / 3`  | `3.333...` |
| `//`     | Floor Division | `10 // 3` | `3`        |
| `%`      | Modulus        | `10 % 3`  | `1`        |
| `**`     | Exponentiation | `2 ** 4`  | `16`       |

### **Division (**`/`**)**

Returns the division result as a floating-point number.

```python
print(10 / 3)  # 3.3333333333333335
```

### **Floor Division (**`//`**)**

Returns the floor of the division result.

```
print(10 // 3)  # 3
```

**Remember:** Floor division rounds down, not necessarily toward zero.

### **Modulus (**`%`**)**

Returns the remainder after division.

```python
print(10 % 3)  # 1
print(10 % 4)  # 2
```

**Common use case: Checking even and odd numbers**

```python
number = 10
print(number % 2 == 0)  # True
```

- If `number % 2 == 0`, the number is even.
- If `number % 2 == 1`, the number is odd.

### **Multiplication (**`*`**)**

```python
print(5 * 3)  # 15
```

### **Exponentiation (**`**`**)**

Used to calculate powers.

```python
print(2 ** 1)  # 2
print(2 ** 2)  # 4
print(2 ** 3)  # 8
print(2 ** 4)  # 16
```

**Remember:**

- `*` means multiplication.
- `**` means power.

## **3. Comparison Operators**

Comparison operators compare two values.

**Important:** Comparison operators always return a Boolean value: `True` or `False`.

| Operator | Meaning                  | Example           |
| -------- | ------------------------ | ----------------- |
| `>`      | Greater than             | `5 > 3` → `True`  |
| `<`      | Less than                | `3 < 5` → `True`  |
| `>=`     | Greater than or equal to | `5 >= 5` → `True` |
| `<=`     | Less than or equal to    | `5 <= 5` → `True` |
| `==`     | Equal to                 | `5 == 5` → `True` |
| `!=`     | Not equal to             | `5 != 3` → `True` |

### **Examples**

```python
print(5 > 3)   # True
print(5 < 3)   # False
print(5 >= 5)  # True
print(5 <= 3)  # False
print(5 == 5)  # True
print(5 != 3)  # True
```

### **Difference Between `=`**  **`==`**

This is very important in Python.

**Single equal (**`=`**): Assignment operator**

Assigns a value to a variable.

```
num1 = 5
```

Here, we assign the value `5` to `num1`.

**Double equal (**`==`**): Comparison operator**

Checks whether two values are equal.

```python
print(5 == 5)  # True
print(5 == 6)  # False
```

**Remember:**

- `=` assigns a value.
- `==` compares two values.

### **Not Equal (**`!=`**)**

Checks whether two values are different.

```python
print(5 != 5)  # False
print(5 != 6)  # True
```

## **4. Logical Operators**

Logical operators combine multiple conditions or reverse a condition.

Python provides three logical operators:

1. `and`
2. `or`
3. `not`

### **AND Operator (**`and`**)**

Returns `True` only when **both conditions are True**.

| Condition A | Condition B | Result |
| ----------- | ----------- | ------ |
| True        | True        | True   |
| True        | False       | False  |
| False       | True        | False  |
| False       | False       | False  |

Example:

```python
age = 25
has_license = True
print(age >= 18 and has_license) # True
```

Both conditions must be satisfied:

- Age must be at least 18.
- The person must have a driving license.

If either condition is `False`, the complete expression returns `False`.

### **OR Operator (**`or`**)**

Returns `True` if **at least one condition is True**.

| Condition A | Condition B | Result |
| ----------- | ----------- | ------ |
| True        | True        | True   |
| True        | False       | True   |
| False       | True        | True   |
| False       | False       | False  |

Example:

```python
age = 16
has_license = True
print(age >= 18 or has_license) # True
```

Only one condition needs to be `True`.

### **NOT Operator (**`not`**)**

Reverses a Boolean value.

| Condition | Result |
| --------- | ------ |
| True      | False  |
| False     | True   |

Example:

```python
has_license = False
print(not has_license)  # True
```

### **Quick Summary**

| Operator | Meaning                              |
| -------- | ------------------------------------ |
| `and`    | Both conditions must be True.        |
| `or`     | At least one condition must be True. |
| `not`    | Reverses the Boolean result.         |

**Tip:** Keep conditions readable. Avoid writing too many complicated conditions in one expression.

## **5. Boolean Type Casting**

The `bool()` function converts values into `True` or `False`.

```python
print(bool(0))       # False
print(bool(1))       # True
print(bool(-5))      # True
print(bool("Hello")) # True
print(bool(""))      # False
print(bool([]))      # False
print(bool([1, 2]))  # True
print(bool(None))    # False
```

### **Important Rules**

Values considered falsy include:

- `0`
- `0.0`
- `""` (empty string)
- (empty list)
- `()` (empty tuple)
- `{}` (empty dictionary)
- `None`

Most other values are truthy.

**Important difference:**

```python
print(bool(0))    # False
print(bool("0"))  # True
```

Why?

- `0` is a numeric zero.
- `"0"` is a non-empty string.

## **6. Operator Precedence**

Operator precedence determines which operation Python performs first when an expression contains multiple operators.

Example:

```python
result = 5 + 3 * 8
print(result)  # 29
```

Python performs multiplication first:

```python
5 + 3 * 8
5 + 24
29
```

### **Using Parentheses**

Parentheses make the execution order clear.

```python
result = (5 + 3) * 8
print(result)  # 64
```

**Best practice:** Use parentheses to make complicated expressions easier to understand. You don't need to memorize the entire precedence table immediately, but you should understand that Python follows a defined precedence order.

## **7. Shorthand Assignment Operators**

Shorthand assignment operators allow us to perform an operation and update the same variable in one step.

### **Normal Assignment**

```python
count = 10
count = count + 1
print(count)  # 11
```

### **Shorthand Assignment**

```python
count = 10
count += 1
print(count)  # 11
```

Both examples perform the same operation.

### **Common Shorthand Operators**

| Operator | Equivalent Expression    |
| -------- | ------------------------ |
| `+=`     | `count = count + value`  |
| `-=`     | `count = count - value`  |
| `*=`     | `count = count * value`  |
| `/=`     | `count = count / value`  |
| `//=`    | `count = count // value` |
| `%=`     | `count = count % value`  |
| `**=`    | `count = count ** value` |

Example:

```python
count = 10
count += 5
print(count)  # 15
count -= 3
print(count)  # 12
count *= 2
print(count)  # 24
```

**Remember:** Shorthand assignment updates the same variable.

## **8. Applying Operators: Age Validation**

Now let's apply the operators to our original problem.

**Problem:** A user's age must be greater than zero and less than or equal to 150.

```python
age = int(input("Enter your age: "))
is_user_age_valid = age > 0 and age <= 150
print("Is the user's age valid?", is_user_age_valid)
```

Examples:

| Input | Result |
| ----- | ------ |
| `32`  | True   |
| `150` | True   |
| `151` | False  |
| `0`   | False  |
| `-1`  | False  |

Here we used:

- `>` to check whether age is greater than zero.
- `<=` to check whether age is at most 150.
- `and` to ensure both conditions are satisfied.

This is how operators help us build programming logic.

## **9. Practice Assignments**

Try these three assignments to practise the operators.

### **Assignment 1: Number Analyzer**

Take two numbers from the user and:

- Find which number is larger.
- Calculate the remainder.
- Check whether both numbers are even.
- Check whether both numbers are odd.

**Concepts:** Comparison operators and modulus (`%`).

### **Assignment 2: Leap Year Checker**

Determine whether a year is a leap year.

Rules:

- A year divisible by 4 is generally a leap year.
- A year divisible by 100 is not a leap year.
- However, a year divisible by 400 is a leap year.

Example:

```python
year = 2024
is_leap_year = (    year % 400 == 0    or (year % 4 == 0 and year % 100 != 0))
print(is_leap_year)  # True
```

### **Assignment 3: Bitwise Explorer**

Explore these concepts:

- Binary representation.
- Bitwise AND (`&`).
- Bitwise OR (`|`).
- Bitwise XOR (`^`).
- Left shift (`<<`).
- Right shift (`>>`).

You may need to research these operators independently.

## **10. Introduction to Conditional Statements**

Sometimes a program needs to perform different actions depending on a condition.

For example:

- If a user is logged in, show the products.
- If a user is not logged in, show the login button.
- If a user is old enough, allow them to vote.
- Otherwise, do not allow them to vote.

This is where **conditional statements** become important.

Python provides `if` and `else` to control program execution.

### **The**`if`**Statement**

An `if` statement executes a block of code only when its condition is `True`.

Syntax:

```python
if condition:    # Code executes when condition is True
```

Example:

```python
age = int(input("Enter your age: "))
    if age >= 18:    
        print("You can vote.")
```

If the user enters `20`:

```
You can vote.
```

If the user enters `16`, the condition is `False`, so the message is not printed.

### **Multiple Statements Inside**`if`

You can write multiple statements inside an `if` block.

```python
age = int(input("Enter your age: "))
    if age >= 18:    
        print("You can vote.")    
        print("You can apply for a license.")
```

Both statements execute when the condition is `True`.

### **Understanding Indentation**

Indentation determines which statements belong to an `if` block.

```python
age = int(input("Enter your age: "))
    if age >= 18:    
        print("You can vote.")    
        print("You can apply for a license.")
print("Program finished.")
```

Here:

- The first two `print()` statements belong to the `if` block.
- The last `print()` statement is outside the `if` block.

Therefore, `Program finished.` prints regardless of the user's age.

**Important:** Python uses indentation to define code blocks. A new line alone does not determine whether a statement belongs to an `if` block.

## **11. Building a Basic Calculator: Introduction to the Problem**

The next practical example is building a calculator.

The calculator needs three inputs:

1. First number.
2. Second number.
3. Operator (`+`, `-`, `*`, `/`).

Example input:

```
Enter the first number: 10
Enter the second number: 5
Enter the operation (+, -, *, /): +
```

Expected output:

```
15.0
```

We can take the inputs using:

```
num1 = float(input("Enter the first number: "))
num2 = float(input("Enter the second number: "))
operator = input("Enter the operation (+, -, *, /): ")
```

But there is a problem: `input()` returns a string.

For example, if the user enters `+`, Python receives `"+"`, not an arithmetic operator.

We cannot directly use that string to perform a calculation.

We need a way to check which operator the user entered and execute the corresponding operation.

This leads us to **conditional statements (**`if`**,20 **`elif`**, and 20 **`else`**)**.

### **Why Conditional Statements Are Needed**

We want the calculator to behave differently depending on the user's input.

For example:

- If the operator is `+`, perform addition.
- If the operator is `-`, perform subtraction.
- If the operator is `*`, perform multiplication.
- If the operator is `/`, perform division.
- If the operator is invalid, display an error.

We can implement this logic using conditional statements.

The next part of the lesson continues with the `if` statement and its practical applications.

## **Quick Revision**

| Concept             | Key Point                                  |
| ------------------- | ------------------------------------------ |
| `/`                 | Normal division                            |
| `//`                | Floor division                             |
| `%`                 | Returns remainder                          |
| `*`                 | Multiplication                             |
| `**`                | Exponentiation                             |
| `>` / `<`           | Greater than / Less than                   |
| `>=` / `<=`         | Greater than or equal / Less than or equal |
| `==`                | Checks equality                            |
| `!=`                | Checks inequality                          |
| `and`               | Both conditions must be True               |
| `or`                | At least one condition must be True        |
| `not`               | Reverses Boolean value                     |
| `bool()`            | Converts a value to Boolean                |
| `+=` / `-=`         | Shorthand assignment                       |
| Operator precedence | Determines execution order                 |
| `if`                | Executes code when a condition is True     |
| Indentation         | Defines code blocks                        |

**Main takeaway:** Operators help us perform calculations and comparisons. Logical operators help us combine conditions. Conditional statements use these conditions to control how a program behaves.