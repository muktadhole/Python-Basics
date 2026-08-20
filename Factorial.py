
def factorial(n):
    """Check the factorial of a number"""

    result = 1

    for i in range(1, n + 1):
        result = result * i

    print("factorial of", n, "is", result)


n = int(input("Enter the Number: "))
factorial(n)