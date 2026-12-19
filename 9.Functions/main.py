surname = "Paliwal"

def greet(name):    
        print(f"Hello {surname}")
greet("Rajat")



def add_two_numbers(a, b):    
    return a + b
def calculate_square(number):    
    return number * number


result = calculate_square(add_two_numbers(4, 6))
print(result)


def validator(domain, value, min_value, max_value):    
    if value < min_value or value > max_value:        
        print(f"Invalid {domain}")    
    else:        
        print(f"Valid {domain}")
        
validator("marks", 12, 0, 100)
validator("age", 99, 0, 120)
validator("temperature", -5, 0, 50)