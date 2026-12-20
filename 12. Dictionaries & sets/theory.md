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

# **Python Dictionaries, Sets, and Comprehensions**

## **1. Updating and adding dictionary items**

You can update an existing key's value or add a completely new key to a dictionary.

```
student = {    "name": "Amit",    "marks": 92,    "roll": 1,    "city": "Pune"}# Update an existing valuestudent["marks"] = 90# Add a new key-value pairstudent["grade"] = "A+"print(student)
```

**Output:**

```
{    'name': 'Amit',    'marks': 90,    'roll': 1,    'city': 'Pune',    'grade': 'A+'}
```

This means you can modify both keys' values and add new key-value pairs.

When learning a new concept, experiment with it. Try changing values, adding items, and testing what happens. Understanding how something works is more important than memorising every detail.

## **2. Accessing dictionary values: Direct access vs&#x20;**`get()`

You can access a dictionary value directly using its key.

```
print(student["marks"])
```

Output:

```
90
```

However, what happens if you try to access a key that does not exist?

```
print(student["markss"])
```

Python raises a `KeyError` because `markss` is not an existing key.

To avoid this, you can use the `get()` method.

```
print(student.get("marks"))
```

Output:

```
90
```

You can also provide a default value:

```
print(student.get("markss", "Not found"))
```

Output:

```
Not found
```

The advantage of `get()` is that it allows your program to handle missing keys gracefully instead of immediately raising a `KeyError`.

**Best practice:** Use `get()` when a key might not exist. Use direct access when you know the key must exist.

## **3. Deleting dictionary items**

You can delete a key-value pair using `del`.

```
del student["grade"]print(student)
```

This removes the `grade` key and its associated value.

### **Using&#x20;**`pop()`

If you want to remove a key and also retrieve its value, use `pop()`.

```
removed_value = student.pop("city")print(removed_value)
```

Output:

```
Pune
```

The `city` key is removed from the dictionary, and its previous value is returned.

### **Dictionary CRUD operations**

CRUD stands for:

- **Create:** Add a new key-value pair.
- **Read:** Access a value using its key or `get()`.
- **Update:** Change an existing value.
- **Delete:** Remove a key using `del` or `pop()`.

## **4. Storing multiple students using a list of dictionaries**

A dictionary is useful for storing information about one student. But how do we store information about multiple students?

We can create a list containing multiple dictionaries.

```
students = [    {        "name": "Amit",        "marks": 92,        "roll": 1,        "city": "Pune"    },    {        "name": "Priya",        "marks": 82,        "roll": 2,        "city": "Mumbai"    },    {        "name": "Rahul",        "marks": 72,        "roll": 3,        "city": "Delhi"    }]
```

Each element in this list is a dictionary representing one student.

### **Finding a student using a loop**

Suppose you want to find Priya's marks.

```
for student in students:    if student["name"] == "Priya":        print(student["marks"])
```

Output:

```
82
```

Here, the loop checks each student's name until it finds Priya.

### **A better structure: Dictionary of dictionaries**

Instead of searching through a list, we can use student names as dictionary keys.

```
students = {    "Amit": {        "marks": 92,        "roll": 1,        "city": "Pune"    },    "Priya": {        "marks": 82,        "roll": 2,        "city": "Mumbai"    },    "Rahul": {        "marks": 72,        "roll": 3,        "city": "Delhi"    }}
```

Now you can access Priya's marks directly:

```
print(students["Priya"]["marks"])
```

Output:

```
82
```

You do not need to loop through every student to find Priya.

This is called direct key-based access. It is generally much faster for lookups than searching through a list one item at a time.

## **5. Nested dictionaries and API responses**

In real-world backend development, you will frequently work with nested data structures.

For example, an API might return information about multiple users:

```
response = {    "status": "success",    "data": {        "users": [            {"id": 1, "name": "Raj", "active": True},            {"id": 2, "name": "Amit", "active": False},            {"id": 3, "name": "Priya", "active": True},            {"id": 4, "name": "Rahul", "active": True}        ],        "total": 4    }}
```

Suppose you want to find all active users.

```
for user in response["data"]["users"]:    if user["active"]:        print(user["name"])
```

Output:

```
Raj
Priya
Rahul
```

Notice how the data is structured:

- The main response is a dictionary.
- Its `data` value is another dictionary.
- The `users` value is a list.
- Each user inside that list is a dictionary.

This combination of lists and dictionaries is extremely common in backend applications and API responses.

## **6. Sets**

A set is a collection of unique values.

Unlike lists, sets do not allow duplicate elements.

```
cities = ["Pune", "Mumbai", "Delhi", "Pune", "Mumbai"]print(cities)
```

Output:

```
['Pune', 'Mumbai', 'Delhi', 'Pune', 'Mumbai']
```

Now convert it into a set:

```
cities = {"Pune", "Mumbai", "Delhi", "Pune", "Mumbai"}print(cities)
```

Output:

```
{'Pune', 'Mumbai', 'Delhi'}
```

Python automatically removes duplicate values.

**Mental model:** Use a set when you need unique items.

### **Checking membership**

You can check whether a value exists in a set using `in`.

```
cities = {"Pune", "Mumbai", "Delhi"}print("Pune" in cities)
```

Output:

```
True
```

Sets are particularly useful for membership checks and removing duplicates.

### **Set operations**

Let's create two sets:

```
set_a = {1, 2, 3, 4}set_b = {3, 4, 5, 6}
```

**Intersection (**`&`**)**

Returns elements common to both sets.

```
print(set_a & set_b)
```

Output:

```
{3, 4}
```

**Union (**`|`**)**

Combines elements from both sets without duplicates.

```
print(set_a | set_b)
```

Output:

```
{1, 2, 3, 4, 5, 6}
```

**Difference (**`-`**)**

Returns elements present in the first set but not in the second.

```
print(set_a - set_b)
```

Output:

```
{1, 2}
```

Similarly:

```
print(set_b - set_a)
```

Output:

```
{5, 6}
```

## **7. Choosing the right data structure**

You have now learned four important Python data structures.

| Data structure | Main characteristics                   | When to use                                         |
| -------------- | -------------------------------------- | --------------------------------------------------- |
| List           | Ordered, mutable, duplicates allowed   | When you need an ordered collection that can change |
| Tuple          | Ordered, immutable, duplicates allowed | When data should remain fixed                       |
| Dictionary     | Key-value pairs                        | When you need to retrieve information using a key   |
| Set            | Unique elements, unordered             | When you need uniqueness and membership checks      |

### **How to choose**

- Need ordered data? Use a list or tuple.
- Need to modify the data? Use a list.
- Need fixed data that should not change? Use a tuple.
- Need fast key-based lookups? Use a dictionary.
- Need unique values? Use a set.

In real-world applications, lists and dictionaries are frequently used together.

For example:

```
students = [    {"name": "Amit", "marks": 92},    {"name": "Priya", "marks": 82},    {"name": "Rahul", "marks": 72}]
```

This structure is a list of dictionaries.

You can also create dictionaries containing lists, dictionaries containing other dictionaries, and lists containing other lists.

## **8. Parallel lists vs a list of dictionaries**

Consider this example:

```
names = ["Amit", "Priya", "Rahul"]marks = [92, 82, 72]cities = ["Pune", "Mumbai", "Delhi"]
```

These are called parallel lists because information about each student is stored at the same index across multiple lists.

For example:

- `names[1]` is Priya.
- `marks[1]` is 82.
- `cities[1]` is Mumbai.

Suppose Priya leaves the school. You must remove her information from all three lists.

```
names.pop(1)marks.pop(1)cities.pop(1)
```

This can become difficult to maintain when you have many attributes. If you accidentally remove an item from only one list, the data becomes inconsistent.

### **Better approach: List of dictionaries**

```
students = [    {"name": "Amit", "marks": 92, "city": "Pune"},    {"name": "Priya", "marks": 82, "city": "Mumbai"},    {"name": "Rahul", "marks": 72, "city": "Delhi"}]
```

Now you can remove Priya using a list comprehension:

```
students = [    student for student in students    if student["name"] != "Priya"]print(students)
```

The result contains only Amit and Rahul.

This approach keeps each student's information together, making the data easier to manage.

## **9. Assignments: Applying dictionaries and sets**

The lesson introduces three practical assignments.

**Assignment 1: Contact Manager**

Build a contact manager using dictionary CRUD operations.

Requirements:

- Add a contact.
- Search for a contact by name.
- Delete a contact.
- Display all contacts.
- Use a menu loop to allow repeated operations.

**Assignment 2: Word Frequency Counter**

Given a paragraph of text:

- Count how many times each word appears.
- Make the counting case-insensitive.
- Report each word and its frequency.
- Sort the results by frequency.
- Display the total number of unique words.
- Display the most common and least common words.

For example, `The` and `the` should be treated as the same word.

**Assignment 3: Product Inventory Management**

Create a product inventory system using nested dictionaries and lists.

Each product should have:

- Name
- Quantity
- Price
- Category

Requirements:

- Add a product.
- Update a product.
- Display inventory.
- Search products by category.
- Calculate the total inventory value.
- Generate low-stock alerts.

This assignment combines several concepts you have learned and resembles basic inventory operations in real-world applications.

## **10. Moving from fundamentals to intermediate Python**

You have covered the major Python fundamentals:

- Variables and data types.
- Input and output.
- Operators and conditional statements.
- Loops and functions.
- Strings.
- Lists and tuples.
- Dictionaries and sets.
- Data storage, retrieval, updating, and deletion.

The next stage focuses on writing cleaner, more readable, and more robust Python programs.

The upcoming topics are:

1. **Comprehensions:** Write collections using a shorter and more expressive syntax.
2. **Lambda functions:** Create small anonymous functions.
3. **Error handling:** Handle errors gracefully without unnecessarily breaking program execution.
4. **File management:** Read from and write to files.