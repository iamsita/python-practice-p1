# Basic Data Types in Python
age = 21 
height = 5.9
name = "Alice"
is_student = True

# control structures

# conditional statements
if age >= 18:
    print("Adult")
elif age == 18:
    print("Just became an adult")
else:
    print("Minor")
# for loops
for i in range(5): # Iterate from 0 to 4
    print(f"Number {i}")

# while loops
count = 0
while count < 3:
    print("Counting:", count)
    count += 1

# functions
def greet(name):
    return f"Hello, {name}!"

# function call
print(greet(name))