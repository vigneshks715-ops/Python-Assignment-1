#first question : User Name Validation System


username=input("Enter the username= ")
username=username.strip()

if username=="":
    print("INVALID-username cannot contain only spaces.")


elif len(username)<5:
     print("INVALID-username must contain at least 5 characters.")
elif (username).lower()=="admin":
     print("INVALID-username cannot be 'admin'. ")
else:
     print("valid username")
        
