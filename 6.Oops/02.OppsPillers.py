# _______OOPS PILLERS_________
#1.Encapulation->>>
#DEFINATION-Wrapping data $ function into single unit.
#In simple words- (data ko protect karana)
#*** public-(self.balance)
#*** protect-(self._balance)
#*** private-(self.__balance)
#1.getter-The main work of getter is acess(read) the private variable.
#2.setter-change the value o private variable.
#_____private attribute and method____
'''class bankaccount:
    def __init__(self,name,balance):
        self.name=name#public
        self.__balance=balance#private
# ______Acess in private use of getter_______
    def get_balance(self):
        return self.__balance
        
acc1=bankaccount("dheeraj",60000) 
print(acc1.name)  # error dega(private hai) 
#acc1=acc1.get_balance()#same
#print(acc1)
#print(acc1.get_balance())
# koi bhi balance change kr sakta ,esliye balance ko private karna jaruri hota hai
acc1.balance=30000
print(acc1.get_balance())'''

'''class student:
    def __init__(self,marks):
        self.__marks=marks#private
# acess private variable with the help of getter methode 
    def get_marks(self):#get->show bhi sakte hai
        return self.__marks   
s1=student(34)
#print(s1.self.__marks) wrong
#print(s1.marks)# ye sahi hai
print(s1.get_marks())'''

'''class account:
  def __init__(self,acc_n0,acc_pass):
    self.acc_n0=acc_n0
    self.a__cc_pass=acc_pass
acc1=account(2345678,"dheeraj123")
print(acc1.acc_n0)
print(acc1.__acc_pass) # error dega'''


'''class password:
    def __init__(self,insta):
        self.__insta=insta

p1=password(231667) #AttributeError ayega to hamara variable private rahega
print(p1.insta)'''

'''class password:
    def __init__(self):
        self.__insta="23109493" # no change pass and no acess pass outside the class
    def get_insta(self):# use getter acess private
        return self.__insta
p=password()
# acess karne ka pryas
#print(p.insta)
print(p.get_insta())
# chnge karne ka prayas
#p.insta="1234567"
#print(p.insta)'''

'''class student:
    def __init__(self): # marks ko agr aise initilize karna hai to marks parameter nahilange
        self.__marks=56
# use of getter____
    def get_marks(self):
        return self.__marks
s1=student()  
print(s1.get_marks())#same
s1=s1.get_marks()#same
print(s1)'''


#******________use of setter_______******
'''class bankaccount:
    def __init__(self,name,balance):
        self.name=name
        self.__balance=balance #private
    def get_balance(self) :
        return self.__balance
 #____change balance_____ 
    def set_balance(self,newbalance):
        self.__balance=newbalance  
acc1=bankaccount("dheeraj",4000) 
acc1.set_balance(500)
print(acc1.name,acc1.get_balance())#call
print(acc1.name,acc1.set_balance)# set.balance k place pr get.balance bhi kr sakte hai'''

'''class student:
    def __init__(self):
        self.__marks=45
    def set_marks(self,marks):
        self.__marks=marks
    def get_marks(self):
        return self.__marks
s1=student()
print(s1.get_marks()) # get value ko print karne k liye.
s1.set_marks(50) #change       
print(s1.get_marks())'''

#MY FIRST PROJECT>>>>>>>encapsulation
class Atm:
    def __init__(self):
        self.pin=""
        self.__balance=0
        #self.menu()
#obj=Atm()#atm class ka object
#print(type(obj))
    def get_balance(self):
      return self.__balance
    
    def set_balance(self,new_value):
      #self.__balance=new_value
      if type(new_value)==int:
        self.__balance=new_value
      else:
        print("chal bhosdik")

    '''def menu(self):#comment kiya kyoki sbhi methode ko alg alg call karna tha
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
       #pass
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
      exit()'''
    def create_pin(self):  
       user_pin=input("enter your pin:")
       self.pin=user_pin

       user_balance=int(input('input your balance'))
       self.__balance=user_balance
       print("pin created succesfully")
       #self.menu() #continuty k liye

    def change_pin(self):
      old_pin=input("enter your existing pin:")
      if old_pin==self.pin:
        #change pin
        new_pin=input("enter new pin:")
        self.pin=new_pin
        print("pin change succesful:")
        #self.menu()

      else:
        print("no change")
        #self.menu() #fir se menu show hoga

    def check_balance(self):
      user_pin=input("enter your pin:")
      if user_pin==self.pin:
        print("your balance is",self.__balance)
        #self.menu()
      else:
        print("piease correct your pin:") 
        #self.menu() 
           
    def withdraw(self):
      user_pin=input("enter your pin:")
      if user_pin==self.pin:
        #allow to withdraw
        amount=int(input("enter withdrawl amount:"))
        if amount<=self.__balance:
          self.__balance=self.__balance-amount
          print("withraw successful is",self.__balance) # amount bhi print kr sakte h
        else:
          print("abbe garib:")
        #self.menu()
obj=Atm() 
#obj.create_pin()
#obj.balance="heyhey" # balance change outside the class esliye private karna
#obj.withdraw()# code crash ho jayega kyoki balance string bn gya hai
#obj._Atm__balance="heyhey"#change balance
#obj.__balance="heyhey"# code crash nahi hoga(balance no change)
#obj.withdraw()
#print(obj.get_balance())
#obj.set_balance(10000)
print(obj.get_balance())
#if user pagl ho gya or
obj.set_balance("heyhey") # code crash nhi hoga kyoki set method mai hamne check lagaya hai(keval int.)
print(obj.get_balance())#balance abhi bhi 0 hai
obj.set_balance(10000)
print(obj.get_balance()) # balance 10000 ho gya (kyoki ye int hai)
#obj.withdraw()



#**************************
# Aggregation symbol->dimond
class customer:
   def __init__(self,name,gender,age,adress):
      self.name=name
      self.gen=gender
      self.age=age
      self.adress=adress
      
   def print_adress(self):
     #print(self.adress.city,self.adress.pin,self.adress.state)
     #print(self.adress.__city,self.adress.pin,self.adress.state)#private city
     print(self.adress.get_city(),self.adress.pin,self.adress.state)#(self.adress._Adress__city), bhi kr sakte hai


   def edit_profile(self,new_name,new_city,new_pin,new_state):
        self.name=new_name
        self.adress.edit_adress(new_city,new_pin,new_state)

# esliye separeted class banaya
class Adress:
   def __init__(self,city,pin,state):
      #self.city=city
      self.__city=city#city ko private kr diya ab acess nhi hoga
      self.pin=pin
      self.state=state

# use getter__
   def get_city(self):
    return self.__city
   
   def edit_adress(self,new_city,new_pin,new_state):
      self.__city=new_city
      self.pin=new_pin
      self.state=new_state
   
add1=Adress("ghazipur",262308,"up")
cust=customer("dheeraj","male",19,add1)#class k cunstructor k andar obj bhej rha hu yahi aggregation hai
cust.print_adress()
cust.edit_profile("mayank","khatima",23456,"uk")
cust.print_adress()

#.____Inheritance_____
#Symbol->triangle
# A class can inherit from another class
# #Defination-Reusing attr and method from parent class.
#benifit- code reusebility
#parent class- Parent class is the class where from child class asses data.
#___what get inherited?
#1.constructor,attribute,method,2.Non private attribute,3.none private method

'''class employee: #parent class
    start_time="10am"
    end_time="2pm"
class teacher(employee):#inherites(teaher child class)
    def __init__(self,name):
        self.name=name
t1=teacher("dheeraj") 
print(t1.name,t1.start_time,t1.end_time)''' 

# IF time change_______
'''class employee:
    start_time="10am"
    end_time="2pm"
    def change_time(self,new_end_time):
        self.end_time=new_end_time#self.end_time karna jaruri nhi hai(end_time=new_end_time)
class teacher(employee):
    def __init__(self,subject):
        self.subject=subject
t1=teacher("math")  
t1.change_time("4pm") 
print(t1.subject,t1.start_time,t1.end_time)'''

'''#problem face__
class user:#parent
    def __init__(self):
        self.name="modiya"
        self.gender="6ka"
    def login(self):
        print("login")
class student(user):#child->inherit kr rha hai 
    def __init__(self):#esko delet karne se name inherit ho jayega
        self.rollno=23
    def enroll(self):
        print("enroll into the course")
u=user()
s=student()
print(s.rollno)
s.login()
s.enroll()
print(s.name)#problem creat because pahle student class ko call hoga or uska khud ka constructor already present
#hone k karan user class ka constructor call nhi hoga or child class parent class k data ko inherit nhi kr payega.
'''
'''# first concept____
class phone:
    def __init__(self,price,brand,cemara):
        print("kare sare ka haal-chal")
        self.pricr=price
        self.brand=brand
        self.cemra=cemara
    def buy(self):
      print("buying a phone)
    
class smartphone(phone):
    pass
s=smartphone(56000,"apple",13)
s.buy()
#agr child class k pas khud ka costsrutor nahi hai to python parent class k pass jata hai or uske constructor ko excute kr deta hai.
'''
'''# second concept____
class phone:
    def __init__(self,price,brand,cemara):
        print("kare sare ka haal-chal")
        self.pricr=price
        self.brand=brand
        self.cemra=cemara
    def buy(self):
        print("buying a phone")
class smartphone(phone):
    def __init__(self,os, ram):
        self.os=os
        self.ram=ram
        print("badiya h marde")
    
s=smartphone("android","6gb")
#print(s.brand) #error dega kyoki khud ka costructor present hai or vahi excute ho gya 
'''
# third concept____
'''# first concept____
class phone:
    def __init__(self,price,brand,cemara):
        self.__price=price
        self.brand=brand
        self.cemra=cemara
# getter
    def show(self):
        return self.__price
    

class smartphone(phone):
    def check_price(self):
        return self.__price #print bhi use kr sakte hai
    
s=smartphone(56000,"apple",13px)
print(s.show())#acess ho jayega ->getter
print(s.brand) # ye acess ho jayega kypki ye private nahi hai
print(s.check_price()) #nhi acess hoga'''

'''# exp__find output
class father:
    def __init__(self,monum):
        self.__mo=monum

    def show(self):# act as a getter method
        print(self.__mo)

class son(father):
    def display(self):
      print("thise is in child class")

x=son(123456789)# parent ka constructor call hoga 
x.show()
x.display()'''

'''# exp_ find output
class parent:
    def __init__(self,num):
        self.__num=num
    def get_num(self):
        return self.__num
class child(parent):
    def __init__(self,val,num):
        self.__val=val
        self.num=num
    def get_val(self):
        return self.__val
son=child(100,10)
#print(son.get_num())# child class ka constru.. present hone k karan parent class ka constructor call nhi huaa 
# esliye error de rha hai
print(son.get_val())'''

'''#exp__find output
class A:
    def __init__(self):
        self.var1=100
    def display1(self,var1):
        #self.var1=var1 #different(ye karne se output=200)
        print("class A-->>",self.var1) #different
class B(A):
    def display2(self,var1):
        print("class B->>",self.var1)
obj=B()
obj.display1(200)'''


'''class animal:
    def sound(self):
        print("animal make sound")
class dog(animal):
    pass
d1=dog()  
d1.sound() '''

'''#exp____
class car:
    @staticmethod
    def start():
        return"car started...."
    @staticmethod
    def stop():
        print("car stopped..")
class toyota(car):
    def __init__(self,name):
        self.name=name
car1=toyota("defender")
print(car1.name,car1.start())
print(car1.name,end=" ")#dusre tarike se kiya
print(car1.stop())'''

#COnstructor Inheritance_____(child class se parent class mai value inherit karna)
'''class person:#parent class
    def __init__(self,name,surname):
        self.name=name
        self.surname=surname
class student(person): #child class
    pass 
s1=student("dheeraj","kushwaha") 
print(s1.name,s1.surname) '''

#Super() method- super method parent class k constructor ya method ko call karne
# k liye kiya -jata hai
#benifit-smart way to call both (child and parent constructor)
#NOTE-super() keyword alwaysuse iside the child class.(note work outside the class)
'''#exp 1.
class person:
    def __init__(self,name):
        self.name=name
class student(person):
    def __init__(self,name,age) :
        super().__init__(name)#dot lagana jaruri hai semicolon nahi.. 
        self.age=age
s1=student("dheeraj",19)#pahle khud ka conatructor call hoga
print(s1.age,s1.name)'''

'''#exp 2.
class phone:
    def __init__(self,price,brand,cemera):#2nd call(how are you print hoga) or instance var initilise ho jayega
        print("how are you")
        self.price=price
        self.brand=brand
        self.cemara=cemera
class smartphone(phone):
    def __init__(self,price ,brand,cemera,os,ram):#1st call ye hoga to (hello coader print hoga)
        print("hello coader")
        super().__init__(price,brand,cemera)#2nd call
        self.os=os
        self.ram=ram
        print("by coader") # third print
s=smartphone(43000,"apple",13px,"ios",2)'''

'''#exp1__
class parent:
    def __init__(self,num):
        self.__num=num
    def get_num(self):
        return self.__num
class child(parent):
    def __init__(self,num,val):
        super().__init__(num)
        self.__val=val
    def get_val(self):
        return self.__val
obj=child(10,200)
print(obj.get_num())
print(obj.get_val())'''

# exp2___find output
# method overriding-> dono class mai same method hota hai,or call karne pr hamesh child class excute hota hai
#exp___
'''class phone:
    def __init__(self,price,cemera,brand):
        self.price=price
        self.cemera=cemera
        self.brand=brand
    def buy(self):
        print("buying a phone")
class smartphone(phone):
    pass
    def buy(self):
        print("buying a smartpn")
obj=smartphone(20000,"8px","sumsung")
obj.buy()'''


'''class parent:
    def __init__(self):
        self.__num=100
    def show(self):# overriding
        print("parent->",self.__num)
class child(parent):
    def __init__(self):
        super().__init__()
        self.__var=200
    def show(self):#overriding
        print("class->",self.__var)
obj=child()#pahle child ka constructor call hoga fir super ki vajah se parent ka constru call hoga 
obj.show()'''#mgr operator overriding mai child clas ka method excute hota hai(show method)

#type of inheritance_____*****
#1.single inheritance(parent->child)
#2.multilevel inheritance(grand f->father->child)
#3.hierarchical inheritance(parent->child1,child2,child3)
#4.multiple inheritance and Dimond problem (parent11,parent2->child)
#5.hybrid inheritance

#____multilevel; inheritance_____
'''class employee:
    start_time="10am"
    end_time="2pm"
class adminstaff(employee):
    def __init__(self,role):
        self.role=role
class accountant(adminstaff):
    def __init__(self,role,salary):
     super().__init__(role) 
     self.salary=salary
     
acc1=accountant("CA",60000)
print(acc1.role,acc1.salary,acc1.end_time)'''


'''class product:
    def review(self):
        print("product cudtomer review")

class phone(product):
    def __init__(self,price,cemera,brand):
        self.price=price
        self.cemera=cemera
        self.brand=brand
    def buy(self):
        print("buying a phone")
class smartphone(phone):
    pass
    def show(self):
        print("buying a smartpn")
obj=smartphone(20000,"8px","motorola")
obj.review()#multilevel
obj.buy()
obj.show() '''

'''#___Hierarchial_____(single parent-> two children)
class phone:
    def __init__(self,price,brand,cemera):
        print("hello dheraj")
        self.price=price
        self.brand=brand
        self.cemera=cemera
    def buy(self):
        print("buying a phone")

class smartphone(phone):
    pass
class featurephone(phone):
    pass

obj=smartphone(20000,"sumsung","16px")
obj.buy()
obj=featurephone(19000,"vivo","8px")
obj.buy()'''

#____multiple_____
'''class phone:
    def __init__(self,price,brand,cemera):
        self.price=price
        self.brannd=brand
        self.cemera=cemera
    def buy(self):
        print("phone kharid liya beta:")
class product:
    def review(self):
        print("product customer *****")
class smartphone(phone,product):
    pass
s=smartphone(23000,"mi","3px")
s.buy()#phone ka method hai
s.review()#product ka method hai
print(s.cemera)'''

'''# best exp____
class teacher:
    def __init__(self,salary):
        print("hello teacher")
        self.salary=salary

    def change_salary(self,new_salary):
        self.salary=new_salary
        return self.salary


class student:
    def __init__(self,marks):
        print("hello gandu log")
        self.marks=marks

    def change_marks(self,new_marks):
        self.marks=new_marks

class TA(teacher,student):
    def __init__(self,salary,marks,name):
        super().__init__(salary)
        student.__init__(self,marks)
        self.name=name
        
obj=TA(2000,92,"jadugar")
print(obj.salary,obj.marks,obj.name)
print("new salary->",obj.change_salary(50000))'''


'''# ____Dimond Problem____
class phone:
    def __init__(self,price,brand,cemera):
        print("hello dheeraj")
        self.price=price
        self.brannd=brand
        self.cemera=cemera
    def buy(self):
        print("phone kharid liya beta:")
class product:
    def buy(self):#overriding.
        print("product customer *****")
class smartphone(phone,product):
    pass
s=smartphone(23000,"mi","3px")
s.buy()#phone or product method mai se kon sa by excute hoga ans->child jisko pahle preference dega yani(phone) 
'''

'''# exp__find output..
class A:
    def m1(self):
        return 20
class B(A):
    def m1(self):# overriding mai hamesha child ka method excute hota hai
        return 30
    def m2(self):
        return 40
class C(B):
    def m2(self):
        return 20
# ye kuchh work nhi kr rha hai kyoki constru.. hai hi nahi    
obj1=A()
obj2=B()
obj3=C()
print(obj1.m1())# 0utput(20)
print(obj2.m1())#overriding case face kr raha hai(output30)
print(obj2.m2())#(output 40)
print(obj3.m1())#inherit kr rha hai(output 30)
print(obj3.m2())#overriding ka case face kr rha hai to hamesha child class excute hota hai (output-20)'''


#**********************

#______polymorphism____(means:-many form)
#1.method overriding
#2.method overloading
#3.operator overloading

#_____Method overloading_____
#defination:-method overloading is a concept where inside your class you have multiple methode with the same 
# name,but output is different based on input.unfortunantly it is a not work in python..

'''class shape:
    def area(self,radius):
        return 3.14*radius*radius
    def area(self,l,b):
        return l*b
s=shape()
s.area(2)#error show
print(s.area(3,4))'''

'''#implimentation___
class shape:
    def area(self,a,b=0):
        if b==0:
            return 3.14*a*a
        else:
            return a*b
s=shape()
print("area of circle->",s.area(2))#b=0 hai
print("area of ayat->",s.area(3,4))#b zero nahi hai'''

# _____Operator overloading_____
#implimentation:-by magic method

'''print("hello"+"world")#concatenate
print(4+5)# addition
l=[2,4,5,6]+[1,2,3]#merjing
print(l)'''

#____ABSTRACTION___
#Defination-hiding internal details & showing only essential feature.
#NOTE-abstractclass ka object nahi bna sakte.

'''from abc import ABC,abstractmethod  #module
class BankApp(ABC):#1st

    def database(self):
        print("connected to database:")

    @abstractmethod # 2nd(decorator)
    def security(self):# esmai impliment nahi karte hai 
        pass

class MobileApp(BankApp):

    def mobile_login(self):
        print("login into mobile.")
#mob=MobileApp() # object nahi banega ,ap bankapp ko tb tk inherit nhi kr sakte jb tk ap bankapp ka abstractmethod apne class mai add nhi ke lete 

    def security(self):
        print("mobile security")

mob=MobileApp()# object bn gaya
mob.database()
mob.mobile_login()
mob.security()# overriding
obj=BankApp() # error-abstractclass ka obj nhi bna sakte'''


'''from abc import ABC,abstractmethod
class Animal(ABC):#1st
    def cow(self):
        print("bachhA ki maa")
    def buffalow(self):
        print("padda ki maa")
    @abstractmethod
    def milk(self):
        pass
class Son(Animal):
    def bachha(self):
        print("cow ka beta")
    def padda(self):
        print("buffalow ka beta")

#s1=Son()# obj nhi banega -animal ko inherit karne k liye son class mai animal ka abstractmethod banana hoga
    def milk(self):
        print("cow and buff dono milk deti hai")
s1=Son() #obj bn gaya
s1.milk()#overriding'''







        






  





 
                                      



                      
                                      



           
    




        



  
