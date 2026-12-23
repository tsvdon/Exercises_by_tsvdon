class MoneyNotEnoughError(Exception):
    pass

class PINCodeError(Exception):
    pass

class UnderageTransactionError(Exception):
    pass

class MoneyIsNegativeError(Exception):
    pass


init_pin_code, balance, age = input().split(', ')
balance = float(balance)
age = int(age)

while True:
    command = input()
    if command == 'End':
        break
    if command.startswith('Send Money'):
        money, pin_code = command.split('#')[1:]
        money = float(money)
        if balance < money:
            raise MoneyNotEnoughError('Insufficient funds for the requested transaction')
        if init_pin_code != pin_code:
            raise PINCodeError('Invalid PIN code')
        if age < 18:
            raise UnderageTransactionError('You must be 18 years or older to perform online transactions')
        balance -= money
        print(f'Successfully sent {money:.2f} money to a friend')
        print(f'There is {balance:.2f} money left in the bank account')
    elif command.startswith('Receive Money'):
        money = float(command.split('#')[1])
        if money < 0:
            raise MoneyIsNegativeError('The amount of money cannot be a negative number')
        half_of_money = money / 2
        balance += half_of_money
        print(f'{half_of_money:.2f} money went straight into the bank account')