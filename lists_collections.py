# Collections
# List
# Set
# Tuple


# List
fruits = ["apple", "orange", "banana", "coconut"]
print(dir(fruits))
print(help(fruits))

print(fruits[::-1])
print(fruits[::2])
print(fruits[0])
print(len(fruits))
print("apple" in fruits)

fruits.append("pineapple")
fruits.remove("apple")
fruits.insert(0, "pineapple")
fruits.sort()
fruits.remove("pineapple")
fruits.reverse()
# fruits.clear()
print(fruits.index("apple"))
print(fruits.count("banana"))
print(fruits.count("pineapple"))

for fruit in fruits:
    print(fruit)