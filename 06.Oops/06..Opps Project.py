'''#MY FIRST PROJECT>>>>>>>
class Atm:
    def __init__(self):
        self.pin=""
        self.balance=0
        self.menu()
#obj=Atm()#atm class ka object
#print(type(obj))
    def menu(self):
     user_input=input("""
    Hi how can i help you? 
    1. press 1 to create pin
    2. press 2 to change pin
    3. press 3 to check balance
    4. press 4 to withdraw
    5. anything else to exist
   """)
     if user_input=='1':
       #create pin
       self.create_pin() 
     elif user_input=='2':
    #change pin
      self.change_pin()
      #pass
    
     elif user_input=='3':
    #check balance
      self.check_balance()
      #pass 
     elif user_input=='4':
       #withdraw
       self.withdraw()
       #pass
     else:
      exit()
    def create_pin(self):  
       user_pin=input("enter your pin:")
       self.pin=user_pin

       user_balance=int(input('input your balance'))
       self.balance=user_balance
       print("pin created succesfully")
       self.menu() #continuty k liye

    def change_pin(self):
      old_pin=input("enter your existing pin:")
      if old_pin==self.pin:
        #change pin
        new_pin=input("enter new pin:")
        self.pin=new_pin
        print("pin change succesful:")
        self.menu()

      else:
        print("no change")
        self.menu() #fir se menu show hoga

    def check_balance(self):
      user_pin=input("enter your pin:")
      if user_pin==self.pin:
        print("your balance is",self.balance)
        self.menu()
      else:
        print("piease correct your pin:") 
        self.menu() 
           
    def withdraw(self):
      user_pin=input("enter your pin:")
      if user_pin==self.pin:
        #allow to withdraw
        amount=int(input("enter withdrawl amount:"))
        if amount<=self.balance:
          self.balance=self.balance-amount
          print("withraw successful is",self.balance)
        else:
          print("abbe garib:")
        self.menu()
obj=Atm()'''

'''# MY second project_______
class Acount:
    def __init__(self,acno,balance):
        self.acno=acno
        self.balance=balance
        self.choice()
    
    def choice(self):
        user_input=input("""1.press 1 to fillup\n
        2.press 2 to debit\n
        3.press 3 to credit\n
        4.press 4 to get balance
        """)
        if user_input=="1":
            #debite
            self.fill_check()
        elif user_input=="2":
            #credit
            self.debit()
        elif user_input=="3":
            #check bal
            self.credit()
        elif user_input=="4":
           #get balance
           self.get_bal()
        else:
            exit()

    def fill_check(self):
        input_acc=int(input("enter your accno:"))
        if input_acc==self.acno:
          print("go ahead")
          self.choice()
        else:
          print("please correct acount NO:")


    def debit(self):
        print("welcome to debit")
        user_amount=int(input("enter amount:"))
        if user_amount<=self.balance:
         self.balance-=user_amount
         print("Rs",user_amount,"was debited:")
         self.get_bal()
         self.choice()
        else:
           print("sale bhikhari")
           self.choice()


    def credit(self):
        print("welcome to credit:")
        user_amount=int(input("enter amount:"))
        if user_amount>0:
         self.balance+=user_amount
         print("Rs",user_amount,"was credited:")
         self.get_bal()
         self.choice()
        else:
           print("increase the amount: ->again press 3")
           self.choice()
           

    def get_bal(self):
        print("current time balance->",self.balance)

acc1=Acount(1234567,50000)'''

'''#____MY THIRD PROJECT_____

# write a program with class BILL .The user have the option to pay the bill either by cheque
# or by cash.use the inheritance to model this situation.
#type of inheritance(1-parent(bill),2-child(cash 0r cheque))
class Bill:
    def __init__(self,items,price):
        self.total=0
        self.items=items
        self.price=price

        for i in self.price:
            self.total+=i 

    def display_bill(self):
        print("Items\t\t\t price")
        for i in range(len(self.items)):
            print(self.items[i],'\t',self.price[i])
        print("-"*35)

        print("Total",self.total)

#items=["External hard disk","Ram","printer","pendrive"]
#price=[5000,2000,6000,800]
#note_type=[10,20,50,100,500,2000]
#note_val=[1,1,1,20,4,5]

#bill=Bill(items,price)
#bill.display_bill()

class cashpayment(Bill):
    def __init__(self,items,price,note_type,note_val):
        super().__init__(items,price)
        self.note_type=note_type
        self.note_val=note_val

    def show_cash_payment(self):
        super().display_bill()# dusre class mai hai display_bill esliye super().
        for i in range(len(self.note_type)):
            print(self.note_type[i],"*",self.note_val[i],"=",self.note_type[i]*self.note_val[i])

#cash=cashpayment(items,price,note_type,note_val)
#cash.show_cash_payment()

class chequepymennt(Bill):
    def __init__(self,items,price,cheque_no,bank_name):
        super().__init__(items,price)
        self.cheque_no=cheque_no
        self.bank_name=bank_name

    def show_cheque_payment(self):
        super().display_bill()
        print("cheque_no->",self.cheque_no)
        print("bank_name->",self.bank_name)


items=["External hard disk","Ram","printer","pendrive"]
price=[5000,2000,6000,800]
note_type=[10,20,50,100,500,2000]
note_val=[1,1,1,20,4,5]

option=int(input("would you like to pay by cheque or cash(1/2):"))
if option==1:
    cheque_no=input("Enter the cheque number")
    bank_name=input("Enter the name of the bank:")
    cheque=chequepymennt(items,price,cheque_no,bank_name)
    cheque.show_cheque_payment()
elif option==2:
    cash=cashpayment(items,price,note_type,note_val)
    cash.show_cash_payment()
else:
    exit()'''

#@@@@@_____MY 4TH PROJECT____@@@@@@
class NLPApp:
    def __init__(self):
        self.__database={}
        self.__first_menu()

    def __first_menu(self):
        first_input=input("""
        Hi! how would you like to proceed?
        1.Note a member? Register
        2.Already a menber? Login
        3.BY mistake visit here? Exit
        ENTER YOUR CHOICE:-""")
        

        if first_input=="1":
           self.__register()
        elif first_input=="2":
            self.__login()
        else:
           exit()

    def __second_menu(self):
        second_input=input("""
        Hi how would you to proceed?
        1.NER
        2.Language detectiion
        3.sentiment Analysis
        4,Logout
        ENTER YOUR CHOICE:-""")

        if second_input=="1":
            self.__ner()
        elif second_input=="2":
            self.__language()
        elif second_input=="3":
            self.__sentiment_aanalysis()
        else:
            exit()
        

    def __register(self):
        #print("register")
        name=input("enter name")
        email=input("eneter email")
        password=input("enter password")

        if email in self.__database:
            print("email already exists")
        else:
            self.__database[email]=[name,password]#key,values
            print("registration succesful,now login")
            print(self.__database)
            self.__login()

    def __login(self):
        #print("login")
        email=input("enter email")
        password=input("enter password")

        if email in self.__database:
            if self.__database[email][1]==password:
                print("login succesful")
                self.__second_menu()
            else:
                print("wrong passord.Try again")
                self.__first_menu()
        else:
            print("This email is not register")
            self.__first_menu()


    
obj=NLPApp()




    

            




