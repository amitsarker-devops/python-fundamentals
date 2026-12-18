# **Python Functions, Parameters, Return Values, and Data Structures**

## **1. Creating and Calling a Function**

A function is a reusable block of code.

```
def greet():    print("Hello!")    print("Welcome to Python!")
```

- `def` is used to define a function.
- The indented code is the function body.
- Calling the function executes its code.

```
greet()
```

**Important:** Defining a function does not execute it. You must call it.

## **2. Passing Parameters to Functions**

Parameters allow us to pass different values to the same function instead of repeating code.

```
def greet(name):    print(f"Hello {name}")    print(f"{name}, welcome to Batch 47!")greet("Rajat")greet("Amit")greet("Priya")
```

Output:

```
Hello Rajat
Hello Amit
Hello Priya
```

- `name` is a parameter.
- `"Rajat"`, `"Amit"`, and `"Priya"` are arguments.
- The passed value is assigned to the parameter during the function call.

## **3. Local and Global Variables**

Variables can be accessed depending on their scope.

- **Global variable:** Defined outside a function.
- **Local variable:** Defined inside a function or passed as a parameter.

```
name = "Prakash"def greet(name):    print(name)greet("Rajat")
```

Output:

```
Rajat
```

The function uses its local parameter `name`, not the global variable.

If a function uses a variable that is not defined locally, it can access the global variable.

```
surname = "Paliwal"def greet(name):    print(f"Hello {surname}")greet("Rajat")
```

**Best practice:** Pass required values through parameters instead of depending unnecessarily on global variables. This makes functions easier to understand, test, and maintain.

## **4. Passing Multiple Parameters**

A function can accept multiple parameters.

```
def greet(name, surname):    print(f"Hello {name} {surname}")    print(f"Welcome to Batch 47!")greet("Rajat", "Paliwal")
```

You can pass three, four, or more parameters when needed. However, avoid passing too many parameters because the function becomes difficult to understand.

## **5. Modular Code and Separation of Concerns**

Functions help us divide a large program into smaller, manageable parts.

For example:

- Function A handles one task.
- Function B handles another task.
- Function C handles another task.

Each function should have a clear responsibility.

This is called **separation of concerns**.

Benefits:

- Less repeated code.
- Better readability.
- Easier debugging and maintenance.
- Easier collaboration when multiple developers work on the same project.

## **6. Understanding&#x20;**`return`**&#x20;vs&#x20;**`print`

These two are different.

- `print()` displays a value on the console.
- `return` sends a value back to the place where the function was called.

Example:

```
def add_two_numbers(a, b):    return a + bresult = add_two_numbers(4, 6)print(result)
```

Output:

```
10
```

We can also pass the returned value directly to another function.

```
def add_two_numbers(a, b):    return a + bdef calculate_square(number):    return number * numberresult = calculate_square(add_two_numbers(4, 6))print(result)
```

Output:

```
100
```

Here is what happens:

1. `add_two_numbers(4, 6)` returns `10`.
2. The value `10` is passed to `calculate_square()`.
3. The second function returns `100`.

**Remember:** `print()` displays a result, while `return` makes the result available for further use.

A function can return integers, floats, strings, booleans, and other data types.

## **7. Using Functions for Validation**

Instead of writing separate validation logic for marks, age, and temperature, we can create one reusable function.

```
def validator(domain, value, min_value, max_value):    if value < min_value or value > max_value:        print(f"Invalid {domain}")    else:        print(f"Valid {domain}")
```

Now call the same function with different values:

```
validator("marks", 12, 0, 100)validator("age", 99, 0, 120)validator("temperature", -5, 0, 50)
```

The same function handles all three cases.

**Main advantage:** If the validation logic changes, we only need to update one function.

## **8. Default Parameter Values**

Python allows us to assign default values to parameters.

```
def power(base, exp=2):    return base ** expprint(power(5))print(power(5, 3))
```

Output:

```
25
125
```

- If we do not pass `exp`, Python uses its default value of `2`.
- If we pass `3`, it overrides the default value.

Default parameters are useful when a value is optional or has a commonly used default.

## **9. Using&#x20;**`*args`**&#x20;for Multiple Arguments**

Sometimes we do not know how many arguments will be passed to a function.

Python provides `*args` for this purpose.

```
def total(*numbers):    result = 0    for num in numbers:        result += num    return resultprint(total(1, 2, 3, 4, 5))print(total(4, 5, 92))
```

Output:

```
15
101
```

- `*numbers` collects multiple positional arguments.
- Inside the function, `numbers` behaves like a tuple.
- We can loop through its values.
- We can pass different numbers of arguments.

`*args` is useful when a function needs to accept a variable number of positional arguments.

## **10. Good Practices for Writing Functions**

Keep these points in mind:

1. Use meaningful function names, such as `calculate_total_of_numbers()` instead of `total()`.
2. Use meaningful parameter and variable names.
3. Avoid putting too much logic inside one function.
4. Divide large tasks into smaller functions.
5. Follow the principle of **Single Responsibility**: each function should have one clear responsibility.
6. Avoid unnecessary dependence on global variables.
7. Use `return` when you need to reuse a function's result.

## **11. Introduction to Data Structures**

So far, we have learned the basic Python concepts:

- `print()`
- Variables and data types
- Input and type conversion
- Operators and expressions
- Conditional statements
- Loops
- Functions

These concepts help us write Python programs.

However, real-world applications work with large amounts of data. For example, an application may store thousands or millions of people's information.

We need ways to organize and manage that data efficiently.

This is where **Data Structures** come in.

Some examples include:

- Arrays and lists
- Linked lists
- Stacks and queues
- Trees
- Graphs

Data structures help us organize data and solve problems more effectively.

The next topics will focus on understanding how data structures work, how data is stored, and how different values can be connected.

After that, the course will move towards:

1. Error handling
2. File management
3. Object-Oriented Programming (OOP)
4. Advanced Python concepts

## **12. First Data Structure Problem: Separating String Data**

Let's start with a simple example.

Suppose we have this string:

```
line = "Rajat Paliwal,rajat@gmail.com,Pune"
```

We want to separate it into three variables:

```
name = "Rajat Paliwal"email = "rajat@gmail.com"city = "Pune"
```

One possible starting point is to loop through each character:

```
for character in line:    print(character)
```

We can observe that commas separate the three pieces of information.

However, simply checking for commas is not enough. We also need to identify whether a comma is the first or second one and store the correct part.

We could try using:

- A comma counter.
- Temporary variables.
- String accumulation.
- Conditional statements.

But this approach becomes complicated, especially when more fields are added.

**The goal is to find a simpler and more efficient way to separate the data stored in a string.**