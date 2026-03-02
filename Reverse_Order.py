num = int(input("Enter a number to find how much digits it has: "))
temp = num
count = 1
i = 1

while temp > len(str(num)):
    count += 1
    temp = num // (10 ** i)
    i += 1
print("The number of digits in the number", num,  "is: ", count)