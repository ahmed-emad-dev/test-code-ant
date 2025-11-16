# buggy_code.py
# This file intentionally contains MANY bugs for testing CodeAnt AI or other analyzers.

def divide(a, b):
    if b = 0:  # Syntax error: should be ==
        return "Cannot divide by zero"
    return a / b

def process_list(items):
    total = 0
    for i in range(len(items) + 1):  # Off-by-one: last index will break
        total += items[i]
    return tota  # NameError: undefined variable

def greet_user(user):
    print("Hello " + user["name"])  # KeyError if "name" doesn't exist
    print("Your age is " + user["age"])  # TypeError: mixing str + int

def read_file(filename):
    f = open(filename)  # Missing error handling
    data = f.read()
    f.clsoe()  # Typo: should be close()
    return data

# Runtime error: file likely doesn't exist
text = read_file("nonexistent.txt")
print(text)

# Logic bug + TypeError
result = divide("10", 2)
print("Result:", result)

numbers = [1, 2, 3]
print("Processed:", process_list(numbers))

user = {"username": "Alice"}  # Missing "name" and "age"
greet_user(user)

print("Program finished!")
