"""
info = {
    "name": "Jyoti",
    "age": 21,
    "Gender": "Male",
    "subject": ["pyhon", "c"],
    "topics": ("dictionary", "list")
}
print(info)
print(info["name"])

null_dic = {}
null_dic["name"] = "mikuuuuuu"
print(null_dic)
"""

# Nested Dictionary :
"""
student = {
    "name": "Jyoti prakash Behera",
    "Subject": {
        "c": 9.11,
        "pyt": 12.1,
        "java": 13
        }
}
print(student)
print(student["Subject"]["pyt"])
"""

# METHODS :

student = {
    "name": "Jyoti prakash Behera",
    "Subject": {"c": 9.11, "pyt": 12.1, "java": 13},
}

print(student.keys())
print(student.values())
print(student.items())
print(student.get("name"))
print(student.get("Subject"))  # use method it give null outher wise it give .
student.update({"city": "cuttack"})
print(student)
# print(student["Subject"]["pyt"])

# typecast
# print(len(student.keys()))
