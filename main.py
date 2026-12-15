import admin

def main():
    while True:
        print("\n=== ActiveLife Sports Centre ===")
        print("1. Centre Administrator")
        print("0. Exit")
        choice = int(input("Enter your choice: "))
        if choice == 1:
            admin.admin_menu()
        elif choice == 0:
            print("Exiting...")
            break
        else:
            print("Invalid choice. Please try again.")

main()