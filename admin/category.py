import json
from admin import dashboard

def addCat():
    name = input("Enter Category Name : ")
    data = {
        "name" : name
    }
    jsonCat = []
    with open("database/categories.json", "r") as f:
        cat = f.read()
        jsonCat = json.loads(cat)
        jsonCat.append(data)

    strCat = json.dumps(jsonCat)

    with open("database/categories.json", "w") as f:
        f.write(strCat)
        print("Category Added Successfully")

    dashboard.options()


def viewCat():
    with open("database/categories.json", "r") as f:
        cat = f.read()
        jsonCat = json.loads(cat)
        print("__________________")
        print("|      Name      |")
        print("__________________")
        for i in jsonCat:
            print("|" + i["name"] + "|")
        print("__________________")
        print()