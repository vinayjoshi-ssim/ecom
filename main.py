from admin import login, dashboard

print("Enter 1 for Admin : ")
print("Enter 2 for Customer : ")

choice = int(input())

if(choice == 1):
    email = input("Enter Email : ")
    pas = input("Enter Password : ")
    check = login.validate(email, pas)
    if(check):
        dashboard.options()
    else:
        print("Wrong Email or password")
elif(choice == 2):
    pass
else:
    print("Wrong Choice")
    
