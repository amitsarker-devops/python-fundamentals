# Introduction to Dictionaries

## Why Do We Need Dictionaries?

Consider storing student information using nested lists:

```
students = [
    ["Amit", 92, 1, "Pune"],
    ["Priya", 85, 2, "Mumbai"],
    ["Rahul", 67, 3, "Delhi"]
]
```

The problem is that you must remember the position of every piece of information.

For example:

- Index `0` = Name
- Index `1` = Marks
- Index `2` = Roll number
- Index `3` = City

As the data grows, remembering all these indexes becomes difficult.

Dictionaries solve this problem by allowing us to store data using meaningful keys.

## Creating a Dictionary

A dictionary stores data in **key-value pairs**.

Example:

```
student = {
    "name": "Amit",
    "marks": 92,
    "roll": 1,
    "city": "Pune"
}
```

Here:

- `name` is a key.
- `Amit` is its value.
- `marks` is a key.
- `92` is its value.

Dictionaries use curly brackets `{}`.

## Accessing Dictionary Values

Instead of accessing values using indexes, we use keys.

```
print(student["name"])
```

Output:

```
Amit
```

Accessing other values:

```
print(student["marks"])
print(student["roll"])
print(student["city"])
```

This makes accessing data much easier and more readable.

## Updating Dictionary Values

You can update an existing value directly using its key.

```
student["marks"] = 90

print(student["marks"])
```

Output:

```
90
```

The original value (`92`) is replaced with `90`.

Dictionaries also allow you to add new key-value pairs, which we will explore next.


Dictionaries make data easier to organize and access using meaningful keys.

