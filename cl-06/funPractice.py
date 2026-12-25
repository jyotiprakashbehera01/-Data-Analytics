# WAF to print the length of a list.(list is the parameter)
"""
cities = ["odisha", "cuttack", "bhubaneswar", "delhi", "pune", "chennai"]


def print_len(cities):
    print(len(cities))


print_len(cities)
"""

# WAF to print the elements of a list in a single line .(list is the parameter)
"""
herose = ["iromMan", "thor", "spiderman", "capten america", "saktiman"]


def print_list(list):
    for item in list:
        print(item, end=" ")


print_list(herose)
"""
# WAF to find the factorial of n.(n is the parameter)

# n = 5
# fact = 1

# for i in range(1, n+1):
#     fact *= i
# print(fact)

"""
def cal_fact(n):
    fact = 1
    for i in range(1, n + 1):
        fact *= i
    print(fact)


cal_fact(6)
"""
# # WAF to correct USD to INR.


def converter(usd_val):
    inr_val = usd_val * 91
    print(usd_val, "USD =", inr_val, "INR")


converter(5)

# WAF take a input number when number odd it give output odd or even take OutPut even ?
