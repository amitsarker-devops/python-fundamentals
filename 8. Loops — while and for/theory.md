# **Python Loops and Functions**

Now consider another problem.

Suppose we have a class of 60 students, and we need to:

1. Take the age of each student as input.
2. Validate each student's age.
3. Reject invalid ages.

The age must be between 0 and 150.

### **Without Loops**

We could write separate code for every student.

```python
age1 = int(input("Enter age of student 1: "))

if age1 < 0 or age1 > 150:
    print("Invalid age for student 1")


age2 = int(input("Enter age of student 2: "))

if age2 < 0 or age2 > 150:
    print("Invalid age for student 2")


age3 = int(input("Enter age of student 3: "))

if age3 < 0 or age3 > 150:
    print("Invalid age for student 3")
```

We would have to repeat this logic 60 times.

This creates several problems:

- Too many lines of code.
- Repeated logic.
- Difficult maintenance.
- If a condition changes, we must update it everywhere.
- Greater chances of mistakes.

Imagine doing this for 600, 6,000, or even 60,000 students!

Clearly, this is not an efficient way to write programs.

### **The Solution: Loops**

We need a mechanism that allows us to execute the same block of code repeatedly without writing it again and again.

This mechanism is called a **loop**.

You may have heard of:

- `for` loop
- `while` loop

Loops help us execute a block of code a specified number of times or while a particular condition remains true.

### **Understanding the Problem**

Suppose we have 60 students with roll numbers from 1 to 60.

We need to:

1. Start with student number 1.
2. Ask for their age.
3. Validate their age.
4. Move to student number 2.
5. Repeat the same process.
6. Continue until we reach student number 60.

The validation logic remains the same. Only the student number and input change.

**Our first observations about loops:**

- We need to execute the same logic repeatedly.
- The logic must run for a specified number of times (60 in this example).
- We must process students sequentially, starting from the first student and moving to the 60th student.
- We should avoid writing the same code repeatedly.

This is exactly the problem that loops are designed to solve.

---

## **1. With Loops**

Suppose we want to execute the same statement five times. We can use a counter variable to control how many times the loop runs.

```python
count = 1

while count <= 5:
    print("Value of count:", count)
    count += 1

print("Value outside the loop:", count)

```

**Output:**

```
Value of count: 1
Value of count: 2
Value of count: 3
Value of count: 4
Value of count: 5
Value outside the loop: 6
```

### **How does it work?**

1. Start `count` at 1.
2. Check whether `count <= 5`.
3. If the condition is true, execute the loop body.
4. Print the current value and increase `count` by 1.
5. Repeat until the condition becomes false.
6. When `count` becomes 6, the loop stops.

The important point is that the loop runs only while its condition is true.

We can change the condition from 5 to 60 to execute the same logic 60 times. Only one value needs to change.

## **2. Changing the Increment Value**

We don't always have to increase the counter by 1.

```python
count = 1

while count <= 10:
    print(count)
    count += 2

print("Outside the loop:", count)
```

**Output:**

```
1
3
5
7
9
Outside the loop: 11
```

Here, the counter increases by 2 each time.

We can also multiply the counter:

```python
count = 1

while count <= 10:
    print(count)
    count *= 2

print("Outside the loop:", count)
```

**Output:**

```
1
2
4
8
Outside the loop: 16
```

The loop follows whatever update operation we apply to the counter.

## **3. Infinite Loops**

What happens if we don't increase or change the counter?

```python
count = 1

while count <= 10:
    print(count)
```

The condition will always remain true because `count` never changes.

As a result, the loop keeps running forever. This is called an **infinite loop**.

An infinite loop can consume CPU and memory resources and may cause a program to become unresponsive or crash.

**Important:** Always make sure your loop has a proper stopping condition or an exit mechanism.

## **4. Using** `while True`

Sometimes, we don't know how many times a loop needs to execute. For example, we may want to keep asking the user for input until they decide to quit.

For this situation, we can use `while True`.

```python
while True:
    user_input = input("Enter a number or type 'quit' to stop: ")

    if user_input == "quit":
        break

    number = int(user_input)
    print("Square:", number ** 2)

print("Bye!")

```

**Example:**

```
Enter a number or type 'quit' to stop: 5
Square: 25

Enter a number or type 'quit' to stop: 91
Square: 8281

Enter a number or type 'quit' to stop: quit
Bye!
```

We check for `"quit"` before converting the input into an integer. Otherwise, converting `"quit"` into an integer would cause an error.

## **5. Understanding**`break`

The `break` statement immediately terminates the loop in which it appears.

```python
count = 1

while count <= 10:
    print(count)

    if count == 5:
        break

    count += 1

print("Loop finished")
```

When `count` becomes 5, `break` terminates the loop immediately.

**Where is **`break`**useful?**

Imagine searching through 100,000 student records to find a student with roll number 45.

Once you find that student, there is no need to continue checking the remaining records. You can use `break` to stop the loop.

This saves unnecessary processing time and resources.

## **6. Understanding**`continue`

The `continue` statement skips the remaining statements in the current iteration and moves to the next iteration.

```python
for i in range(1, 6):
    if i == 3:
        continue

    print(i)
```

**Output:**

```
1
2
4
5
```

When `i` becomes 3, the `continue` statement skips the `print()` statement.

The loop does not terminate. It continues with the next iteration.

### **Difference Between&#x20;**`break`**&#x20;and&#x20;**`continue`

| Statement  | What it does                                                 |
| ---------- | ------------------------------------------------------------ |
| `break`    | Terminates the entire loop.                                  |
| `continue` | Skips the current iteration and continues with the next one. |

An **iteration** means one complete round of loop execution.

For example, if a loop runs five times, it has five iterations.

Use `continue` carefully. If you skip the logic responsible for stopping a loop, you may accidentally create an infinite loop.

---

## **7. Introduction to the**`for`**Loop**

Python provides another type of loop called the `for` loop.

It is particularly useful when we know how many times we want to execute something or when we want to iterate over a collection of items.

To understand it, first learn the `range()` function.

### **Understanding**`range()`

The `range()` function can take three values:

```
range(start, stop, step)
```

- `start`: Starting value.
- `stop`: Ending boundary (not included).
- `step`: How much the value changes each time.

Example:

```python
for i in range(1, 5, 1):
    print(i)
```

**Output:**

```
1
2
3
4
```

Notice that 5 is not included.

The `stop` value is exclusive.

If we omit the step, Python automatically uses 1.

```python
for i in range(1, 5):    
    print(i)
```

This produces the same output.

---

### **Comparing**`while`**and;**`for`

The same task can be performed using either loop.

**Using**`while`**:**

```python
j = 1

while j <= 5:
    print(j)
    j += 1
```

**Using**`for`**:**

```python
for i in range(1, 6):
    print(i)
```

Both produce:

```
1
2
3
4
5
```

The `for` loop automatically handles the iteration, so we don't need to manually increase the counter.

## **8. Understanding the Step Value**

We can use different step values.

```python
for i in range(1, 10, 2):
    print(i)
```

**Output:**

```
1
3
5
7
9
```

The loop increases the value by 2 each time.

Remember that the ending value is not included.

## **9. Counting Backwards with a Negative Step**

We can also use a negative step to move backwards.

```python
for i in range(10, 0, -1):
    print(i)
```

**Output:**

```
10
9
8
7
6
5
4
3
2
1
```

We can also skip values while moving backwards:

```python
for i in range(10, 0, -2):
    print(i)
```

**Output:**

```
10
8
6
4
2
```

The `range()` function allows us to move forward or backward using different step values.

## **10. Using&#x20;**`break`**&#x20;and&#x20;**`continue`**&#x20;in a&#x20;**`for`**&#x20;Loop**

These statements work with both `while` and `for` loops.

**Using**`break`**:**

```python
for i in range(10, 0, -2):
    print(i)

    if i == 6:
        break
```

**Output:**

```
10
8
6
```

The loop terminates when `i` becomes 6.

**Using**`continue`**:**

```python
for i in range(10, 0, -2):
    if i == 6:
        continue

    print(i)
```

**Output:**

```
10
8
4
2
```

The iteration where `i` is 6 is skipped, but the remaining iterations continue.

## **11.**`for`**Loop with Strings**

A `for` loop can iterate over a string, not just numbers.

```python
for char in "TAB47":
    print(char)
```

**Output:**

```
T
A
B
4
7
```

Python processes each character individually.

We can also use the loop to access characters by their positions.

```python
for i in range(5):    
    print(i)
```

**Output:**

```
0
1
2
3
4
```

Python uses zero-based indexing, so the first position is 0.

This concept will become useful when working with strings, lists, and arrays.

## **12. Solving the Student Age Validation Problem Using a**`for`**Loop**

Previously, we wanted to collect and validate the ages of 60 students.

Without loops, we would have to write separate input and validation statements for every student.

With a `for` loop, we can solve the problem using just a few lines.

```python
for i in range(1, 61):
    age = int(input(f"Enter the age of student {i}: "))

    if age <= 0 or age > 150:
        print(f"Invalid age for student {i}")
    else:
        print(f"Valid age for student {i}")
```

Here:

- `range(1, 61)` processes students from 1 to 60.
- `i` represents the current student's number.
- We collect the student's age.
- We validate the age.
- We display the appropriate message.

If we want to process 6,000 students instead, we only need to change 61 to 6001.

This is one of the biggest advantages of loops: **write the logic once and execute it as many times as required.**

Also, if we need to change the validation rule, we only need to update it in one place.

## **13. Assignments: Practice with Loops**

### **Bronze: Multiplication Table**

Ask the user for a number and print its multiplication table.

Example:

```
Enter a number: 2

2 x 1 = 2
2 x 2 = 4
2 x 3 = 6
2 x 4 = 8
...
2 x 10 = 20
```

Use a `for` loop and `range()`.

### **Number Guessing Game**

Build a number guessing game using:

- Python's `random` module.
- A `while` loop.
- `break`.
- A variable to track attempts.

Requirements:

1. The program selects a random number between 1 and 100.
2. The user repeatedly guesses the number.
3. Display `Too high` if the guess is too high.
4. Display `Too low` if the guess is too low.
5. When the user guesses correctly, congratulate them.
6. Display the number of attempts.

### **Diamond Pattern Generator**

Create a diamond pattern based on the number entered by the user.

For example, if the user enters 4, generate a pattern that increases from 1 to 4 and then decreases from 3 to 1.

Practice using nested loops to generate the pattern.

These exercises will help strengthen your understanding of loops and problem-solving.

---

## **14. Nested Loops**

We can write one loop inside another loop. This is called **nested looping**.

Example:

```python
for i in range(1, 5):
    for j in range(1, 4):
        print(f"i = {i}, j = {j}")
```

The outer loop runs four times:

```
1, 2, 3, 4
```

For every iteration of the outer loop, the inner loop runs three times:

```
1, 2, 3
```

Therefore, the total number of executions is:
\[
4 \times 3 = 12
\]

**Output:**

```
i = 1, j = 1
i = 1, j = 2
i = 1, j = 3

i = 2, j = 1
i = 2, j = 2
i = 2, j = 3

i = 3, j = 1
i = 3, j = 2
i = 3, j = 3

i = 4, j = 1
i = 4, j = 2
i = 4, j = 3
```

We can also use three nested loops.

```python
for i in range(1, 5):
    for j in range(1, 4):
        for k in range(1, 3):
            print(i, j, k)
```

The total number of executions becomes:

\\[ 4 \times 3 \times 2 = 24 \\]

### **Is Nested Looping Bad?**

Not necessarily.

Nested loops are sometimes required to solve a problem. For example, comparing elements from two different lists may require two loops.

However, unnecessary nested loops should be avoided.

Why?

- They increase the number of operations.
- They consume more processing resources.
- They can make programs slower.
- They may increase memory usage depending on the operations performed.

For example, if one loop can solve a problem with 4 operations, adding another loop that runs 3 times can increase the total to 12 operations.

**Important:** First solve the problem correctly. Then consider optimization. Do not avoid necessary nested loops just because they are nested.

## **15. Introduction to Functions**

Now that we understand variables, input, conditions, and loops, let's look at another important Python concept: **functions**.

Suppose we have written the same validation logic several times for:

- Marks
- Age
- Temperature

Example:

```python
marks = int(input("Enter marks: "))

if marks < 0 or marks > 100:
    print("Invalid marks")
else:
    print("Valid marks")


age = int(input("Enter age: "))

if age <= 0 or age > 120:
    print("Invalid age")
else:
    print("Valid age")


temperature = int(input("Enter temperature: "))

if temperature < -50 or temperature > 60:
    print("Invalid temperature")
else:
    print("Valid temperature")
```

Notice that the same validation structure is repeated.

Only the variable names and validation limits change.

This creates **code redundancy**.

Python provides functions to help us organize reusable logic.

## **16. Creating a Function**

We use the `def` keyword to define a function.

Syntax:

```python
def function_name():
    # Function body
```

Example:

```python
def greet():
    print("Hello")
    print("Welcome to TAB47")
```

Here:

- `def` defines a function.
- `greet` is the function name.
- Parentheses `()` are used after the function name.
- The colon `:` indicates the beginning of the function body.
- Indented statements belong to the function body.

This is called a **function definition**.

## **17. Calling a Function**

Defining a function does not execute its code.

To execute it, we must call or invoke the function.

```python
def greet():
    print("Hello")
    print("Welcome to TAB47")


greet()
```

**Output:**

```
Hello
Welcome to TAB47
```

We can call the same function multiple times.

```python
def greet():
    print("Hello")
    print("Welcome to TAB47")


greet()
greet()
greet()
```

The same logic executes three times.

We don't need to write the same statements repeatedly.

### **Why Do We Use Functions?**

Functions allow us to:

- Write reusable code.
- Avoid unnecessary repetition.
- Organize code into smaller sections.
- Centralize business logic.
- Make programs easier to maintain.

The main idea is simple:

**Write the logic once inside a function and execute it whenever needed by calling that function.**

## **Key Takeaways**

| Concept       | Purpose                                        |
| ------------- | ---------------------------------------------- |
| `while`       | Repeats code while a condition is true.        |
| `for`         | Iterates over a sequence or a specified range. |
| `range()`     | Generates a sequence of numbers.               |
| `break`       | Immediately terminates a loop.                 |
| `continue`    | Skips the current iteration.                   |
| Infinite loop | A loop that does not terminate normally.       |
| Nested loop   | A loop inside another loop.                    |
| Function      | A reusable block of code.                      |
| `def`         | Defines a function.                            |
| Function call | Executes a function.                           |

**The next step:** Practice these concepts by solving problems yourself. Learning syntax is relatively easy; developing problem-solving skills takes consistent practice.