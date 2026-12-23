print("1. Sum of two numbers")
print("2. Difference of two numbers")
print("3. Product of two numbers")
print("4. Division of two numbers")
select = int(input("Select an operation (1-4): "))
try:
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
except ZeroDivisionError:
    print("Error: Division by zero is not allowed.")
except ValueError:
    print("Error: Invalid input. Please enter numeric values.")