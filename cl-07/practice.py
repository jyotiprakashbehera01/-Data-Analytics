# Q1. Create a new file "practice.txt" using python. Add the following data in?

# with open("Practice.txt", "w") as f:
# f.write("Hi every one\nWe are learnig File I/O\n ")
# f.write("Using Java.\nI like programming in Java.")

# WAF that replace all occurences of "Java" With "Python" in above file .

# with open("Practice.txt", "r") as f:
#     data = f.read()

# new_data = data.replace("Java", "Python")
# print(new_data)

# with open("Practice.txt", "w") as f:
#     f.write(new_data)


# Search the word "learning" exist or not?

# word = "learnig"
# with open("D:\python\Practice.txt", "r") as f:
#     data = f.read()
#     if data.find(word) != -1:
#         print("Found")
#     else:
#         print("Not found")

# in function method :


# def check_for_word():
#     word = "learnig"
#     with open("D:\python\Practice.txt", "r") as f:
#         data = f.read()
#         if data.find(word) != -1:
#             print("Found")
#         else:
#             print("Not found")


# check_for_word()

# WAF to find in which line of the file does the word "learning"occure first.
# Print-1 if word not found.

"""
def check_for_word():
    word = "learnig"
    with open("D:\python\Practice.txt", "r") as f:
        data = f.read()
        if word in data:
            print("Found")
        else:
            print("Not found")


def check_for_line():
    word = "learnig"
    data = True
    line_no = 1
    with open("D:\python\Practice.txt", "r") as f:
        while data:
            data = f.readline()
            if word in data:
                print(line_no)
                return
            line_no += 1

    return -1

practice.txt :

Hi every one
We are learnig File I/O
 Using Python.
I like programming in Python.


"""

# Form a file containing number separated by comma, print the count of even number.

count = 0
with open("practice.txt", "r") as f:
    data = f.read()
    print(data)
"""
num = ""
for i in range(len(data)):
    if data[i] == ",":
        print(int(num))
        num = ""
    else:
        num += data[i]
"""

nums = data.split(",")
for val in nums:
    if int(val) % 2 == 0:
        count += 1

print(count)
