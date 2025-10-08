class Bankaccount:
    def __init__(self, name, balance, pin):
        self.name=name
        self.balance=balance
        self.pin=pin
        self.active=True
        self.checkbook_request=False
        
account1= Bankaccount("vijay",100000,1234)
    
print("Account holder:",account1.name)
print("Account_balance:",account1.balance)
print("Account_pin:",account1.pin)
print("Active :",account1.active)
print("check_requested:",account1.checkbook_request)

class CheckBalance:
    def __init__(self, name, pin):
        self.name = name
        self.pin = pin

    def check_balance(self, entered_pin):
        if entered_pin == self.pin:
            print(f" Balance check allowed for {self.name}")
        else:
            print(" Invalid PIN")




    

        
        

    