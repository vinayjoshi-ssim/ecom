email = "admin"
password = "admin"

def validate(eml, pas):
    if(email == eml and password == pas):
        return True
    else:
        return False
