# **Python Comments, Errors, Calculations, and Variables**

## **1. Why Do We Use Comments?**

Comments explain what a particular part of the code does and why it was written.

They help:

- Make code easier to understand.
- Explain logic to other developers.
- Remember the purpose of code when revisiting it later.
- Make code easier to maintain and modify.

```
# Calculate the employee's annual salary
```

Python ignores comments during execution.

## **2. Types of Errors**

An error occurs when something in our code does not follow Python's rules.

Errors we have learned:

- **SyntaxError:** Writing code with incorrect Python syntax.
- **NameError:** Using a variable that has not been defined.
- **ZeroDivisionError:** Trying to divide a number by zero.

Example:

```
print(3 / 0)
```

Python displays a `ZeroDivisionError`.

**Traceback** helps us identify the line where the error occurred.

## **3. Performing Calculations with&#x20;**`print()`

Python can perform mathematical calculations directly.

```
print(3 * 3)   # 9print(3 * 27)  # 81
```

But remember:

```
3 * 3
```

This performs a calculation, but does not display the result.

```
print(3 * 3)
```

This displays the result in the console.

## **4. Why Do We Need Variables?**

Imagine we want to calculate an employee's annual salary after tax.

Suppose:

- Monthly salary = 150,000
- Tax rate = 30%

Without variables, we may need to write the same salary value multiple times.

If the salary changes, we must update it everywhere. This can cause mistakes.

**Solution: Variables!**

A variable stores a value that we can reuse whenever needed.

## **5. Creating Variables in Python**

We create a variable by assigning a value using `=`.

```
monthly_salary = 150000
```

Here:

- `monthly_salary` is the variable name.
- `150000` is the stored value.
- `=` assigns the value to the variable.

## **6. Calculating Salary Using Variables**


#This is my attempt to calculate the in_hand salary of employee without knowing variable!!

```python
print(150000)
print(150000*12)
print(1800000*0.3)

#This will give me the final salary
print(150000*12 -150000*12*0.3)
```
#This is my attempt to calculate the in_hand salary of employee with variables!!

```python
monthly_salary = 150000
yearly_salary = monthly_salary * 12
tax = yearly_salary * 0.3
final_salary = yearly_salary - tax
print(final_salary)
```

**Output:**

```
1260000.0
```

The example uses a 30% tax rate (0.3).

### **Main Advantage of Variables**

If the employee's salary changes, we only need to update one place:

```
monthly_salary = 170000
```
All calculations using `monthly_salary` will automatically use the new value when the program runs again.

**Remember:** Variables make code reusable, manageable, and easier to maintain.

---

![variable point to a value -- also called refer to a memory block](pointer.png)

### How Variables Work in Memory
* **Variables are labels, not boxes:** In Python, a variable name (like `monthly_salary`) points to a memory location rather than storing the data inside itself.
* **Memory reference:** Creating a variable stores the value in a memory block and links the variable name to that address.
* **Reassignment:** Giving a variable a new value simply moves the pointer to a different memory block.
* **Shared references:** Assigning one variable to another points both labels to the exact same memory block without duplicating the value.

```python
monthly_salary = 150000
print(id(monthly_salary))  # e.g., 140234892104 (Initial memory block)

# 1. Shared reference: both variables point to the same memory block
backup_salary = monthly_salary
print(id(backup_salary))   # 140234892104 (Same address!)

# 2. Reassignment: moves only monthly_salary's pointer to a new block
monthly_salary = 180000
print(id(monthly_salary))  # 140234892560 (New address)
print(id(backup_salary))   # 140234892104 (Still points to the original block)
```

---

## **7. Understanding How Variables Work**

Think of a variable as a name that refers to a value stored in memory.

For example:

```
age = 25
```

Here, `age` refers to the value `25`.

Whenever we use `age`, Python retrieves its current value.

We can also assign a calculated value to another variable:

```
in_hand_salary = yearly_salary - taxprint(in_hand_salary)
```

## **8. Checking the Type of a Variable**

Python provides the `type()` function to identify the data type of a value.

```python
a = "Rajat"
print(type(a))
```

**Output:**

```
<class 'str'>
```

Here, `str` means string (text).

## **Quick Revision**

| Concept           | Meaning                         |
| ----------------- | ------------------------------- |
| Comments          | Explain code for humans         |
| SyntaxError       | Incorrect Python syntax         |
| NameError         | Using an undefined variable     |
| ZeroDivisionError | Dividing by zero                |
| `print()`         | Displays output in the console  |
| Variable          | Stores or refers to a value     |
| `=`               | Assigns a value to a variable   |
| `type()`          | Checks the data type of a value |

**Key takeaway:** Variables help us store values once and reuse them throughout our program instead of repeating the same values everywhere.