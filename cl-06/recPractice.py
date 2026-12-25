# Q1. Write a recurcive function to calculate the sum of first natural number ?


# -->
def calculateSum(n):
    if n == 0:
        return 0
    return calculateSum(n - 1) + n


sum = calculateSum(100)
print(sum)

# Q2. Write a recursive function to print all slement in a list .
#     Hint: Use list & index as parameters .


# -->
def print_list(list, idx=0):
    if idx == len(list):
        return
    print(list[idx])
    print_list(list, idx + 1)


herose = ["iromMan", "thor", "spiderman", "capten america", "saktiman"]

print_list(herose)
