print ("CORPORATE ACCESS PORTAL")
print ("Welcome to the internal company system.")
print ("Unauthorized access is prohibited.")
print ("Please authenticate to continue.")
attempt = 0
role = 0
while True:
    if attempt == 3:
        print ("[SECURITY ALERT] Maximum authentication attempts reached.")
        break
    username = input ("Please enter your username: ")
    password = input ("Please enter your password: ")
    if username == ("employee01") and password == ("employee"):
        role = 1
        namerole = ("Employee")
        print ("[SUCCESS] Authentication successful.")
        print ("Username: employee01")
        print ("Assigned role: Employee")
        break
    elif username == ("manager01") and password == ("manager"):
        role = 2
        namerole = ("Manager")
        print ("[SUCCESS] Authentication successful.")
        print ("Username: manager01")
        print ("Assigned role: Manager")
        break
    elif username == ("admin01") and password == ("admin"):
        role = 3
        namerole = ("Admin")
        print ("[SUCCESS] Authentication successful.")
        print ("Username: admin01")
        print ("Assigned role: Administrator")
        break
    else:
        attempt += 1
        print ("[WARNING] Invalid username or password.")
        if attempt == 1:
            print ("2 attempts remaining.")
        if attempt == 2:
            print ("1 attempt remaining.")
while role > 0:
    choice = input ("========== RESOURCE DIRECTORY ==========\n1. View personal profile\n2. View financial records\n3. View employee records\n4. Modify user permissions\n5. Access system settings\n6. Log out\nSelect a resource: ")
    if choice == ("1"):
        print ("[ACCESS GRANTED]")
        print ("Your assigned role is: " + namerole + ("."))
    if choice == ("2") and role != 2 and role != 3:
        print ("Selected resource: Financial records")
        print ("[ACCESS DENIED]")
        print ("Insufficient permissions.")
        print ("Your assigned role does not authorize access to this resource.")
        print ("Returning to resource directory...")
    if choice == ("2") and (role == 2 or role == 3):
        print  ("Selected resource: Financial records [ACCESS GRANTED]")    
        print ("Your role authorizes access to this resource.")
        print ("-------- FINANCIAL RECORDS --------")
        print ("Quarterly revenue: $250,000")
    if choice == ("3") and (role == 2 or role == 3):
        print ("[ACCESS GRANTED]\nYour role authorizes access to employee records.\n-------- EMPLOYEE RECORDS --------\nEmployee ID: EMP-001\nDepartment: Information Technology\nEmployment status: Active\n----------------------------------")
    if choice == ("3") and role != 2 and role != 3:
        print ("[ACCESS DENIED]\nInsufficient permissions to access employee records.\nReturning to resource directory...")
    if choice == ("4") and role != 3:
        print ("[ACCESS DENIED]\nAdministrative privileges are required to modify user permissions.\nReturning to resource directory...")
    if choice == ("5") and role != 3:
        print ("[ACCESS DENIED]\nAdministrative privileges are required to access system settings.\nReturning to resource directory...")
    if choice == ("4") and role == 3:
        print ("[ACCESS GRANTED]\nAdministrative privileges verified.\nUser permission management authorized.\nPermission modification is not implemented in this version.")
    if choice == ("5") and role == 3:
        print ("[ACCESS GRANTED]\n-------- SYSTEM SETTINGS --------\nAuthentication: Enabled\nMaximum login attempts: 3\nAccess control: Role-based\nSystem status: Operational\n---------------------------------")
    if choice == ("6"):
        print ("[SUCCESS] Logout successful.\nSession terminated.")
        break
    if choice !="1" and choice !="2" and choice !="3" and choice !="4" and choice !="5" and choice !="5" and choice !="6":
        print ("[WARNING] Invalid resource. Please enter a valid resource number.")
if attempt == 3:
    print ("[ACCESS DENIED] Account locked for the current session.\nPlease contact your system administrator.")