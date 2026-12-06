from admin import category, product

def options():
    print("1. Manage Categories")
    print("2. Manage Products")
    choice = int(input("Enter your choice : "))
    if choice == 1:
        print("1. Add Category")
        print("2. View Category")
        print("3. Update Category")
        print("4. Delete Category")

        ch = int(input("Enter your choice : "))

        if(ch == 1):
            category.addCat()
        elif(ch == 2):
            category.viewCat()

    elif choice == 2:
        print("1. Add Product")
        print("2. View Product")

        ch = int(input("Enter your choice : "))
        if(ch == 1):
            product.addProduct()

        elif (ch==2):
            product.viewpro()
