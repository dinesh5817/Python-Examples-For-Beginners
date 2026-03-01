# Python calculator
# This is a calculator powered by Python
# # We use the 4 primary functions of Mathematics
# Important and interesting part of this calculator is that it doesn't use "math" module

# Asking for the operator, first number and second number of the calculation process
operator = input("Enter an operator (+ - * /): ")
num1 = float(input("Enter the 1st number: "))
num2 = float(input("Enter the 2nd number: "))

# Applying if-else conditions

if operator == "+":
    result = num1 + num2
    print(result)
elif operator == "-":
    result = num1 - num2
    print(result)
elif operator == "*":
    result = num1 * num2
    print(result)
elif operator == "/":
    result = num1 / num2
    print(result)
else:
    print(f"{operator} is not valid")