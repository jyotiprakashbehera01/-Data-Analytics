import os

"""

# f = open("***", "r")
# data = f.read()
# print(data)
# print(type(data))

f = open("demo.txt", "r")

# data = f.read()
# data = f.read(7)
line1 = f.readline()
print(line1)

line2 = f.readline()
print(line2)

f.close()



# f = open("write.txt", "w")
f = open("write.txt", "a")

f.write("\nI want to learn python and javaScript")

f.close()



f = open("D:\python\cl-07\demo.txt", "r+")  # When it has over write on the .

f.write("abc")
print(f.read())

f.close()



f = open("D:\python\cl-07\demo.txt", "w+")

# f.write("abc")
print(f.read())
f.write("abc")

f.close()

"""

# With Syntax :
"""
with open("D:\python\cl-07\demo.txt", "r") as f:
    data = f.read()
    print(data)

with open("D:\python\cl-07\demo.txt", "w") as f:
    f.write("new data")
"""


os.remove("D:\python\cl-07\write.txt")
