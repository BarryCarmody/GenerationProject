EMPLOYEES = {"Barry": {"name": "Barry", "role": "Employee1", "Password": "Barry123" },
             "Eswari": {"name": "Eswari", "role": "Employee2", "Password": "Eswari123"},
             "Aisha": {"name": "Aisha", "role": "Employee2", "Password": "Aisha123"},
             "Gianmarco": {"name": "Gianmarco", "role": "Employee2", "Password": "Gian123"}}

current_session = {"is_employee": False, "name": "Guest", "role": "customer"}

def employee_login():
    attempts = 0
    while attempts < 3:
        username = input("Enter employee user name (or 'cancel' to exit): ").strip().title()
        if username == "Cancel":
            print("Login cancelled.")
            return False

        password = input("Enter password: ").strip()
        if username in EMPLOYEES and EMPLOYEES[username]["Password"] == password:
            current_session["is_employee"] = True
            current_session["name"] = EMPLOYEES[username]["name"]
            current_session["role"] = EMPLOYEES[username]["role"]
            print(f"\nWelcome, {current_session['name']}! ({current_session['role']})")
            return True
        else:
            attempts += 1
            print(f"Wrong username or password. Attempts left: {3 - attempts}\n")

    print("Too many failed attempts. Return to main menu.")
    return False
        
employee_login()