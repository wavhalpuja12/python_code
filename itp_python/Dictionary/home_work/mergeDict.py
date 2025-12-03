# 4.Merge Two Dictionaries

student = {
    "name":"puja",
    "age":21,
    "course":"AI"
}

clg = {
    "name":"ZCOER",
    "location":"pune",
    "year": 1989
}
merged = {**student,**clg}

print(merged)