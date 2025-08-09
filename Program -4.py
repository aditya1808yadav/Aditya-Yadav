numbers = [1, 2, 8, 9, 12, 46, 76, 82, 15, 20, 30]

result = {}  # to store counts

# loop from 1 to 9
for i in range(1, 10):
    count = 0
    for num in numbers:
        if num % i == 0:  # check multiple
            count += 1
    result[i] = count  # store in dictionary

print(result)
