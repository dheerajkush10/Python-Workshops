
#____Dunder function/magic method____>>>>
#addition- __add__(self,other):
#subtraction- __sub__(self,other):
#multiplication- __mul__(self,other):
#true division- __truediv__(self,other):
#modulus- __mod__(self,other):

#__comparision operator__
#equal to(==)- __eq__(self,other):
#not equal to(!=)- __ne__(self,other):
#less than(<)- __lt__(self,other):
#less than or eq.to(<=)-__le__(self,other):
#greater than(>)- __gt__(self,other):
#greater than or eq.to(>=)- __ge__(self,other):

#QUE-
""""class fraction:
    def __init__(self,x,y):
        self.num=x
        self.den=y # ansh or har
    def __str__(self):#print k andar obj ko dalne se automatic str call ho jayega..<<<
        return'{}/{}'.format(self.num,self.den)

fr1=fraction(3,4)
fr2=fraction(1,2)
print(fr1)# memory location print hoga...>>>>
print(fr2)"""
#QUES-
"""class add:
    def __init__(self,value):
        self.value=value
    def __add__(self,other):
        return self.value+ other.value
    def __sub__(self,other):
        return self.value-other.value
    def __mul__(self,other):
        return self.value*other.value
    def __truediv__(self, other):
        return self.value/other.value
            
num1=add(20)
num2=add(24)
print(num1+num2)
print(num1-num2)
print(num1*num2)
print(num1/num2)"""
#QUES-
"""class book:
    def __init__(self,pages):
        self.pages=pages
    def __add__(self,other):
        return self.pages+other.pages

b1=book(300)
b2=book(400)
print(b1+b2)"""
#QUES-
"""class complex:
    def __init__(self,r,i):
        self.real=r
        self.imag=i
    def show(self):
        print(self.real,"i+",self.imag,"j") 
complex1=complex(1,3)
complex1.show()"""

#question__
'''class complex:
    def __init__(self,r,i):
        self.real=r
        self.image=i
    def __add__(self,other):
        return(f"{self.real+other.real}+{self.image+other.image}i") 
    
c1=complex(1,3)
c2=complex(2,4)
c3=complex(4,6)
c4=complex(2,5)
print(c1+c2) 
print(c3+c4)'''

#QUES-Create a class called order which store item & price.
# use Dunder function __gt__() to convey that order1>order2 if price of order1>price of order2.

'''class order:
    def __init__(self,item,price):
        self.item=item
        self.price=price
#greater than--
    def __gt__(self,other):#self-ord1,other-ord2
        return self.price>other.price

ord1=order("green tea",40)
ord2=order("rusmalai",30)
print(ord1<ord2)'''

#QUES-
class person:
    def __init__(self,name,age):
        self.name=name
        self.age=age
    def __gt__(self,other):
        if self.age>other.age:
            return True
        else:
           return False
            
p1=person("ram",15)
p2=person("shyam",17)
print(p1>p2)
if p1>p2:
    print(p1.name,"will pay the bill")
else:
    print(p2.name,"will pay the bill")



'''#____DUNDER METHOD____(QUESTION)
class fraction:
    def __init__(self,x,y):
        self.num=x
        self.den=y
    def __str__(self):
        return'{}/{}'.format(self.num,self.den) #ye fraction me convert ke deta hai
    def __add__(self,other):
        new_num=self.num*other.den+other.num*self.den
        new_den=self.den*other.den
        return '{}/{}'.format(new_num,new_den)
    def __sub__(self,other):
        new_num=self.num*other.den-other.num*self.den
        new_den=self.den*other.den
        return '{}/{}'.format(new_num,new_den)
        
    def __mul__(self,other):
       new_num=self.num*other.num
       new_den=self.den*other.den
       return '{}/{}'.format(new_num,new_den)
    def __truediv__(self, other):
        new_num=self.num*other.den
        new_den=self.den*other.num
        return'{}/{}'.format(new_num,new_den)
    def convert_to_decimal(self):
        return self.num/self.den
    
    
f1=fraction(1,3)
f2=fraction(2,4)
print(f1)
print(f1+f2)
print(f1-f2)
print(f1*f2)
print(f1/f2)
print(f1.convert_to_decimal())'''


