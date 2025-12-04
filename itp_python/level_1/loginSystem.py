'''
9.	Login System
Store a username and password. Take input from the user. If both match, print "Login Successful", else print "Invalid Credentials".
'''
store_username = "puja"
store_password = "puja@123"

username = input("Enter username: ")
password = input("Enter password: ")

if( username == store_username and password == store_password):
    print("Login successgul")
    
else:
    print("Invalid Credentials")