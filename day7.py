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