from abc import ABC,abstractmethod
class RBI(ABC):
    @abstractmethod
    def IFSC_code(self):
        pass
    @abstractmethod
    def Home_loan(self):
        pass
    @abstractmethod
    def Gold_loan(self):
        pass

class SBI(RBI):
     def IFSC_code(self):
         print("IFSC code:SBI1234")
    
     def Home_loan(self):
       print("Home loan -10%")

     def Gold_loan(self):
       print("gold Loan-9%")

class ICICI(RBI):
    def IFSC_code(self):
          print("ICICI123")

    def Home_loan(self):
       print("Home loan -9%")

    def Gold_loan(self):
       print("gold Loan-8%")

class   HDFC(RBI):
    def IFSC_code(self):
          print("HDFC123")

    def Home_loan(self):
       print("Home loan -8%")

    def Gold_loan(self):
       print("gold Loan-7%")
s=SBI()
s.IFSC_code()
s.Gold_loan()
s.Home_loan()

i=ICICI()
i.IFSC_code()
i.Gold_loan()
i.Home_loan()

hi=HDFC()
hi.IFSC_code()
hi.Gold_loan()
hi.Home_loan()