# Q1. Store folling words menning in python dictionary .
# table : "a pice of furniture","list of facts & figures"
# cat "a small animal"
"""
Dictionary = {
    "cat": "A small animal",
    "table": ["a pice of furniture", "list of facts & figures"],
}
print(Dictionary)
"""

##############################################################################
"""
Q2.You are a giving list of subject for students. Assume one classroom is required fir 1 subject .
How many class room are needed by all subjects .

"python", "java", "c++", "python", "javascript", "java", "python", "java", 
"c++", "c"

"""
"""
classRoom = {
    "python",
    "java",
    "c++",
    "python",
    "javascript",
    "java",
    "python",
    "java",
    "c++",
    "c",
}
print(classRoom)
print(len(classRoom))
"""
###################################################################
"""
Q3.WAP to enter marks of 3 subject from the user and store them in a dictionary . 
Start with an empty dictionary & add one by one. Use subject name as key & marks as value ?
"""
"""
MarkofSubject = {}

MarkofSubject["python"] = "87.9"
MarkofSubject["Java"] = "91.9"
MarkofSubject["C++"] = "89.9"
print(MarkofSubject)
print(type(MarkofSubject))
"""

# marks = {}

# x = int(input("Enter phy: "))
# marks.update({"phy": x})

# x = int(input("Enter math: "))
# marks.update({"math": x})

# x = int(input("Enter che: "))
# marks.update({"che": x})

# print(marks)

#####################################################################
"""
Figure out a way to store 9 & 9.0 as separate values in the set.
(you can help in built in data types)

"""
# values = {9, "9.0"} # use string method .
# print(values)
# you can help in built in data types .(use tuples)
values = {("float", 9.0), ("int", 9)}
print(values)
