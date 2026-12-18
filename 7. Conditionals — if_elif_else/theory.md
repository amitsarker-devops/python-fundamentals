# **Python Conditional Statements: if, elif, else**

## **1. Importance of Indentation**

Python uses indentation to define code blocks.

- Statements inside an `if` block execute only when the condition is `True`.
- Statements outside the block execute normally, regardless of the condition.
- Always maintain proper indentation when using `if`, `else`, and `elif`.

Python editors usually handle indentation automatically.

## **2. The if-else Statement**

The `if-else` statement allows us to execute different code depending on a condition.

**Syntax:**

```python
if condition:    # Runs if condition is True
else:            # Runs if condition is False
```

**Example:**

```python
age = 16
    if age >= 18:    
        print("You can vote")
    else:    
        print("You cannot vote")    
        print("You cannot apply for a license")
print("Thanks for visiting my agency")
```

The last print statement executes regardless of the condition because it is outside the `if-else` block.

## **3. Multiple Conditions Using if**

We can write multiple `if` statements to check different conditions.

**Example: Grade Calculator**

```python
marks = int(input("Enter your marks: "))
    if marks >= 90:
        grade = "A+"
    if marks >= 80 and marks < 90:    
        grade = "A"
    if marks >= 70 and marks < 80:    
        grade = "B"
    if marks >= 60 and marks < 70:    
        grade = "C"
    if marks < 60:    
        grade = "Fail"
print(grade)
```

Here, the `and` operator combines two conditions.

For example:

```python
marks >= 80 and marks < 90
```

Both conditions must be `True`.

**Important:** Each `if` statement is evaluated independently. Even if one condition is `True`, Python checks the remaining `if` statements.

If we remove the upper limits from the conditions, multiple conditions may become `True`, causing the grade variable to be overwritten.

For example, if marks are 95, all conditions from 90 down to 60 will be true.

## **4. The elif Statement**

Python provides `elif` (else if) to check multiple conditions more efficiently.

**Syntax:**

```python
if condition1:    
    # Code
elif condition2:  
    # Code
elif condition3:  
    # Code
else:             
    # Code
```

**Grade Calculator Using elif:**

```python
marks = int(input("Enter your marks: "))
    if marks >= 90:    
        grade = "A+"
    elif marks >= 80:    
        grade = "A"
    elif marks >= 70:    
        grade = "B"
    elif marks >= 60:   
        grade = "C"
    else:    
        grade = "Fail"
    print(grade)
```

**How does elif work?**

- Python checks the first `if` condition.
- If it is `True`, its code executes, and the remaining conditions are skipped.
- If it is `False`, Python checks the next `elif`.
- This continues until a condition becomes `True`.
- If none of the conditions match, the `else` block executes.

**Key difference:**

| Statement | Behaviour                                                     |
| --------- | ------------------------------------------------------------- |
| `if`      | Checks a condition independently.                             |
| `else`    | Executes when the corresponding `if` condition is false.      |
| `elif`    | Checks another condition if the previous condition was false. |

Use `elif` when you have multiple mutually exclusive conditions.

## **5. Nested if-else Statements**

We can put an `if` statement inside another `if` or `else` block. This is called nesting.

**Example: Age and ID Validation**

```python
age = int(input("Enter your age: "))
has_id = input("Do you have an ID? (yes/no): ")

if age >= 18:
    if has_id == "yes":
        print("Entry allowed")
    else:
        print("Bring your ID card")
else:
    if has_id == "yes":
        print("Underage. No entry allowed even with ID")
    else:
        print("Underage. No ID")
```

This code works, but it contains unnecessary nesting and repeated conditions.

Too much nesting can make code:

- Difficult to read.
- Difficult to maintain.
- More complicated when new conditions are added.

### **A Better Approach**

We can simplify the same logic using `if`, `elif`, and `else`.

```python
age = int(input("Enter your age: "))
has_id = input("Do you have an ID? (yes/no): ")

if age < 18:
    print("Underage. No entry allowed even with ID")
elif has_id != "yes":
    print("No ID. No entry")
else:
    print("Entry allowed")
```

This version is easier to understand and maintain.

**Tip:** Avoid unnecessary nesting and write readable, maintainable code.

## **6. Ternary Operator**

Python also provides a shorter way to write simple conditional expressions. This is called the ternary operator or conditional expression.

**Syntax:**

```python
variable = value_if_true if condition else value_if_false
```

**Example:**

```python
age = 25

status = "Adult" if age >= 18 else "Minor"

print(status)
```

This is equivalent to:

```python
if age >= 18:
    status = "Adult"
else:
    status = "Minor"
```

Both approaches produce the same result.

However, using the regular `if-else` structure is often easier to read, especially for beginners and complex conditions.

## **7. Building a Calculator Using if-elif-else**

Now we can use conditional statements to build a simple calculator.

```python
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))
operator = input("Enter operator (+, -, *, /): ")

result = ""

if operator == "+":
    result = num1 + num2

elif operator == "-":
    result = num1 - num2

elif operator == "*":
    result = num1 * num2

elif operator == "/":
    if num2 != 0:
        result = num1 / num2
    else:
        result = "Error: Cannot divide by zero"

else:
    result = "Invalid operator"

print("Result:", result)
```

This calculator supports four operations:

- Addition (`+`)
- Subtraction (`-`)
- Multiplication (`*`)
- Division (`/`)

It also handles division by zero.

Notice that we used a nested `if` inside the division condition to prevent division by zero.

## **8. Practice Assignments**

There are three assignments to complete after learning conditional statements.

### **Assignment 1: Grade Calculator**

Build a grade calculator using `if`, `elif`, and `else`.

Practice checking different marks and assigning the appropriate grade.

### **Assignment 2: Cinema Ticket Pricing System**

Calculate the cinema ticket price using three inputs:

1. Age
2. Whether the customer is a student
3. Day of the week

**Pricing rules:**

- Under 12 years or 60 years and above: 50% discount.
- Students: Additional 20% discount.
- Saturday and Sunday: 50% weekend surcharge.

Example:

For a customer with:

- Base price: ₹200
- Student discount: ₹40
- Weekend surcharge: ₹80

Final price = ₹240.

Print the complete price breakdown.

### **Assignment 3: Password Strength Checker**

Ask the user to enter a password and evaluate its strength using five criteria:

1. At least 8 characters.
2. Contains an uppercase letter.
3. Contains a lowercase letter.
4. Contains a digit.
5. Contains a special character.

Based on these criteria, determine whether the password is weak, good, or strong.

**Learning tip:** Research how Python can identify uppercase letters, lowercase letters, digits, and special characters in a string. Try to understand the logic rather than simply copying a solution.