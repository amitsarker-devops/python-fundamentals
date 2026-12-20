with open("students.csv", "r") as file:
    data = file.readline().strip().split(",")  # read the first line (header) and split it into a list
    print(f"Columns: {data}")  # print the header list
    
    
    
    students = []
    for line in file:
        values = line.strip().split(",")  # split each line into a list of values
        student = {
            "name": values[0],
            "age": int(values[1]),
            "grade": values[2]
        }
        students.append(student)
    print(student)  # print the list of student dictionaries