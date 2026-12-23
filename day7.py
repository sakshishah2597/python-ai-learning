# day7
print("Think of a number between 1 and 1000.")
attempts = 1
print("I will try to guess it.")
low = 1
high = 1000
print("Write H if my guess is high, L if it is low, and C if I guessed correctly.")
while True:
    guess = (low + high) // 2
    print("Is your number", guess, "?")
    feedback = input().upper()
    if feedback == "H":
        high = guess - 1
    elif feedback == "L":
        low = guess + 1
    elif feedback == "C":
        print("Yay! I guessed your number in", attempts, "attempts.")
        break
    else:
        print("Invalid input. Please enter H, L, or C.")
        continue
    attempts += 1

print("1. Sum of two numbers")
print("2. Difference of two numbers")
print("3. Product of two numbers")
print("4. Division of two numbers")
select = int(input("Select an operation (1-4): "))
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
if select == 1:
    print("Sum:", a + b)
elif select == 2:
    print("Difference:", a - b)
elif select == 3:
    print("Product:", a * b)
elif select == 4:
    print("Division:", a / b)
else:
    print("Invalid selection.")