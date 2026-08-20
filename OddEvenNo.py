def check_odd_even(n):
    if n % 2 == 0:
        print(f"{n} is an even number.")
    else:
        print(f"{n} is an odd number.")
n=int(input("Enter a number: "))
check_odd_even(n)