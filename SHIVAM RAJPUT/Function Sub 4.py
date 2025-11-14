def subtract(a,b):
    """Calculates the difference between two numbers."""
    difference = a - b
    return difference

num1 = int(input("Enter the first number: "))
num2 = int(input("Enter the second number: "))

result = subtract(num1, num2)

print(f"The difference is: {result}")