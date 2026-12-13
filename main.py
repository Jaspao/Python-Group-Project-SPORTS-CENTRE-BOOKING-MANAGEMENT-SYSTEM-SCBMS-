# ActiveLife Sports Centre - Centre Administrator module

# ---------- CONSTANTS ----------
FACILITY_FILE = "facilities.txt"
MEMBER_FILE = "members.txt"
BOOKING_FILE = "bookings.txt"
CLASS_FILE = "classes.txt"
REGISTRATION_FILE = "registrations.txt"
DIGITS = "0123456789"

# ---------- MENU ----------
#create menu
def create():
    while True:
        print("=== CREATE ===")
        print("1. Add facility")
        print("2. Add member")
        print("0. Exit")
        choice = int(input("Enter your choice: "))
        if choice == 1:
            print(choice)
        elif choice == 2:
            print(choice)
        elif choice == 0:
            return
        else:
            print("Invalid choice. Please try again.")


#view menu
def view():
    while True:
        print("=== VIEW / SEARCH ===")
        print("1. View facilities")
        print("2. View members")
        print("3. View bookings")
        print("4. View classes")
        print("5. Search")
        print("0. Exit")
        choice = int(input("Enter your choice: "))
        if choice == 1:
            print(choice)
        elif choice == 2:
            print(choice)
        elif choice == 3:
            print(choice)
        elif choice == 4:
            print(choice)
        elif choice == 5:
            print(choice)
        elif choice == 0:
            return
        else:
            print("Invalid choice. Please try again.")

#view menu
def update():
    while True:
        print("=== UPDATE ===")
        print("1. Update facilities")
        print("2. Update members")
        print("3. Update bookings")
        print("4. Update classes")
        print("0. Exit")
        choice = int(input("Enter your choice: "))
        if choice == 1:
            print(choice)
        elif choice == 2:
            print(choice)
        elif choice == 3:
            print(choice)
        elif choice == 4:
            print(choice)
        elif choice == 0:
            return
        else:
            print("Invalid choice. Please try again.")

def delete():
    while True:
        print("=== DELETE ===")
        print("1. Remove facility")
        print("2. Remove member")
        print("0. Exit")
        choice = int(input("Enter your choice: "))
        if choice == 1:
            print(choice)
        elif choice == 2:
            print(choice)
        elif choice == 0:
            return
        else:
            print("Invalid choice. Please try again.")

#main menu
def main():
    print("=== ActiveLife Sports Centre: Administrator ===")
    while True:
        print("\n=== MAIN MENU ===")
        print("1. Create")
        print("2. View / Search")
        print("3. Update")
        print("4. Delete")
        print("0. Exit")
        choice = int(input("Enter your choice: "))
        if choice == 1:
            create()
        elif choice == 2:
            view()
        elif choice == 3:
            update()
        elif choice == 4:
            delete()
        elif choice == 0:
            print("Exiting...")
            break
        else:
            print("Invalid choice. Please try again.")
main()