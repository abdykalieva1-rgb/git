

class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self._balance = balance

    def deposit(self, amount):
        if amount > 0:
            self._balance += amount
        else:
            print("Сумма должна быть положительной")

    def withdraw(self, amount):
        if amount <= self._balance:
            self._balance -= amount
        else:
            print("Недостаточно средств")

    def __str__(self):
        return (f"Владелец: {self.owner}, Баланс: {self._balance}сом")


class SavingsAccount(BankAccount):
    def __init__(self, owner, balance=0, interest_rate=0.05):
        super().__init__(owner, balance)
        self.interest_rate = interest_rate

    def add_interest(self):
        self._balance += self._balance * self.interest_rate


class Bank:
    def __init__(self):
        self.accounts = []

    def add_account(self, account):
        self.accounts.append(account)

    def show_accounts(self):
        if not self.accounts:
            print("Счетов нет")
        for i, acc in enumerate(self.accounts, 1):
            print(f"{i}. {acc}")

    def save_to_file(self):
        with open("accounts.txt", "w", encoding="utf-8") as f:
            for acc in self.accounts:
                f.write(str(acc) + "\n")


bank = Bank()

while True:
    print("\n1 — Создать обычный счет")
    print("2 — Создать сберегательный счет")
    print("3 — Показать счета")
    print("4 — Пополнить счет")
    print("5 — Снять деньги")
    print("0 — Выход")

    choice = input("Выбор: ")

    if choice == "1":
        name = input("Имя владельца: ")
        bank.add_account(BankAccount(name))

    elif choice == "2":
        name = input("Имя владельца: ")
        bank.add_account(SavingsAccount(name))

    elif choice == "3":
        bank.show_accounts()

    elif choice == "4":
        bank.show_accounts()
        idx = int(input("Номер счета: ")) - 1
        if 0 <= idx < len(bank.accounts):
            amount = float(input("Сумма: "))
            bank.accounts[idx].deposit(amount)
        else:
            print("Неверный номер")

    elif choice == "5":
        bank.show_accounts()
        idx = int(input("Номер счета: ")) - 1
        if 0 <= idx < len(bank.accounts):
            amount = float(input("Сумма: "))
            bank.accounts[idx].withdraw(amount)
        else:
            print("Неверный номер")

    elif choice == "0":
        bank.save_to_file()
        print("Данные сохранены. Выход.")
        break

