from admin import category
import json
from admin import dashboard

def addProduct():

    category.viewCat()

    catName = input("Enter Category Name : ")
    name = input("Enter Product Name : ")
    price = float(input("Enter Price : "))
    description = input("Enter Description : ")
    stock = int(input("Enter Stock : "))

    data = {
            "catName" : catName,
            "name" : name,
            "price" : price,
            "description" : description,
            "stock" : stock
        }

    jsonPro = []
    with open("database/products.json", "r") as f:
        pro = f.read()
        jsonPro = json.loads(pro)
        jsonPro.append(data)

    strPro = json.dumps(jsonPro)

    with open("database/products.json", "w") as f:
        f.write(strPro)
        print("Product Added Successfully")

    dashboard.options()

def viewpro():
    with open("database/products.json", "r") as f:
        pro = f.read()
        jsonpro = json.loads(pro)
        print("******************")
        print("__________________")
        for i in jsonpro:            
            print("-> Category name :" + i["catName"] )
            print("-> name :" + i["name"])
            print("-> Price :" + str(i["price"]))
            print("-> Description :" + i["description"])
            print("-> Stock :" + str(i["stock"]))
        
            print("__________________")
        print("")

    dashboard.options()
