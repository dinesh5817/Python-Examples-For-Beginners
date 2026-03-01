
num = 5
num2 = 7
age = 25
temp = 30
user_role = "admin"

print("Positive" if num > 0 else "Negative")
result = "EVEN" if num % 2 == 0 else "ODD"
max_num = num if num > num2 else num2
min_num = num if num < num2 else num2
status = "Adult" if age >= 18 else "Child"
weather = "HOT" if temp > 20 else "COLD"
access_level = "Full Access" if user_role == "admin" else "Limited Access"

print(result)
print(max_num)
print(min_num)
print(status)
print(weather)
print(access_level)