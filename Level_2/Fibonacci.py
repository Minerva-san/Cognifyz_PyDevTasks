print("FIBONACCI SEQUENCE")
num=int(input("Enter the number of terms needed: "))
a, b = 0, 1
if num <= 0:
    print("Please enter a positive integer.")
elif num == 1:
    print("Fibonacci sequence up to", num, ":")
    print(a)
else:
    print("Fibonacci sequence up to", num, ":")
    print(a, b, end=" ")
    for _ in range(2, num):
        a, b = b, a + b
        print(b, end=" ")