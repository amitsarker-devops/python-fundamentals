# Python Strings and Introduction to Lists

## **Introduction to Data Structures**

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


## **First Data Structure Problem: Separating String Data**

Let's start with a simple example.

Suppose we have this string:

```python
line = "Rajat Paliwal,rajat@gmail.com,Pune"
```

We want to separate it into three variables:

```python
name = "Rajat Paliwal"
email = "rajat@gmail.com"
city = "Pune"
```

One possible starting point is to loop through each character:

```python
for character in line:    
    print(character)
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

## 1. Accessing Characters in a String

A string is a sequence of characters. Each character has an index (position).

Example:

```python
name = "Python"

print(name[0])  # P
print(name[1])  # y
print(name[5])  # n
```

**Important:** Python indexing starts from `0`, not `1`.

### Negative Indexing

Python also allows us to access characters from the end of a string.

```python
name = "Python"

print(name[-1])  # n
print(name[-2])  # o
print(name[-6])  # P
```

- `0` starts from the left.
- `-1` starts from the right.
- An index outside the valid range causes an `IndexError`.

Spaces are also treated as characters.

```python
text = "Hello World"

print(text[5])  # Space
print(text[6])  # W
```

## 2. String Slicing

Slicing allows us to extract a specific part of a string.

**Syntax:**

```python
string[start:stop]
```

The start index is included, but the stop index is excluded.

Example:

```python
text = "Hello World"

print(text[0:5])  # Hello
print(text[0:6])  # Hello 
print(text[6:11]) # World
print(text[7:10]) # orl
```

You can also use negative indexes:

```python
print(text[-5:])  # World
print(text[-4:-1]) # orl
```

### Slicing with Steps

You can use a third value to control how many characters to skip.

**Syntax:**

```python
string[start:stop:step]
```

Example:

```python
text = "Hello World"

print(text[::2])   # HloWrd
print(text[::3])   # HlWl
print(text[::-1])  # dlroW olleH
```

- `2` means take every second character.
- `3` means take every third character.
- `-1` reverses the string.

Remember: Slicing uses three values: **Start, Stop, and Step.**

## 3. Strings Are Immutable

Immutable means that the original string cannot be changed character by character.

For example:

```python
name = "Python"

name[0] = "J"  # TypeError
```

Python does not allow this operation.

However, you can create a new string and assign it to the same variable.

```python
name = "Python"

name = "J" + name[1:]

print(name)  # Jython
```

The original string was not modified. A new string was created, and the variable now refers to it.

**Remember:**
- You cannot modify an individual character in a string.
- You can assign a completely new string to the variable.

## 4. Essential String Methods

Python provides built-in methods to work with strings.

Let's use this example:

```python
text = "  Hello World  "
```

### 4.1 strip()

Removes whitespace from the beginning and end of a string.

```python
print(text.strip())
# Hello World
```

### 4.2 lower()

Converts all characters to lowercase.

```python
text = "Hello World"

print(text.lower())
# hello world
```

### 4.3 upper()

Converts all characters to uppercase.

```python
print(text.upper())
# HELLO WORLD
```

### 4.4 replace()

Replaces one part of a string with another.

```python
text = "Hello World"

print(text.replace("World", "Python"))
# Hello Python
```

### 4.5 split()

Splits a string into multiple parts using a delimiter.

```python
text = "Hello,World"

parts = text.split(",")

print(parts)
# ['Hello', 'World']
```

You can access individual parts using indexes.

```python
print(parts[0])  # Hello
print(parts[1])  # World
```

The result of `split()` is a list, not a single string.

### 4.6 find()

Finds the position of a character or substring.

```python
text = "Hello World"

print(text.find("W"))
# 6
```

If the substring does not exist, `find()` returns `-1`.

If the substring appears multiple times, `find()` returns the position of its first occurrence.

### 4.7 count()

Counts how many times a character or substring appears.

```python
text = "Hello World"

print(text.count("l"))
# 3
```

### 4.8 join()

Combines multiple strings into one string.

```python
words = ["Python", "is", "fun"]

sentence = " ".join(words)

print(sentence)
# Python is fun
```

Here, a space is placed between each word.

## 5. Solving a Practical String Problem

Suppose we have the following data:

```python
line = "Rajat Paliwal, rajat@gmail.com, Pune"
```

We want to store the name, email, and city in three separate variables.

We can solve this using `split()` and `strip()`.

```python
line = "Rajat Paliwal, rajat@gmail.com, Pune"

parts = line.split(",")

name = parts[0].strip()
email = parts[1].strip()
city = parts[2].strip()

print(name)
print(email)
print(city)
```

Output:

```text
Rajat Paliwal
rajat@gmail.com
Pune
```

**What happened?**

1. `split(",")` separated the data wherever a comma appeared.
2. The result was stored in a list.
3. Index `0` contains the name.
4. Index `1` contains the email.
5. Index `2` contains the city.
6. `strip()` removed unnecessary whitespace.

This is much simpler than manually checking every comma using loops and conditions.

## 6. Checking Whether a String Contains Something

Python provides the `in` keyword to check whether a character or substring exists inside a string.

```python
email = "rajat@gmail.com"

print("@" in email)
# True

print("y" in email)
# False

print("gmail" in email)
# True
```

It returns:
- `True` if the character or substring exists.
- `False` if it does not exist.

You can also use `find()` when you need the position.

## 7. F-Strings

F-strings allow you to combine text and variables easily.

```python
name = "Rajat"
age = 25

print(f"My name is {name} and I am {age} years old.")
```

Output:

```text
My name is Rajat and I am 25 years old.
```

You can also perform calculations inside f-strings.

```python
print(f"Total: {3 + 4}")
# Total: 7
```

## 8. Important String Methods to Remember

| Method | Purpose |
|---|---|
| `strip()` | Removes leading and trailing whitespace |
| `lower()` | Converts to lowercase |
| `upper()` | Converts to uppercase |
| `replace()` | Replaces part of a string |
| `split()` | Splits a string into a list |
| `find()` | Finds the position of a substring |
| `count()` | Counts occurrences |
| `join()` | Combines strings |
| `in` | Checks whether a substring exists |

You do not need to memorize every method. Understand what each method does and know when to use it.

# Key Takeaways

1. Strings are sequences of characters.
2. Python indexing starts from `0`.
3. Negative indexing starts from the end using `-1`.
4. Slicing extracts part of a string using `start:stop:step`.
5. Strings are immutable.
6. Python provides built-in string methods such as `strip()`, `split()`, `replace()`, and `join()`.
7. `in` checks whether a substring exists.
8. F-strings combine text and variables.

**Practice these concepts by writing code yourself. Understanding when and why to use a method is more important than memorizing its name.**