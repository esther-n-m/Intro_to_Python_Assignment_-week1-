#Basic Calculator Program

#Create a simple Python program that asks the user to input two numbers and a mathematical operation (addition, subtraction, multiplication, or division).
#Perform the operation based on the user's input and print the result.
#Example: If a user inputs 10, 5, and +, your program should display 10 + 5 = 15.

#ask for the number and convert them to float
number_1 = float(input("What is your first number? "))
number_2 = float(input("What is your second number? "))

# Ask for the operation
operation =input("Choose an operation (+, -, *, /): ")

#perform calculation acording to user
if operation == "+":
    result = number_1 + number_2
elif operation == "-":
    result = number_1 - number_2
elif operation == "*":
    result = number_1 * number_2
elif operation == "/":
    result = number_1 / number_2
else:
    result = "Invalid operation!"

print(f"{number_1} {operation} {number_2} = {result}")
