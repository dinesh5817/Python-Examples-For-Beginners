# Sets -- Unordered and immutable, but ADD/REMOVE OK. NO Duplicates

fruits = {"apple", "orange", "banana", "coconut"}
print(dir(fruits))
print(help(fruits))
print(len(fruits))
print("apple" in fruits)
fruits.add("pineapple")
fruits.remove("apple")
fruits.pop()


print(fruits)