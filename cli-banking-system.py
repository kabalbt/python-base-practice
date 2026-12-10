import random


def find_account(accounts, num_card, pin = None):
    for account in accounts:
        if account['num_card'] == num_card:
            if pin is None:
                return account
            elif pin == account['pin']:
                return account
            
    return None

def add_history(histories, num_card, type_transaction, amount, balance):
    histories.append({
        'num_card': num_card,
        'type_transaction': type_transaction,
        'amount': amount,
        'balance': balance
    })


def create_account(accounts, name, surname, pin, histories):

    num_card = "".join(random.choices('0123456789', k=16))
    
    for account in accounts:
        if account['num_card'] == num_card:
            return create_account(accounts,name,surname,pin)
        
    
    if name == '' or surname == '' or pin == '':
        return False, "Not all fields are filled."
    
    if len(pin) != 4:
        return False, "The PIN code must consist of 4 digits."
        
    new_acc = {"name":name, "surname":surname, "num_card": num_card, "pin":pin, "balance": 0}
    accounts.append(new_acc)
    histories.append({'num_card': num_card, 'type_transaction':"Create Bank account", "amount":0, "balance": 0})
    
    return True, num_card


def account_info(accounts, num_card, pin):
    account = find_account(accounts, num_card, pin)
    
    if account:
        return True, f"'Account Owner': {account['name']} {account['surname']} | 'Card number': {account['num_card']} | 'Balance': {account['balance']}."

    
    return False, "User didn`t find or incorrect PIN code."
    
                         

 
def add_money(accounts, num_card, amount, pin, histories):
    if not amount.replace('.', '', 1).isdigit():
        return False, "The Amount must be number." 
    
    amount = float(amount)
     
    if amount <= 0:
        return False, "An incorrect amount has been entered."
    
        
    account = find_account(accounts, num_card, pin)
    
    
    if account is None:
        return False, 'Account not found.'
    
    account['balance'] += amount
    histories.append({'num_card': num_card, 'type_transaction':"Diposited money into account", 'amount': +amount, "balance": account['balance']})
    
    return True, f"Your balance: {account['balance']}"
    
    
    

         
def withdraw_money(accounts, num_card, pin, money, histories):
    
    if not money.replace('.', '', 1).isdigit():
        return False, "The Amount must be number."
    
    money = float(money)
    
    account = find_account(accounts, num_card, pin)
    
    
    if account is None:
        return False, 'Account not found'
    
    if account['balance'] < money:
        return False, "Insufficient funds in the account."
    
    account['balance'] -= money
    histories.append({'num_card': num_card, 'type_transaction': "Withdraw money from an account.", "amount": -money, "balance": account['balance']})
    
    return True, account['balance']

    
    

            
def send_money(accounts, histories , num_card, pin , trade_cash, rec_card):
    
    if not trade_cash.replace(".", '', 1).isdigit():
        return False, "The amount must be number."
    
    trade_cash = float(trade_cash)
    
    if trade_cash <= 0:
        return False, 'Insufficient funds in the account.'

    
    sender_acc = find_account(accounts,num_card,pin)
    if sender_acc is None:
        return False, 'Sender didn`t find'
    
    if sender_acc['balance'] < trade_cash:
        return False, 'Not enough balance'   
      
    reciever_acc = find_account(accounts, rec_card)
    
    if sender_acc == reciever_acc:
        return False, "The ricipient`s card number is incorrect."
    
    if reciever_acc is None:
        return False, 'Receiver didn`t find'
        
    sender_acc['balance'] -= trade_cash
    reciever_acc['balance'] += trade_cash
    
    add_history(histories, sender_acc['num_card'], f"Transfer to a card **** {rec_card[-4:]}, {reciever_acc['name']}.{reciever_acc['surname'][0]}", -trade_cash, sender_acc['balance'])
    add_history(histories, reciever_acc['num_card'], f"Recieved transfer from {num_card[-4:]} {sender_acc['name']}.{sender_acc['surname'][0]}", +trade_cash, reciever_acc['balance'])
    
    return True, f'Transfer {trade_cash}, to a card **** {reciever_acc["num_card"][-4:]}, {reciever_acc["name"]}.{reciever_acc["surname"][0]}, Your balance: {sender_acc["balance"]}'


def show_history(accounts, num_card, pin, histories):
    
    check_account = find_account(accounts, num_card, pin)
    if check_account is None:
        return False, "The Account didn`t find or incorrect PIN code."
    
    history_result = []
    for history in histories:
        if history['num_card'] == num_card:
            info = f"Card number **** {history['num_card'][-4:]} | Transaction: {history['type_transaction']} | Amount: {history['amount']} | Balance: {history['balance']}"
            history_result.append(info)
    
    if not history_result:
        return False, "Transaction history is empty"
    
    return True, '\n'.join(history_result)


        
def accounts_list(accounts, num_card, pin):
    if num_card == 'admin' and pin == 'admin':    
        total_bank_balance = 0
        result_lines = []
        
        for account in accounts:
            total_bank_balance += account['balance']
            info = f"'Account owner': {account['name']} {account['surname']} 'Cardholder card number': '**** **** **** {account['num_card'][-4:]}' 'Balance': {account['balance']}"
            result_lines.append(info)
            
        result_lines.append(f"Total bank balance is: {total_bank_balance}.")
        return True, "\n".join(result_lines)
    
    return False, 'Access error'

def remove_account(accounts,histories, num_card, pin):
    
    account = find_account(accounts,num_card,pin)
    
    
    if account is None:
        return False, 'Account not found'
    
    if account['balance'] !=0:
        return False, "You can not close account with a positive balance. First withdraw or transfer all the funds."
    
    histories.append({'num_card':num_card, 'type_transaction': 'The account was closed by the user', 'amount': 0, 'balance': 0}) 
    
    if account['balance'] == 0:
        accounts.remove(account)
        return True, f"We look forward to seeing you again."
    
    
    
def show_menu():
    print("**************************")
    print("  ===== MINI-BANK =====  ")
    print("**************************")
    
    print("1.Create Account.")
    print("2.Information about account.")
    print("3.Deposit money.")
    print("4.Withdraw money.")
    print("5.Transfer money.")
    print("6.History all transactions.")
    print("7.list all accounts.")
    print("8.Remove account.")
    print("0.Close.")
 


 

if __name__ == "__main__":
    accounts = [
        {"name": "denis", "surname": "roslov", "num_card": "0546702982", "pin": "3245", "balance": 0},
        {"name": "alex", "surname": "ivanov", "num_card": "1234567890", "pin": "1234", "balance": 1500},
        {"name": "maria", "surname": "petrova", "num_card": "2345678901", "pin": "5678", "balance": 3200},
        {"name": "andrey", "surname": "kovalenko", "num_card": "3456789012", "pin": "2468", "balance": 750},
        {"name": "olga", "surname": "shevchenko", "num_card": "4567890123", "pin": "1357", "balance": 5400},
        {"name": "maxim", "surname": "bondarenko", "num_card": "5678901234", "pin": "9876", "balance": 2100},
    ]
    

    histories = [
        {'num_card': '4567890123','type_transaction':"create_account", "amount":0, "balance": 0},
        {'num_card': '4567890123', 'type_transaction':"add_money", "amount":20, "balance": 20},
        {'num_card': '4567890123', 'type_transaction':"withdraw", "amount":5, "balance": 15},
        {'num_card': '6574567454', 'type_transaction':"withdraw", "amount":5, "balance": 15},
    ]
    
    
    is_running = True
    while is_running:
        show_menu()
        choice = input("Enter number 0-8: ")
        
        if choice == "1":
            name = input("Enter your name: ").strip()
            surname = input("Enter your surname: ").strip()
            pin = input("Create new PIN code: ").strip()
            res, answer =  create_account(accounts, name, surname, pin, histories)
            if res == True:
                print("Your account has been created, your card number:",answer)
            else:
                print(answer)
                
        elif choice == "2":
            num_card = input("Enter your card number: ").strip()
            pin = input("Enter your PIN code: ").strip()
            answer, text = account_info(accounts, num_card, pin)
            if answer == True:
                print('Account information', text)
            else:
                print(text)
            
        elif choice == "3":
            num_card = input("Enter your card number: ").strip()
            pin = input("Enter your PIN code: ").strip()
            amount = input("Enter the amount you wish to deposit: ").strip()
            answer, text = add_money(accounts, num_card, amount, pin, histories)
            if answer == True:
                print('The transaction was successful: ', text)
            else:
                print(text)
            
        elif choice == "4":
            num_card = input("Enter your card number: ").strip()
            pin = input("Enter your PIN code: ").strip()
            money = input("Enter the amount you wish to withdraw: ").strip()
            answer, text = withdraw_money(accounts, num_card, pin, money, histories)
            if answer == True:
                print('Your account balance: ', text)
            else:
                print(text)
                
        elif choice == "5":
            num_card = input("Enter your card number: ").strip()
            pin = input("Enter your PIN code: ").strip()
            trade_cash = input("Enter the amount wish you to send: ").strip()
            rec_card = input('Reciever card number: ').strip()
            answer, text = send_money(accounts, histories , num_card, pin, trade_cash, rec_card)
            if answer == True:
                print('The transaction was successful: ', text)
            else:
                print(text)
                
        elif choice == "6":
            num_card = input("Enter your card number: ").strip()
            pin = input("Enter your PIN code: ").strip()
            answer, text = show_history(accounts, num_card, pin, histories)
            if answer == True:
                print("Transaction history: ", text)
            else:
                print(text)
        elif choice == "7":
            
            num_card = input("Enter your card number: ").strip()
            pin = input("Enter your PIN code: ")
            success, info =accounts_list(accounts, num_card, pin)
            if success:
                print('Information of all bank accounts:\n ' +  info)
            else:
                print(info)
        elif choice == "8":
            choices = input("Are you sure you want to close the account ? ").strip().lower()
            if choices == 'yes':
                num_card = input("Enter your card number: ").strip()
                pin = input("Enter your PIN code: ").strip()
                answer, text = remove_account(accounts,histories, num_card, pin)
                if answer == True:
                    print("You have successfully closed the account.", text)
                else:
                    print(text)
            elif choices == 'no':
                print('The operation was cancelled.')
                
        elif choice == "0":
            is_running = False
        else:
            print('Wrong choise')
    
