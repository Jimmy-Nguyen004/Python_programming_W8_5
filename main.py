import loginLib as lib

def show_main_options() -> None:
    print("Options:\n1 - Login\n2 - Register\n0 - Exit")
    return None

def show_user_options() -> None:
    print("User menu:\n1 - View profile\n2 - Change password\n0 - Log out")

def ask_choice() -> int:
    choice = input("Your choice: ")
    try:
        return int(choice)
    except ValueError:
        return -1

def user_menu(PUser: list[str]) -> None:
    while True:
        show_user_options()
        choice = ask_choice()
        if choice == 1:
            profile = lib.viewProfile(PUser[1])
            print("Profile ID {} - {}".format(profile[0], profile[1]))
        elif choice == 2:
            new_password = input("Insert new password: ")
            lib.change_password(PUser[1], new_password)
            print("Password changed!")
        elif choice == 0:
            print("Logging out...")
            print()
            return None
        else:
            print("Unknown option!")
        print()

def main() -> None:
    print("Program starting.")
    while True:
        show_main_options()
        choice = ask_choice()
        if choice == 1:
            username = input("Insert username: ")
            password = input("Insert password: ")
            user = lib.login(username, password)
            if len(user) == 0:
                print("Authentication failed!")
            else:
                print("Authentication successful!")
                print()
                user_menu(user)
                continue

        elif choice == 2:
            username = input("Insert username: ")
            if lib.exist_user(username):
                print("Username already taken!")
            else:
                password = input("Insert password: ")
                lib.register(username, password)
                print("User registration completed!")

        elif choice == 0:
            print("Exiting program.")
            print()
            break
        else:
            print("Unknown option!")
        print()
    print("Program ending.")
    return None

if __name__ == "__main__":
    main()