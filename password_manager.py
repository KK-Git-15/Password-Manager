import hashlib
import random
import os.path

#defining required functions
done, ok = True, True

def signup():
    usrname = input("Enter username: ")
    pwd = input("Enter password: ")
    conf_pwd = input("Confirm password: ")
    if conf_pwd == pwd:
        enc = conf_pwd.encode()
        hash1 = hashlib.md5(enc).hexdigest()
        with open(usrname+".txt", "w") as f:
            f.write(usrname + "\n")
            f.write(hash1)
        f.close()
        print("You have registered successfully!")
    else:
        print("Password is not same as above! \n")
        quit()

def login():
    usrname = input("Enter username: ")
    pwd = input("Enter password: ")
    auth = pwd.encode()
    auth_hash = hashlib.md5(auth).hexdigest()
    file_exists = os.path.exists(usrname+".txt")
    if file_exists == True:
        with open(usrname+".txt", "r") as f:
            stored_usrname, stored_pwd = f.read().split("\n")
        f.close()
        if usrname == stored_usrname and auth_hash == stored_pwd:
            print("Logged in Successfully!")
        else:
            print("Login failed! \n")
            quit()
    else:
        print("Please create a valid account.")
        quit()

#menu interface
while done == True:
    print("* Password Manager *")
    print("1.Signup")
    print("2.Login")
    print("3.Exit")
    ch = int(input("Enter your choice: "))
    if ch == 1:
        signup()
        done = False
    elif ch == 2:
        login()
        done = False
    elif ch == 3:
        quit()
    else:
        print("Wrong Choice!")
print()

print("1. Save or View credentials")
print("2. Generate a password")
abc = input("Enter your choice(1,2) : ")
print()

if abc == "1":
    print("***** Remember not to save sensitive data! *****")
    print()
    while ok == True:
        chc = input("would you like to save or view something (view, save)  type q to quit: ")
        if chc == "save":
            web = input("Enter the website/application for which you want to save your password: ")
            plc = input("Enter username : ")
            usr = input("Enter the password you want to save:  ")
            pas = input("Type s to save: ")
            if pas == "s":
                with open("credentials."+web+".txt", "w") as f:
                    f.write(plc + "\n")
                    f.write(usr+"\n")
                f.close()
        elif chc == "view":
            web = input("Enter the website/application for which you want to view your password: ")
            file_exists = os.path.exists("credentials."+web+".txt")
            if file_exists == True:
                with open("credentials."+web+".txt", "r") as f:
                    usr = f.read().split("\n")
                    print("\n","Username : ",usr[0])
                    print("\n","Password : ",usr[1],"\n")
                f.close()
            else:
                print("Oops! File not found.")
                print("Make sure you have saved your file first.")
        elif chc == 'q':
            quit()

#passcode generator 
if abc == "2":
    print("**** Passcode Generator ****")
    print()
    x = input("Do you want to generate random integer as password?:(yes/no) ")
    if x == 'yes':
        n = int(input("How many digits should the password have?: "))
        a = int("9" * n)
        genpas = random.randrange(0,a)
        print("Your passcode : ",genpas)
    elif x == 'no':
        print("No passcode is generated")
    elif x == 'q':
        quit()
    else:
        print("Enter a valid option")
