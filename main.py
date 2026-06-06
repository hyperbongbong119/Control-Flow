
# BLUEPRINT | DONT EDIT
playing = True

a = int(input("Choose a number:\n"))
b = int(input("Choose another one:\n"))
operation = input(
    "Choose an operation:\n    Options are: + , - , * or /.\n    Write 'exit' to finish.\n"
)
# /BLUEPRINT

# 👇🏻 YOUR CODE 👇🏻:

print("welcome to the calculator!")

while True:
    a = input("Choose a number:")
    if a == "exit":
        print("Goodbye!")
        break
    
    b = input("Choose another number:")
    if b == "exit":
        print("Goodbye!")
        break

operation = input(
    "Choose an operation: +, -, *, / :")
    if operation == "exit":
        print("Goodbye!")
        break

a=int(a)
b=int(b)

if operation == "+":
    result = a + b
    print(f"the result is: {result}")

elif operation == "-":
    result = a - b
    print(f"the result is: {result}")

elif operation == "*":
    result = a * b
    print(f"the result is: {result}")

elif operation == "/":
    if b == 0:
        print("you can't divide by zero!")
    else:
        result = a / b
        print(f"the result is: {result}")

else:
    print("please choose a valid operation!")
    
# /YOUR CODE