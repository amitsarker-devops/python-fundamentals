# **Python Functions, Parameters, Return Values, and Data Structures**

## **1. Introduction to Functions**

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

## **2. Creating a Function**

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

## **3. Calling a Function**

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


## **4. Creating and Calling a Function**

A function is a reusable block of code.

```python
def greet():    
    print("Hello!")    
    print("Welcome to Python!")
```

- `def` is used to define a function.
- The indented code is the function body.
- Calling the function executes its code.

```
greet()
```

**Important:** Defining a function does not execute it. You must call it.

## **5. Passing Parameters to Functions**

Parameters allow us to pass different values to the same function instead of repeating code.

```python
def greet(name):    
    print(f"Hello {name}")    
    print(f"{name}, welcome to Batch 47!")

greet("Rajat")
greet("Amit")
greet("Priya")
```

Output:

```
Hello Rajat
Rajat, welcome to Batch 47!
Hello Amit
Amit, welcome to Batch 47!
Hello Priya
Priya, welcome to Batch 47!
```

- `name` is a parameter.
- `"Rajat"`, `"Amit"`, and `"Priya"` are arguments.
- The passed value is assigned to the parameter during the function call.

## **6. Local and Global Variables**

Variables can be accessed depending on their scope.

- **Global variable:** Defined outside a function.
- **Local variable:** Defined inside a function or passed as a parameter.

```python
name = "Prakash"
def greet(name):    
    print(name)

greet("Rajat")
```

Output:

```
Rajat
```

The function uses its local parameter `name`, not the global variable.

If a function uses a variable that is not defined locally, it can access the global variable.

```python
surname = "Paliwal"
def greet(name):    
    print(f"Hello {surname}")
greet("Rajat")
```

Output:

```
Hello Paliwal
```

**Best practice:** Pass required values through parameters instead of depending unnecessarily on global variables. This makes functions easier to understand, test, and maintain.

```python
#Global
name = "Prakash"

def greet(name):
    #local
    print(f"The value of passed parameter name is : {name}" )
    print(f"Hello {name}")
    print(f"{name},welcome to Tab47")

greet("Rajat")
```

### Variable Scope & The LEGB Rule

* **Global scope (`name = "Prakash"`):** Defined outside all functions, this variable exists across the entire file and remains untouched at `"Prakash"`.
* **Local scope (`def greet(name):`):** Function parameters automatically act as local variables that exist only while the function runs.
* **Name shadowing:** Because Python searches Local scope before Global scope, `greet("Rajat")` temporarily shadows the global `name` with its own local parameter (`"Rajat"`).
* **Memory isolation:** Once `greet()` finishes executing, the local `name` disappears, while the global `name` still points to `"Prakash"`.

#### The LEGB Lookup Order
**LEGB** stands for **Local, Enclosing, Global, and Built-in**—the exact order Python searches from innermost to outermost to resolve a variable name:

* **L — Local:** Variables created inside the current function (including its parameters).
* **E — Enclosing:** Variables in outer functions when you have nested functions (one function inside another).
* **G — Global:** Variables defined at the top level of the script or module.
* **B — Built-in:** Names that Python reserves and pre-loads automatically (like `print`, `len`, `int`, or `id`).

```python
name = "Prakash"  # Global (G)

def greet(name):  # Local (L) parameter shadows global 'name'
    print(f"Hello {name}")

greet("Rajat")    # Prints: Hello Rajat (stops at Local scope)
print(name)       # Prints: Prakash (Global scope remains unchanged)
```

## **7. Passing Multiple Parameters**

A function can accept multiple parameters.

```python
def greet(name, surname):    
    print(f"Hello {name} {surname}")    
    print(f"Welcome to Batch 47!")
greet("Rajat", "Paliwal")
```

You can pass three, four, or more parameters when needed. However, avoid passing too many parameters because the function becomes difficult to understand.

## **8. Modular Code and Separation of Concerns**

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

## **9. Understanding**`return` **and** `print`

These two are different.

- `print()` displays a value on the console.
- `return` sends a value back to the place where the function was called.

Example:

```python
def add_two_numbers(a, b):    
    return a + b
result = add_two_numbers(4, 6)
print(result)
```

Output:

```
10
```

We can also pass the returned value directly to another function.

```python
def add_two_numbers(a, b):    
    return a + b
def calculate_square(number):    
    return number * number
result = calculate_square(add_two_numbers(4, 6))
print(result)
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

## **10. Using Functions for Validation**

Instead of writing separate validation logic for marks, age, and temperature, we can create one reusable function.

```python
def validator(domain, value, min_value, max_value):    
    if value < min_value or value > max_value:        
        print(f"Invalid {domain}")    
    else:        
        print(f"Valid {domain}")
```

Now call the same function with different values:

```python
validator("marks", 12, 0, 100)
validator("age", 99, 0, 120)
validator("temperature", -5, 0, 50)
```

The same function handles all three cases.

**Main advantage:** If the validation logic changes, we only need to update one function.

## **11. Default Parameter Values**

Python allows us to assign default values to parameters.

```python
def power(base, exp=2):    
    return base ** exp

print(power(5))
print(power(5, 3))
```

Output:

```
25
125
```

- If we do not pass `exp`, Python uses its default value of `2`.
- If we pass `3`, it overrides the default value.

Default parameters are useful when a value is optional or has a commonly used default.

## **12. Using**`*args`**for Multiple Arguments**

Sometimes we do not know how many arguments will be passed to a function.

Python provides `*args` for this purpose.

```python
def total(*numbers):    
    result = 0    
    for num in numbers:        
        result += num    
        return result
print(total(1, 2, 3, 4, 5))
print(total(4, 5, 92))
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

## **13. Good Practices for Writing Functions**

Keep these points in mind:

1. Use meaningful function names, such as `calculate_total_of_numbers()` instead of `total()`.
2. Use meaningful parameter and variable names.
3. Avoid putting too much logic inside one function.
4. Divide large tasks into smaller functions.
5. Follow the principle of **Single Responsibility**: each function should have one clear responsibility.
6. Avoid unnecessary dependence on global variables.
7. Use `return` when you need to reuse a function's result.