
def check_prime(n):
    """Check whether a no. is prime"""

    if n < 2:
        print(n, "is not a Prime no.")
        return

    for i in range(2, n):
        if n % i == 0:
            print(n, "is not a Prime no.")
            return

    print(n, "is a Prime no.")


n = int(input("Enter the number: "))
check_prime(n)