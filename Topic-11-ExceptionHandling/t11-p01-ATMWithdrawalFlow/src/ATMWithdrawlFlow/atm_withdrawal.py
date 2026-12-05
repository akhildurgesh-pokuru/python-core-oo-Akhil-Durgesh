
def atm_withdraw(balance, user_input):
    try:
        amount = float(user_input)

    except ValueError:
        print("Please enter a valid number")

    else:
        if amount <= 0:
            print("Please enter an amount greater than zero")
        elif amount > balance:
            print(f"Insufficient funds. Balance: {balance:g}")
        else:
            balance -= amount
            print(f"Dispensed {amount:g}. Balance: {balance:g}")


atm_withdraw(2000, '500')
atm_withdraw(2000, 'abc')
atm_withdraw(2000, '2500')
