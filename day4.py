# day4
table = int(input("Enter a number: "))
for i in range(1, 11):
    print(table, "x", i, "=", table * i)

n = int(input("Enter a number: "))
sum = 0
for i in range(1, n + 1):
    sum += i
print("Sum of first", n, "natural numbers is:", sum)

for i in range(1, 51):
    if i % 2 == 0 and i % 5 == 0:
        print("FizzBuzz")
    elif i % 2 == 0:
        print("Fizz")
    elif i % 5 == 0:
        print("Buzz")
    else:
        print(i)