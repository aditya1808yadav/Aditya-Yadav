
a = int(input("Enter a number: "))

num = 1  # first odd number

while num <= a:
    print(num, end="")
    if num + 2 <= a:  # to add comma only when next number exists
        print(", ", end="")
    num += 2
