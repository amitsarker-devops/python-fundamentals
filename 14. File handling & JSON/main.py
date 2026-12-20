# file handling 


with open('data.txt', 'w') as file:                     # how with works - it automatically closes the file after the block of code is executed
                                                        # Avoid using open() without with statement as it may lead to resource leaks if the file is not closed properly
    file.write('Hello, this is a sample text file.\n')
    file.write('It contains multiple lines of text.\n')
    file.write('File handling in Python is straightforward.\n')

f = open('data.txt', 'r')                                   # open the file in read mode
content = f.read()                                          # read the content of the file
print(content)                                              # print the content of the file
f.close()                                                   # close the file
# close() is important to free up system resources and avoid potential issues with file access.
# If you forget to close the file, it may lead to resource leaks and unexpected behavior in your program.


with open('data.txt', 'a') as file:                     # using with statement to append to the file
    file.write('This is a new line added to the file.\n')
    file.write('Appending data to the file is easy.\n')
    file.write('Make sure to use the correct mode when opening the file.\n')
    file.write('Always close the file after writing to it.\n')
    
with open('data.txt', 'r') as file:                     # using with statement to read the file
    content = file.read()                                  # read the content of the file
    print(content)                                         # print the content of the file  
    print(content.splitlines())                                   # split the content into lines and print as a list
    print(content.splitlines()[0])                                # print the first line of the content
    
with open('students.csv', 'w') as f:                        # using with statement to write to the file
    f.write('Name,Age,Grade\n')
    f.write('Alice,20,A\n')
    f.write('Bob,22,B\n')
    f.write('Charlie,21,A\n')

with open('students.csv', 'r') as f:
    header = f.readlines().strip().split(',')  # read the first line (header) and split it into a list
    print(f"Columns: {header}")  # print the header list