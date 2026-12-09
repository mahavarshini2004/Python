def check_pin(entered_pin):
    if entered_pin == "1234":
        return True
    else:
        return False
def bank_action(action_type, entered_pin):
    result = check_pin(entered_pin)
    if result == True:
        print("Balance or withdraw:")
        if action_type == "balance":
            print("Balance")
        elif action_type == "withdraw":
            print("Withdraw")
    else:
        print("Incorrect pin access denied")

pin= input("Enter pin number: ")
action = input("Balance/withdraw")
bank_action(action,pin)