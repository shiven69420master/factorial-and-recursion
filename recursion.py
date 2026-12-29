def sum_down(n):
    if n == 0:
        return 0
    return n + sum_down(n - 1)

n = int(input("Enter a number (try 6 or 7):  "))
guess = input("What is sum_down(" + str(n) + "?)")
input("sum_down adds n to sum")
print(sum_down(n))