# Dictionaries in Python
student = {
    "name": "Alice",
    "age": 20,
    "major": "Computer Science"
}

print(student["name"])  # Output: Alice
print(student["age"])   # Output: 20 

student["age"] = 21  # changing Alice's age
print(student["age"])   # Output: 21

student["minor"] = "Mathematics"  # adding a new key-value pair
print(student)  # Output: {'name': 'Alice', 'age': 21, 'major': 'Computer Science', 'minor': 'Mathematics'}


# Nested dictionaries example
students = {
    "Alice": {"age": 20, "major": "Computer Science"},
    "Bob": {"age": 22, "major": "Mathematics"},
    "Charlie": {"age": 21, "major": "Physics"}
}


# Accessing data from the dictionary
print(students["Alice"]["age"])  # Output: 20
print(students["Bob"]["major"])  # Output: Mathematics
print(students["Charlie"]["age"])  # Output: 21

# Adding a new student to the dictionary
students["David"] = {"age": 23, "major": "Chemistry"}
students["Eve"] = {"age": 19, "major": "Biology"}

# Updating a student's information
students["Alice"]["age"] = 21  # Alice had a birthday!
students["Bob"]["major"] = "Statistics"  # Bob changed his major

# Removing a student from the dictionary
del students["Charlie"]  # Charlie graduated!

# Iterating through the dictionary
for student, info in students.items():
    print(f"{student}: Age {info['age']}, Major {info['major']}")

# get() method to safely access values - fails gracefully if the key doesn't exist
print(students.get("Alice", "Student not found"))  # Output: {'age': 21, 'major': 'Computer Science'}
print(students.get("Charlie", "Student not found"))  # Output: Student not found



# Sets in Python
# Creating a set
fruits = {"apple", "banana", "cherry"}
print(fruits)  # Output: {'banana', 'cherry', 'apple'}

# Adding an element to the set
fruits.add("orange")
print(fruits)  # Output: {'banana', 'cherry', 'apple', 'orange'}

# Removing an element from the set
fruits.remove("banana")
print(fruits)  # Output: {'cherry', 'apple', 'orange'}  

# Set operations
set_a = {1, 2, 3, 4}
set_b = {3, 4, 5, 6}    

# Union of two sets
union_set = set_a.union(set_b) # |
print(union_set)  # Output: {1, 2, 3, 4, 5, 6}  

# Intersection of two sets
intersection_set = set_a.intersection(set_b)  # &
print(intersection_set)  # Output: {3, 4}

# Difference of two sets
difference_set = set_a.difference(set_b)  # -
print(difference_set)  # Output: {1, 2} 

# Symmetric difference of two sets
symmetric_difference_set = set_a.symmetric_difference(set_b)  # ^
print(symmetric_difference_set)  # Output: {1, 2, 5, 6}

