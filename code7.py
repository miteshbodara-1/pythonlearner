class COMPUNY:
    def bank(self):
        print("JOB CREATED")

class sbi(COMPUNY):
    def employe(self):
        print("NOT WORK")

class hdfc(sbi):
    def privet(self):
        print("WORK")

bank = hdfc()
bank.bank()   
bank.employe() 
bank.privet()     
