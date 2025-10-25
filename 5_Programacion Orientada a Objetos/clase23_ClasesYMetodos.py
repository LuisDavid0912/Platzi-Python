# class Person:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age

#     def greet(self):
#         print(f"Hola, mi nombre es {self.name} y tengo {self.age} años")

# person1 = Person("Luis", 21)
# person2 = Person("David", 22)

# person1.greet()


# person2.greet()
#---------------------------------------------------------------------------------
class BankAccount:
    def __init__(self, account_holder, balance):
        self.account_holder = account_holder
        self.balance = balance
        self.is_active = True

    def deposit(self, amount):
        if self.is_active:
            self.balance += amount
            print(f"Se ha depositado {amount}. Saldo actual {self.balance}")
        else:
            print("La cuenta está inactiva. No se pueden hacer depósitos.")

    def withdraw(self, amount):
        if self.active:
            if amount <= self.balance:
                self.balance -= amount
                print(f"Se ha retirado {amount}. Saldo actual {self.balance}")

    def desactivate_account(self):
        self.is_active = False
        print(f"La cuenta ha sido desactivada.")

    def activate_account(self):
        self.is_active = True
        print(f"La cuenta ha sido activada.")

account1 = BankAccount("Luis David", 500)
account2 = BankAccount("Cristiano Ronaldo", 200000000000)

account1.deposit(200)
account2.deposit(100)
account1.desactivate_account()
account1.deposit(50)
account1.activate_account()
account1.deposit(50)
