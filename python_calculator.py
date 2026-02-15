# Python calculator
# This is a calculator powered by Python
# # We use the 4 primary functions of Mathematics
# Important and interesting part of this calculator is that it doesn't use "math" module

# Asking for the operator, first number and second number of the calculation process
operator = input("Enter an operator (+ - * /): ")
num1 = float("Enter the 1st number: ")
num2 = float("Enter the 2nd number: ")

# Applying if-else conditions

# Here the operator is '+' (Addition)
if operator == "+":
    result = num1 + num2
    print(round(result))

# Here the operator is '-' (Subtraction)
elif operator == "-":
    result = num1 - num2
    print(round(result))

# Here the operator is '*' (Multiplication)
elif operator == "*":
    result = num1 * num2
    print(round(result))

# Here the operator is '/' (Division)
elif operator == "/":
    result = num1 / num2
    print(round(result))