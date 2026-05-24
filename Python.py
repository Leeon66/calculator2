print("Welcome to the Simple Calculator!")
num1 = float(input("Enter the first number: "))
num2 = float(input("Enter the second number: "))
print("  1. Addition       ")
print("  2. Subtraction   ")
print("  3. Multiplication ")
print("  4. Division       ")

a = input("Enter the choice of operation")

if a == "1":
    result= num1 + num2
    print(result)

elif a == "2":
    result= num1 - num2
    print(result)

elif a == "3":
    result= num1 * num2
    print(result)

elif  a == "4":
    if num2 == 0:
        print(" You can't divide by zero.")
    else:
        result = num1 / num2
        print(result)
 
else:
    print("Invalid choice. Please enter 1, 2, 3, or 4.")