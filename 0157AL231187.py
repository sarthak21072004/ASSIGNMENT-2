# SARTHAK CHAUHAN
# 0157AL231187

students = {}
logged_user = ''
logged = False
def register():
    print("\nStudent Registration \n")
    username = input("Enter Username: ")
    if username in students:
        print("\nUsername Already Exists. Try another one.")
        main()
        return

    student = {
        "name" : input("Enter full name: "),
        "roll_no" : input("Enter roll number: "),
        "age" : input("Enter age: "),
        "gender" : input("Enter gender: "),
        "email" : input("Enter email: "),
        "phone" : input("Enter phone number : "),
        "course" : input("Enter course: "),
        "password" : input("Enter your password: "),
    }
    students[username] = student
    print("\nRegistration Succesfull\n")
    main()
    
def login():
    global logged_user, logged
    print("\nLogin ")
    username = input("Enter username: ")
    password = input("Enter password: ")
    if username not in students:
        print("Username not found. Please register first. ")
        return
    if password == students[username].get("password"):
        logged_user = username
        logged = True
        print(f"\n Welcome {students[username]['name']}\n")
    else:
        print("\nInvalid Password.\n")
    main()
    
def show_profile():
    if not logged:
        print("\nPlease login first.\n")
        main()
        return

    print("\nStudent Profile")
    profile = students[logged_user]
    for key, value in profile.items():
        if key != "password":
            print(f"{key.capitalize()}: {value}")
    main()
    
def update_profile():
    global logged_user, logged
    if not logged:
        print("\nPlease login first.\n")
        main()
        return
    print("\nUpdate Profile")
    profile = students[logged_user]
    print("Fields you can update:")
    for key in profile.keys():
        print(f"- {key}")
    field = input("Enter the field you want to update: ")
    if field in profile:
        new_value = input(f"Enter new value for {field}: ")
        profile[field] = new_value
        print(f"\n{field.capitalize()} updated successfully!\n")
    else:
        print("\nInvalid field name.\n")
    main()

    
def logout():
    global logged_user, logged
    if logged:
        print(f"{logged_user} logged out.")
        logged_user = ''
        logged = False
    else:
        print("No user currently logged in. ")
    main()

def terminate():
    exit()

def main():
    print("Welcome in LNCT")
    response = input('''
        Choose option:
        1. Registration
        2. Login
        3. Profile
        4. Update profile
        5. Logout
        6. Main Menu
        7. Exit

        select option 1/2/3/4/5/6/7: ''')

    if response == '1':
        register()
    elif response == '2':
        login()
    elif response == '3':
        show_profile()
    elif response == '4':
        update_profile()
    elif response == '5':
        logout()
    elif response == '6':
        main()
    elif response == '7':
        terminate()
    else:
        print("Invalid Choice, Please select correct option")
        main()
main()