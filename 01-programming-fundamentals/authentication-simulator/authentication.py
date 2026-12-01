print ("SECURE AUTHENTICATION PORTAL")
print ("Welcome to the internal access system.")
print ("Authorized personnel only.")
print ("Credentials can be found on the readme.")
fail = 0
while True:
    user = input ("Please enter your username.").strip().capitalize()
    password = input ("Please enter your password.")
    if password == ("Secure123") and user == (" Admin"):
            print ("[SUCCESS] Authentication successful.")
            print ("Access granted.")
            print ("Process terminated.")
            break
    else:
        fail += 1
        if fail == 1:
            print ("Invalid username or password.")
            print ("Remaining attempts: 2")
            print ("Please re-enter your credentials.")
        if fail == 2:
            print ("Invalid username or password.")
            print ("Remaining attempts: 1")
            print ("Please re-enter your credentials.")
        if fail == 3:
            print ("[SECURITY ALERT] Access denied.")
            print ("Maximum authentication attempts reached.")
            print ("Account locked for security purposes.")
            print ("Please contact your system administrator.")       
            break 
