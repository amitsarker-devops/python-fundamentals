names = ["Alice", "Bob", "Charlie", "David", "Eve"]
print(names[0])  # Output: Alice
print(names[2])  # Output: Charlie
print(names[-1])  # Output: Eve
print(names[-3][2])  # Output: r

marks = [85, 90, 78, 92, 88]
print(marks[1])  # Output: 90
print(marks[-2])  # Output: 92

print(f"The marks for {names[0]} is {marks[0]}.")  # Output: The marks for Alice is 85.
print(f"The marks for {names[3]} is {marks[3]}.")  # Output: The marks for David is 92.


#append() method adds an element to the end of the list
names.append("Frank")
marks.append(95)
print(names)  # Output: ['Alice', 'Bob', 'Charlie', 'David', 'Eve', 'Frank']
print(marks)  # Output: [85, 90, 78, 92, 88, 95]

#insert() method adds an element at a specific index
names.insert(2, "Grace")
marks.insert(2, 82)
print(names)  # Output: ['Alice', 'Bob', 'Grace', 'Charlie', 'David', 'Eve', 'Frank']
print(marks)  # Output: [85, 90, 82, 78, 92, 88, 95]

#remove() method removes the first occurrence of an element from the list
names.remove("Charlie")
marks.remove(78)
print(names)  # Output: ['Alice', 'Bob', 'Grace', 'David', 'Eve', 'Frank']
print(marks)  # Output: [85, 90, 82, 92, 88, 95]        

#pop() method removes an element at a specific index and returns it
removed_name = names.pop(1)
removed_mark = marks.pop(1)
print(f"Removed name: {removed_name}, Removed mark: {removed_mark}")  # Output: Removed name: Bob, Removed mark: 90
print(names)  # Output: ['Alice', 'Grace', 'David', 'Eve', 'Frank']
print(marks)  # Output: [85, 82, 92, 88, 95]    

#del statement removes an element at a specific index without returning it
del names[3]
del marks[3]
print(names)  # Output: ['Alice', 'Grace', 'David', 'Frank']
print(marks)  #output: [85, 82, 92, 95]


#find highest and lowest marks
highest_mark = max(marks)
lowest_mark = min(marks)
print(f"The highest mark is {highest_mark}.")  # Output: The highest mark is 95.
print(f"The lowest mark is {lowest_mark}.")  # Output: The lowest mark is 82.

highest_mark = 0
for mark in marks:
    if mark > highest_mark:
        highest_mark = mark
print(f"The highest mark is {highest_mark}.")  # Output: The highest mark is 95.

#average marks
average_mark = sum(marks) / len(marks)
print(f"The average mark is {average_mark:.2f}.")  # Output: The average mark is 88.50.


cls_students = [
    [["Amit", "Mishra"], 92, 1],
    [["Priya", "Sangwan"], 85, 2],
    [["Rahul", "Singh"], 67, 3]
]

print(cls_students[2][0][0])


coordinates = (10, 20)
print(coordinates[0])  # Output: 10
print(coordinates[1])  # Output: 20

coordinates[0] = 30  # This will raise an error because tuples are immutable






