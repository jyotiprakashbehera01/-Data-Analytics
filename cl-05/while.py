# Print number from 1 to 100 ?
"""
i = 1
while i <= 100:
    print(i)
    i += 1
"""

# Print number from 100 to 1 ?
"""
i = 100
while i >= 1:
    print(i)
    i -= 1
"""
# Print multiple table of a number n ?
"""
n = int(input("Enter number: "))
i = 1
while i <= 10:
    print(n*i)
    i += 1
"""
# print the element of the following list using a loop
# [1, 4, 9, 16, 25, 36, 49, 64, 81, 100]
"""
nums = [1, 4, 9, 16, 25, 36, 49, 64, 81, 100]

idx = 0
while idx < len(nums):
    print(nums[idx])
    idx += 1
"""
# Such for a number x in this tuple using loop:
# (1, 4, 9, 16, 25, 36, 49, 64, 81, 100)
"""
nums = (1, 4, 9, 16, 25, 36, 49, 64, 81, 100)

x = int(input("Enter your number: "))

i = 0
while i < len(nums):
    if nums[i] == x:
        print("Found at idx", i)
        break  # use  break key word.
    else:
        print("finding..")
    i += 1
"""

# WAP to find the sum of first n number. (Using While)

n = int(input("Enter your number : "))
sum = 0
i = 1
while i <= n:
    sum += i
    i += 1
print("total sum = ", sum)


# Write a program to factorial of first n number .(using while)

n = 5
fact = 1
i = 1
while i <= n:
    fact *= i
    i += 1
print("factorial = ", fact)
