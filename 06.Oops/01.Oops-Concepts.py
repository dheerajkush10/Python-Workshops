# OOPS(OBJECT ORIENTED PROGRAMING).....>>>>>
#CLASS- is a blueprint(map) of creating object(instance)
'''class student:
    name="dheeraj"
    marks=89 #attributes

#0BJECT/INSTANCE-is a actual data/ real things  (map ka use karke bahut sari real thing ka nirman karna )  
s1=student()
print(student.name,student.marks)
s2=student()
print(student.name)
student.name="aryan"#name or marks change kiya 
student.marks=67
s3=student()
print(student.name,student.marks)'''

'''class car:   

    colour="blue"
    brand="mercedes"
car1=car() 
print(car.brand,car.colour) # same work
print(car1.brand,car1.colour)'''


#******__________ CONSTRUCTOR___________******
#__init__()- constructor is a special method which is automatically call when object is make.
#USE-initialized attributes of object...
#SELF-reference parameter>>>.
class student:
   name="dheeraj"
   
   def __init__(self):#constuctor automatically call.
    print(self)# same and memory location bhi same
    #print(s1) yanha pr print nahi hoga 
    print("adding new student...")
s1=student()
s2=student()
print(s1)#same and memory location bhi same '''
print(s2)

'''class student:
    #name="dheeraj"
    def __init__(self,fullname,marks):# parameterized constructor
        self.name= fullname
        self.marks=marks
s1=student("dheeraj",99) 
print(s1.name,s1.marks) '''

'''class student:
    def __init__(self,name):
        self.name=name
        print("adding a new student..")
s1=student("dheeraj") 
print(s1.name)    
s2=student("mayank")  
print(s2.name) 
print("end..")'''
#********------CLASS AND INSTANCE ATTRRIBUTES-------*********
#CLASS attr-belong to class-> common
#OBJECT attr-belong to object-> unique
'''class application:
    papa="microsoft"
    def __init__(self,name,purpose):
        self.name=name
        self.purpose=purpose
app1=application("youtube","study") 
print(app1.name,app1.purpose)
app2=application("insta","fun")
print(app2.name,app2.purpose) 
app3=application("whatsapp","massege")  
print(app3.name,app3.purpose)
app4=application("facebook","injoy")
print(app4.name,app4.purpose) 
print(app2.papa) '''

'''class student:
    collage_name="MSDU AZAMGHAR"
    def __init__(self,name,marks):
        self.name=name
        self.marks=marks
s1=student("dheeraj",92) 
print(s1.name,s1.marks) 
s2=student("maanu",80)
print(s2.name,s2.marks) 
print(student.collage_name) # same
print(s1.collage_name)  #same'''

#________THE CAUSE OF INVENTION of __init__() function_______
'''class student:
    name="dheeraj"
    grade=10
s1=student() 
print(s1.name,s1.grade) # dono student ka same value ho ja rha hai
s2=student() 
print(s2.name,s2.grade) 


#_______!!!!!INSTANCE METHODS!!!!!_________
#Defination- method is a function that defined in class and  call from object.
class student:
    def show(self):
        print("I am dheeraj")
s1=student() 
s1.show()  '''

class apps:
    def __init__(self,name,mb):
        self.name=name
        self.mb=mb
    def show(self) :
        print(f"{self.name}",self.mb)
app1=apps("free fire",446) 
print(app1.name)
app1.show()
app2=apps("insta",56)
app2.show()

'''class student:
    def __init__(self,name,marks):
        self.name=name
        self.marks=marks
    def get_marks(self):
        print(f"{self.name} has marks={self.marks}")  
s1=student("dheeraj",92) 
s2=student("uday",84)
s1.get_marks() 
s2.get_marks()  ''' 



#*************************
#Qes-create the class that take name and marks of 3 subjects as argument/parameter in constructor
#then create a method to print the average?
'''class student:
    def __init__(self,name,marks):
        self.name=name
        self.marks=marks
    
    def get_avg(self):# instance method
        sum=0
        for i in self.marks:
            sum+=i
        print("Hi",self.name, "your avg score is:",sum/3)

s1=student("dheeraj",[92,89,84]) 
s1.get_avg()         
# ______NAME CHNGE________
s1.name="ironman"
s1.get_avg()'''

#______ CLASS MEHODE________
#1.belong in class not instance.
#2.first parameter-cls
#3.decorator-@classmethod
'''class bank_acc:
    account_type="saving account"
    def __init__(self,name,bank_name):
        self.name=name
        self.bank_name=bank_name
    @classmethod
    def get_account_type(cls):
        print(f"account type={cls.account_type}") #cls. se hi print hoga

acc1=bank_acc("dheeraj","BOB")
print(acc1.name,acc1.bank_name)
acc1.get_account_type()'''

'''class laptop:
    storage_type="ssd"
    def __init__(self,Ram,Storage):
        self.Ram=Ram
        self.Storage=Storage
    @classmethod
    def get_storage_type(cls):# get ki jagah ham display or show use kr sakte hai
        print(f"storage type={cls.storage_type}")
    @staticmethod    
    def get_discount(price,discount):#no self,no cls
        total_price=price-(price*discount/100)
        print(f"total price={total_price}")


lap1=laptop("16gb",512)
print(lap1.Ram,lap1.Storage)
lap1.get_storage_type()
lap1.get_discount(300,10)# same
laptop.get_discount(300,10) # same
#print(lap1) wrong'''

#exp_find output?
'''class person:
    name="anonymous"
    def change_name(self,name):
        self.name=name
p1=person()
print(p1.name)# output=anonymous
p1.change_name("dheeraj")
print(p1.name)#output=dheeraj
print(person.name)#output=anony...'''
#exp_find output?
'''class person:
    name="anonymous"
    def change_name(self,name):
        person.name=name
p1=person()
print(p1.name)# output=anonymous
p1.change_name("dheeraj")
print(p1.name)#output=dheeraj
print(person.name)#output= dheeraj'''

#exp_find output>>
'''class person:
    name="anonymous"
    @classmethod
    def change_name(cls,name):
        cls.name=name
p1=person()
print(p1.name)# output=anonymous
p1.change_name("dheeraj")
print(p1.name)#output=dheeraj
print(person.name)#output= dheeraj'''
        

#________STATIC METHOD______

#DEFINATION-It does not use class (cls) and instance (self)./it does not depend on class and instance.
'''class calculator:
    @staticmethod
    def add(a,b):
        return a+b
#print(calculator.add(3,4)) same   
result=calculator.add(3,4)  
print(result) '''

'''class student:
    @staticmethod
    def great():
        print("welcome")
student.great()  '''      
    








        
        




        





