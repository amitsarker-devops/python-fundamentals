# Require all those marks greater than 80

marks  = [75, 82, 90, 67, 88, 95, 70]

# Traditional way
high_marks = []
for mark in marks:
    if mark > 80:
        high_marks.append(mark)
print(high_marks)  # Output: [82, 90, 88, 95]

# Using list comprehension
high_marks_2 = [mark for mark in marks if mark > 80]
print(high_marks_2)  # Output: [82, 90, 88, 95]


# Squares of numbers from 1 to 10

# Traditional way
squares = []
for num in range(1, 11):
    squares.append(num ** 2)
print(squares)  # Output: [1, 4, 9, 16, 25, 36, 49, 64, 81, 100]

# Using list comprehension
squares_2 = [num ** 2 for num in range(1, 11)]
print(squares_2)  # Output: [1, 4, 9, 16, 25, 36, 49, 64, 81, 100]


# Convert all the strings in a list to uppercase

names = ['alice', 'bob', 'charlie', 'david']

# Traditional way
upper_names = []
for name in names:
    upper_names.append(name.upper())
print(upper_names)  # Output: ['ALICE', 'BOB', 'CHARLIE', 'DAVID']

# Using list comprehension
upper_names_2 = [name.upper() for name in names]
print(upper_names_2)  # Output: ['ALICE', 'BOB', 'CHARLIE', 'DAVID']        



# Making a dictionary from two lists

keys = ['a', 'b', 'c', 'd']
values = [1, 2, 3, 4]

# Traditional way
my_dict = {}
for i in range(len(keys)):
    my_dict[keys[i]] = values[i]
print(my_dict)  # Output: {'a': 1, 'b': 2, 'c': 3, 'd': 4}

# Using dictionary comprehension
my_dict_2 = {keys[i]: values[i] for i in range(len(keys))}
print(my_dict_2)  # Output: {'a': 1, 'b': 2, 'c': 3, 'd': 4}

# Using zip function with dictionary comprehension
my_dict_3 = {k: v for k, v in zip(keys, values)}
print(my_dict_3)  # Output: {'a': 1, 'b': 2, 'c': 3, 'd': 4}    



# Lamda functions - anynonymous functions - it's a function without a name - we can use it when we need a small function for a short period of time

square = lambda x: x ** 2
print(square(5))  # Output: 25


# Map function - it applies a function to all the items in an input list (or any iterable)
numbers = [1, 2, 3, 4, 5]
squared_numbers = list(map(lambda x: x ** 2, numbers))
print(squared_numbers)  # Output: [1, 4, 9, 16, 25] 

# Using a regular function with map - Without lambda function

def square_func(x):
    return x ** 2

squared_numbers_2 = list(map(square_func, numbers))
print(squared_numbers_2)  # Output: [1, 4, 9, 16, 25]


# Filter function - it filters the items in an input list (or any iterable) based on a condition
numbers = [1, 2, 3, 4, 5]
even_numbers = list(filter(lambda x: x % 2 == 0, numbers))
print(even_numbers)  # Output: [2, 4]

