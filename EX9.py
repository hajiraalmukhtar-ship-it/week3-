def find_max(a, b, c):
    return max(a, b, c)

# Get three numbers from user
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))
num3 = float(input("Enter third number: "))

# Find and print the maximum
result = find_max(num1, num2, num3)
print(f"The maximum number is: {result}")