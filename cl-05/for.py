# Q1. Print the elements of the following list using the for loop:
# [1,4,9,16,25,36,49,64,81,100]
"""
nums = [1, 4, 9, 16, 25, 36, 49, 64, 81, 100]

for val in nums:
    print(val)
"""

# Q2. Search for a number x in this tuple using loop:
# [1, 4, 9, 16, 25, 36, 49, 64, 81, 100]
"""
nums = (1, 4, 9, 16, 25, 36, 49, 64, 81, 100)
x = int(input("Enter your Number: "))
idx = 0
for el in nums:
    if el == x:
        print("value found idx", idx)
        break
    idx += 1
"""
# USE FOR AND RANGE :

# Print Number for 1 to 100 ?

for i in range(1, 101):
    print(i)

# Print Number for 100 to 1 ?

for i in range(100, 0, -1):
    print(i)

# Print the multiplication table of a number n ?

n = int(input("Enter a number n: "))
for i in range(1, 11):
    print(n * i)

# WAP to find the sum of first n number. (Using for)

n = int(input("Enter your number : "))
sum = 0
for i in range(1, n + 1):
    sum += i

print("Total Sum = ", sum)


# Write a program to factorial of first n number .(using for)

n = 5
fact = 1
for i in range(1, n + 1):
    fact *= i

print("fatorial = ", fact)
