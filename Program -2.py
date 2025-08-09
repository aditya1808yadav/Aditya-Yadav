

a = int(input("Enter a number: "))

num = 1  # first odd number
count = 0

while count < a:
    print(num, end="")
    if count != a - 1:  # to add comma only between numbers
        print(", ", end="")
    num += 2  # move to next odd number
    count += 1
