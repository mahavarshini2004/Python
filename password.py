
def password_check(login_username="", login_password="", download_password="", view_password=""):
    if login_username == "admin" and login_password == "admin@123":
        return True
    elif download_password == "download@123":
        return True
    elif view_password == "view@123":
        return True
    else:
        return False
for count in range(1, 4):
    print("\n1. Login")
    print("2. Download Document")
    print("3. View Statement")
    choice = input("Enter your choice: ")
    if choice == "1":
        username = input("Enter username: ")
        password = input("Enter password: ")
        result = password_check(login_username=username, login_password=password)
    elif choice == "2":
        password = input("Enter download password: ")
        result = password_check(download_password=password)
    elif choice == "3":
        password = input("Enter view password: ")
        result = password_check(view_password=password)
    else:
        print("Invalid choice!")
        continue
    if result:
        print("Verification successful!")
        break
    else:
        print("Verification failed!")
        print("Attempts left:", 3 - count)
    if count == 3:
            print("Today's limit is over, continue tomorrow.")
