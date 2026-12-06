n = int(input("Enter a number: "))
odds1 = [x for x in range(1, n) if x % 2 == 1]
odds2 = [x for x in range(1, n, 2)]
print(odds1)
print(odds2)
fruits = ["apple", "banana", "mango"]
new_fruits = [f.capitalize() for f in fruits]
print(new_fruits)