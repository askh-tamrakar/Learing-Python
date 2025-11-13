# 🟢 Lesson 1: Python Fundamentals — Variables, Data Types, and Control Flow

# Key Points ->
#   Python is interpreted, dynamically typed, and indentation-sensitive.
#   No semicolons needed; indentation defines code blocks.
#   Variables are references to objects. Python determines the type at runtime.

# variable assignment
name = "Lucifer" # string data type
age = 20 # Int data type
height = 5.8 # float data type
is_student = True # boolean data type

# Printing variables
print(f"Name: {name} | Age: {age}")
print(f"{name} is {age} years old and {height}ft tall.")

# Python variables are references — assigning x = y points x to the same object as y.
# Types can change dynamically:

x = 76
print(x, type(x))

x = "changed to int"
print(x, type(x))
