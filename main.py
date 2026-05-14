import re

### Extract Name from Email ###
def name_extraction(email): # User input must follow format <name>@gmail.com
    name = email.split("@")[0].lower() # Split ["<name>", "gmail.com"] and return the name
    return name

def check_pwd(password,name,recent_password):
    errors = [] # create a checklist of errors

    # Check for password length
    if len(password) <= 7:
        errors.append ("Password must have at least 8 characters.")

    # Check for the password components
    if not re.search(r"[A-Z]",password):
        errors.append("Password must contain at least 1 uppercase letter.")
    if not re.search(r"[a-z]", password):
        errors.append("Password must contain at least 1 lowercase letter.")
    if not re.search(r"[0-9]", password):
        errors.append("Password must contain at least 1 number (0-9).")
    if not re.search(r"[!@#$%^&*()\-_=+\[\]{}|;:,.<>?]", password):
        errors.append("Password must contain at least 1 special character (e.g. !,@,#,$).")
    if " " in password:
        errors.append("Password cannot contain space.")

    # Check if password contains username
    if name in password.lower():
        errors.append("Password must NOT contain your name")

    # Check if password is repeated (last 3 recents)
    if password in recent_password:
        errors.append("New password cannot be the same as your last 3 password.")
    
    return errors

def main():
    print("=== Employee Password Change/Renewal System ===\n")

    while True:
    # Inquire User Input for Emails #
        email = input("Please enter your email (name@gmail.com): ").strip()

        if not re.match(r"^[a-zA-Z0-9._%+\-]+@gmail\.com$",email):
            print("Invalid email. Please follow the format: <name>@gmail.com")
        else:
            break
    
    #extract name from email
    username = name_extraction(email)

    recent_pwd = [] # recent password storer

    # Inquire User Input for Password #
    while True:
        new_password = input(f"Hello {username.capitalize()}, please enter your new password: ")
        
        errors = check_pwd(new_password, username, recent_pwd)

        if errors:
            print(f"Password contain the following error(s):")
            # print out errors
            for n in errors:
                print(f"- {n}")

            print("\nPlease enter a new password.")
        
        else:
            recent_pwd.append(new_password)
            if len(recent_pwd) > 3:
                recent_pwd.pop(0)
            
            print("Password sucessfully changed.")
            break

if __name__ == "__main__":
    main()