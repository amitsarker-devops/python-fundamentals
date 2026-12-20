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

