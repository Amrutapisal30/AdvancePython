class ATM :
    def __init__(self,acc_no,name,bal):
        self.acc_no=acc_no
        self.name=name
        self.bal=bal
    def deposit(self,amount):
        if amount>0:
            self.bal=self.bal+amount  #bal=30000+5000=35000
        print("Deposited Amount",amount)#5000
        print("Current Balance",self.bal)#35000

    def withdraw(self,wamount):  #2000
        if wamount>0 and wamount<self.bal:
            self.bal=self.bal-wamount   #35000-2000=33000
        print("Withdrawn Amount : ",wamount)#2000
        print("Current Balance : ",self.bal)#33000
    
    def display(self):
        print(f"Account Number :{self.acc_no}   Name :{self.name}   Balance:{self.bal}")

usr1=ATM(123,"Aryan",30000)
while True:
    print("""1.display
          2.deposite
          3.withdraw
          4.exit""")
    ch=int(input("Enter choice="))
    if ch==1:
       usr1.display()
    elif ch==2:
        amt=int(input("Enter amount to be deposited="))  #5000
        usr1.deposit(amt)
    elif ch==3:
       amt=int(input("Enter amount to be withdraw="))
       usr1.withdraw(amt)#2000
    elif ch==4:
        break
    else:
        print("wrong choice")