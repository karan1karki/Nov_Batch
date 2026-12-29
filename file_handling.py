'''
docx
txt
xlsx
csv -> comma seperated value
json
'''
# r -> read, w-> write , a-> append , x-> execute
with open("file_name.doc", "w") as f:
    content = """Welcome to python programming class 
    \nThis we are adding now"""
    f.write(content)

with open("file_name.doc", "r") as f:
    context = f.read()
    print(context)

with open("data.xlsx", "w") as f:
    data = "name \t address \t phone \n"
    d1 = "karan \t ktm \t 987345"
    f.write(data)
    f.write(d1)
with open("data.xlsx","r") as f:
    data = f.read()
    print(data)
# json -> javascript object notation
import json
with open("data.json", "w") as data_file:
    d2 = {
        "name" : "karan",
        "age" : 254,
    }
    json.dump(d2, data_file)

with open("data.json", "r") as d:
    data = json.load(d)
    print(data)