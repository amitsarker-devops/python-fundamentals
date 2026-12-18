# **Python Basics – Beginner-Friendly Notes**

## **1. Installing Python**

Before writing Python programs, we need to install Python on our computer.

The installation process depends on your operating system.

### **Windows**

1. Visit the official Python website: [Python Downloads](https://www.python.org/downloads/?utm_source=chatgpt.com).
2. Download a stable Python 3 version.
3. Run the installer.
4. Make sure to select **Add Python to PATH** during installation.
5. Complete the installation.

To check whether Python is installed, open Command Prompt and run:

```
python --version
```

It should display your installed Python version.

### **macOS**

If you have Homebrew installed, open the Terminal and run:

```
brew install python
```

Then check the version:

```
python3 --version
```

### **Linux**

Python is commonly available on Linux. You can check it using:

```
python3 --version
```

If it is not installed, install it using your Linux distribution's package manager.

**Important:** Use a stable Python 3 version. Avoid outdated versions such as Python 2.7.

## **2. Running Python in the Terminal**

You can execute Python directly from the terminal without creating a Python file.

For example:

```
python3
```

Now you can write Python statements directly:

```
3 + 3
```

Output:

```
6
```

You can also print something:

```
print("Hello, how are you?")
```

Output:

```
Hello, how are you?
```

### **When Do We Use Python in the Terminal?**

- To quickly test a small piece of code.
- To check whether something works.
- To perform simple calculations.
- To execute certain Python commands during development or system maintenance.

For regular programming, we generally write code inside an editor such as VS Code.

## **3. Choosing a Code Editor – VS Code**

A code editor is an application where we write and manage our programming code.

There are different options:

- VS Code
- Jupyter Notebook
- Google Colab
- Online Python compilers

The instructor uses **Visual Studio Code (VS Code)** because it supports multiple programming languages.

For example, you can use VS Code for:

- Python
- JavaScript
- Java
- Other programming languages

Using the same editor for different languages can make your development workflow easier.

Download it here: [Visual Studio Code](https://code.visualstudio.com/?utm_source=chatgpt.com).

**Remember:** You don't have to use VS Code. You can use another editor if you are comfortable with it. The Python code itself works the same way.

## **4. Important VS Code Extensions for Python**

Extensions add extra features to VS Code and make programming easier.

The instructor recommends installing these extensions:

| Extension       | Purpose                                              |
| --------------- | ---------------------------------------------------- |
| Python          | Provides Python language support.                    |
| Pylance         | Helps with code suggestions and error detection.     |
| Python Debugger | Helps find and understand errors while running code. |
| Python Indent   | Helps manage Python indentation.                     |

You can install them by following these steps:

1. Open VS Code.
2. Click the Extensions icon.
3. Search for the extension name.
4. Click Install.

### **What Is Error Lens?**

Error Lens is an optional VS Code extension.

It shows coding errors directly beside the line where the problem occurs.

For example, if you use a variable that has not been defined, Error Lens can highlight the problem immediately.

**Beginner recommendation:** You can use Error Lens initially to understand mistakes. Later, try disabling it so you can learn to read and understand Python error messages yourself.

## **5. Your First Python Program**

Let's create our first Python program.

In programming, the traditional first program is:

```
print("Hello World")
```

### **Understanding the Code**

- `print` is a built-in Python function.
- Parentheses `()` are used to pass information to the function.
- Double quotes `""` indicate that the content is a string (text).
- `Hello World` is the text we want to display.

Output:

```
Hello World
```

### **Creating a Python File**

Follow these steps:

1. Open VS Code.
2. Create a folder for your Python practice.
3. Create a new file.
4. Name it `basics.py`.
5. Write your Python code.
6. Save the file.
7. Run the program.

Example:

```
print("Hello World")
```

### **What Does **`.py`** Mean?**

The `.py` extension tells the computer that the file is a Python source-code file.

For example:

```
basics.py
```

You can write and execute Python code inside this file.

You can also run it from the terminal:

```
python3 basics.py
```

## **6. What Is **`print()`** Function?**

This is an important concept.

When a Python program runs, the computer performs calculations and processes instructions.

For example:

```
5 + 3
```

The computer calculates the result:

```
8
```

But as a developer, we need a way to see what is happening inside our program.

This is where the `print()` function becomes useful.

**The **`print()`** function displays information on the output screen (console).**

Example:

```
print(5 + 3)
```

Output:

```
8
```

Without `print()`, the calculation can still happen. Python does not need the `print()` function to exist as a programming language.

However, `print()` helps us see the result of our program.

### **What Is a Console?**

A console is the area where program output is displayed.

Think of it like a digital paper where your program displays information.

For example:

```
print("Hello")print(10)print(5 + 3)
```

Output:

```
Hello
10
8
```

## **Computer Output – Short Explanation**

Computer output evolved through four stages:

1. **Raw Electrical Signals:** Initially, computers produced electrical signals that humans could not understand directly.
2. **Blinking Lights:** Lights represented binary data (0s and 1s), but humans had to decode the patterns manually.
3. **Mechanical Printing:** Computers used printers to convert data into readable text on paper.
4. **Virtual Console:** Modern computers display output on a screen, making it easy for humans to read and understand.

**In Python:** The `print()` function displays program output on the console.

```
num1 = 5
num2 = 3
result = num1 + num2
print(result)
```

**Output:**

```
8
```

**Remember:** The console works like digital paper where we can see what our program produces.
**Remember:** `print()` – Displays a value on the console.


## **7. Understanding Variables with **`print()`**

A variable is a name used to store a value.

Example:

```
a = 10
b = 20
print(a)
print(b)
```

Output:

```
10
20
```

Here:

- `a` stores the value `10`.
- `b` stores the value `20`.
- `print(a)` displays the value stored in `a`.
- `print(b)` displays the value stored in `b`.

### **Changing a Variable's Value**

```
a = 10
print(a)
a = 25
print(a)
```

Output:

```
10
25
```

Why?

Because the value of `a` changes from `10` to `25`.

Python executes the statements one by one, from top to bottom.

## **8. Difference Between Text and Variables**

Look at these two examples.

**Example 1: Printing text**

```
print("a")
```
Output:
```
a
```

Here, `"a"` is a string. Python displays the letter `a` as text.

**Example 2: Printing a variable**

```
a = 10
print(a)
```
Output:
```
10
```

Here, `a` is a variable. Python displays the value stored inside it.

### **What Happens If the Variable Is Not Defined?**

```
print(a)
```

If you have not assigned any value to `a`, Python gives an error:

```
NameError: name 'a' is not defined
```

---

This means Python does not know what `a` refers to.

## **9. Understanding Python Errors**

An error does not mean you are a bad programmer.

An error tells you that something is wrong and helps you identify what needs to be corrected.

As a beginner, you will see errors regularly. Learning to understand them is an important part of programming.

### **A. Syntax Error**

Syntax means the rules of writing code in a particular programming language.

Every programming language has its own syntax rules.

Example:

```
print("Hello World"
```

Here, we forgot to close the parenthesis.

Python will show a syntax error because the statement is incomplete.

Correct code:

```
print("Hello World")
```

### **B. Name Error**

A NameError happens when Python cannot find a variable or name that you are trying to use.

Example:

```
print(a)
```

If `a` has not been defined, Python will show:

```
NameError: name 'a' is not defined
```

Correct code:

```
a = 10print(a)
```

Output:

```
10
```

**Beginner tip:** Whenever you get an error:

1. Read the error message.
2. Identify the line where the error occurred.
3. Understand what went wrong.
4. Correct the code.
5. Run the program again.

Don't be afraid of errors. They are part of learning programming.

## **10. What Are Comments in Python?**

Comments are written to explain code so that developers can understand what the program is doing.

Python ignores comments during program execution.

Example:

```
# This print statement displays the program status
print("Hello World")
```

Output:

```
Hello World
```

The line starting with `#` is a comment.

It is written for humans, not for Python to execute.

**Multiline Comments in Python:** Python doesn't have a dedicated multiline comment syntax. Use `#` at the beginning of each line.

```
# This is a comment# This is another comment# This is also a comment
```

**Note:** Triple quotes (`''' '''` or `""" """`) create multiline strings, not actual comments. They are commonly used for docstrings.

### **Why Do We Use Comments?**

- To explain what a particular line of code does.
- To make code easier to understand.
- To help other developers understand our logic.
- To remember why we wrote a particular piece of code.

## **11. Practice Assignments**

The instructor recommends practicing each concept before moving to the next topic.

The assignments are divided into three levels:

| Level  | Assignment                                        |
| ------ | ------------------------------------------------- |
| Bronze | Your first program – printing output.             |
| Silver | Build a receipt printer.                          |
| Gold   | Create a pattern using only `print()` statements. |

The purpose is to practice what you have learned.

### **Important Learning Advice**

- Complete the easy assignments first.
- Move to medium-level assignments afterward.
- Try the difficult assignments when you understand the basics.
- Don't skip practice and jump directly to the next topic.

The concepts you learn now will be used again in future topics.

## **12. Quick Revision**

| Concept             | Simple Explanation                                  |
| ------------------- | --------------------------------------------------- |
| Python              | A programming language.                             |
| Python installation | Setting up Python on your computer.                 |
| Terminal            | A place where you can execute commands.             |
| VS Code             | An editor used to write and manage code.            |
| Extension           | Adds extra features to VS Code.                     |
| `.py`               | File extension for Python files.                    |
| `print()`           | Displays output on the console.                     |
| Variable            | A named place to store a value.                     |
| Console             | Displays the program's output.                      |
| Syntax Error        | Happens when code breaks Python's writing rules.    |
| NameError           | Happens when Python cannot find a variable or name. |
| Comment             | An explanation in code that Python ignores.         |

## **Final Takeaway**

As a beginner, focus on understanding these basic things first:

1. Install Python correctly.
2. Learn how to use VS Code.
3. Understand how to create and run a `.py` file.
4. Learn how `print()` works.
5. Understand variables and basic errors.
6. Practice writing small Python programs.

**Don't just copy the code. Write it yourself, run it, make mistakes, read the errors, and fix them. That's how you learn programming.**