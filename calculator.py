
print("SMART CALCULATOR")

print("1. Addition")
print("2. Subtraction")
print("3. Multiplication")
print("4. Division")
print("5. Modulus")
print("6. Power")

choice = int(input("Enter your choice: "))

num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

if choice == 1:
    result = num1 + num2
    print("Result:", result)

elif choice == 2:
    result = num1 - num2
    print("Result:", result)

elif choice == 3:
    result = num1 * num2
    print("Result:", result)

elif choice == 4:
    if num2 != 0:
        result = num1 / num2
        print("Result:", result)
    else:
        print("Error: Cannot divide by zero!")

elif choice == 5:
    if num2 != 0:
        result = num1 % num2
        print("Result:", result)
    else:
        print("Error: Cannot find modulus with zero!")

elif choice == 6:
    result = num1 ** num2
    print("Result:", result)

else:
    print("Invalid choice!")