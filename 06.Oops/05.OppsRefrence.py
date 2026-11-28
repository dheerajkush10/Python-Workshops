"""class person:
    def __init__(self,name_input,country_input):
        self.name=name_input
        self.country=country_input
    def greet(self):
        if self.country=='india':
            print('namaste',self.name)
        else:
            print('hello',self.name)
 
p1=person('dheeraj','india')        
print(p1.country)
p1.greet()
# attribute creation from outside of the class>>>>
p1.gender="male"
print(p1.gender)"""

# Refrence variable
#.refrence variable hold the objects(obj ka adress store karana)
#.we can create objects without refrence variable
# an object can have multiple refrence varible

#object without a refrence>>>>
'''class person:
    def __init__(self):
        self.name="dheeraj"
        self.gender="male"
p=person()# 0bject bn gya or use p refrence variable  mai store kr diya
print(p.name)
#change attribute value with the help of 2nd object
q=p
print(p.name)#same
print(q.name)#same
q.name="ankit"
print(p.name)'''

# pass by refrence
'''class person:
    def __init__(self,name,gender):
        self.name=name
        self.gender=gender

#outside the class
def greet(person):
  print(id(person))
  person.name="ankit"
  print(person.name)#change
  
    #def greeet(seif):
        #print("i am",self.name,"an i am",self.gender)
  print("i am ",person.name,"and i am a",person.gender)
p=person("dheeraj","male")
#p.greet()
print(id(p))
greet(p)# pass by refrence
print(p.name)#change
print(id(p))#no change yani (mutable)'''

# instance variable
'''class person:
    def __init__(self,name,gender):
        self.name=name
        self.ged=gender#self.name or self.ged instance var hai

p1=person("dh","male")
p2=person("dk","male")'''


#list of object>>>>!!!

class person:
    def __init__(self,name,gender):
        self.name=name
        self.gender=gender
p1=person("dk","male")
p2=person("mk","male")
p3=person("ankita","female")
l=[p1,p2,p3]
for i in l:
 #print(i)
 print(i.name,i.gender)


        


