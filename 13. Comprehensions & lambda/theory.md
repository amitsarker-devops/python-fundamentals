# **Python List Comprehensions**

## **11. What is a list comprehension?**

Previously, you used a regular `for` loop to create a new list.

For example, suppose you have a list of marks:

```
marks = [85, 92, 67, 78, 95, 43, 88]
```

You want to collect all marks greater than 80.

### **Traditional approach**

```
high_marks = []for mark in marks:    if mark > 80:        high_marks.append(mark)print(high_marks)
```

Output:

```
[85, 92, 95, 88]
```

This works perfectly.

However, Python provides a shorter way to write this using list comprehension.

### **List comprehension approach**

```
high_marks = [mark for mark in marks if mark > 80]print(high_marks)
```

Output:

```
[85, 92, 95, 88]
```

Both approaches produce the same result.

The general syntax is:

```
new_list = [expression for item in iterable if condition]
```

- `expression`: What you want to store.
- `item`: The current element.
- `iterable`: The collection you want to loop through.
- `condition`: An optional condition to filter elements.

## **12. Squaring numbers using list comprehension**

Suppose you have a list of numbers:

```
numbers = [1, 2, 3, 4, 5, 6]
```

You want to calculate the square of every number.

### **Traditional approach**

```
squares = []for n in numbers:    squares.append(n ** 2)print(squares)
```

Output:

```
[1, 4, 9, 16, 25, 36]
```

### **List comprehension approach**

```
squares = [n ** 2 for n in numbers]print(squares)
```

Output:

```
[1, 4, 9, 16, 25, 36]
```

Here, `n ** 2` is the expression that determines what goes into the new list.

## **13. Converting names to uppercase**

Suppose you have a list of names:

```
names = ["Amit", "Priya", "Rahul"]
```

You want to convert every name to uppercase.

### **Traditional approach**

```
upper_names = []for name in names:    upper_names.append(name.upper())print(upper_names)
```

Output:

```
['AMIT', 'PRIYA', 'RAHUL']
```

### **List comprehension approach**

```
upper_names = [name.upper() for name in names]print(upper_names)
```

Output:

```
['AMIT', 'PRIYA', 'RAHUL']
```

The `.upper()` method converts a string into uppercase.

**Important:** List comprehensions do not introduce a new capability. They provide a more concise way to perform operations you already know how to do with loops.

The lesson continues by exploring how to write these expressions effectively and when to use them.

