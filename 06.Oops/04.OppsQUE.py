#QUE-1.write a oops classes to handle the following scenarios?
#.a user can create and view 2D coordinates
#.a user can find oout the distance between 2 coordinates
#.a user can find out the distance of a coordinate from orgin
#.user check if a point lies on the given line.
'''


class point:
    def __init__(self,x,y):
        self.x_cord=x
        self.y_cord=y
    def __str__(self):
        return'<{},{}>'.format(self.x_cord,self.y_cord)
    
    def euclidean_distance(self,other) :
        return ((self.x_cord-other.x_cord) **2+(self.y_cord-other.y_cord)**2)**0.5 #formula
    
    def distance_from_origin(self):
        return (self.x_cord**2+self.y_cord**2)**0.5 #formula hain distance from origin

class line:
    def __init__(self,A,B,C):#line
        self.A=A
        self.B=B
        self.C=C
    def __str__(self):
        return'{}x + {}y + {} = 0'.format(self.A,self.B,self.C)
    
    def point_on_line(line,point):#Ax+By+c=0
        if line.A*point.x_cord + line.B*point.y_cord + line.C==0:
            return "lies on the line"
        else:
            return "does not lies in the line"
        

p1=point(-1,-1)
p2=point(10,6)
#print(p1)
print(p1.euclidean_distance(p2))
print(p2.distance_from_origin())
l1=line(1,2,3)
print(l1)
print(p1)
print(l1.point_on_line(p1))'''


#QUE-2.A)Define a employee class with attributes role,department & salary,thise class also a show_detail method.
#B) Create an engineer class that inherits properties from employee & has additional attributes:name & gender.
# first method__
'''class employee:
    print("Hello employee:")
    def __init__(self,role,dept,salary):
        #print("Hello employee")# do bar print ho ja rha hai ktoki constructor do bar call ho rha hai super().ki vajah se
        self.role=role
        self.dept=dept
        self.salary=salary

    def show_detail(self):
        #print("name->",self.name)
        #print("gender->",self.gender)
        print("role->",self.role)
        print("department->",self.dept)
        print("salary->",self.salary)
e1=employee("accountant","finance",40000)
e1.show_detail()# part 1 complete

class engineer(employee):
    def __init__(self,name,gender):
        super().__init__("engineer","it",50000)# new_value assing kr diya
        print("Hello engineer:")
        self.name=name
        self.gender=gender
    def name_gen(self):
        print("Name->",self.name)
        print("Gender->",self.gender)

en1=engineer("alon musk","male")
en1.name_gen()# name or gender print nhi ho rha tha esliye method bna diya
en1.show_detail()# 2nd part complete'''


# 2nd method___(problem solve name and gender ka)
'''class employee:
    print("Hello employee:")
    def __init__(self,role,dept,salary):
        #print("Hello employee:")
        self.role=role
        self.dept=dept
        self.salary=salary

    def show_detail(self):
        print("role->",self.role)
        print("department->",self.dept)
        print("salary->",self.salary)
e1=employee("accountant","finance",40000)
e1.show_detail()# part 1 complet

class engineer(employee):
    def __init__(self,role,dept,salary,name,gender):
        print("hello engineer:")
        super().__init__(role,dept,salary)
        self.name=name
        self.gender=gender

    def display_detail(self):
        print("name->",self.name)
        print("gender->",self.gender)
        print("role->",self.role)
        print("department->",self.dept)
        print("salary->",self.salary)

en1=engineer("engineer","iT",50000,"alon musk","male")
en1.display_detail()'''

#QUE-3.Define a circle class to create a circle with radius r using the constructor
#Define an area()method of the class which calculates area of the circle
#Define a parimeter()method of the class which allows you to calculate the parimeter of the circle.
'''class circle:
    def __init__(self,r):
        self.radius=r
    def area(self):
        return 3.14*self.radius**2 
    def perimeter(self):
        return 2*3.14*self.radius
c1=circle(21)
print(c1.area())
print(c1.perimeter())'''

# QUES-4.A)Design & create  an online store for product(name,price)
#B) Track total product being created.
#C) create a static method to calculate discount on each product based on a % parameter
'''class product:
  count=0 #classmethod k liye 
  def __init__(self,name,price):
    self.name=name
    self.price=price
    product.count+=1
  @classmethod
  def get_count(cls):
   print(f"total product in store-> {cls.count}")

  def info_pro(self):
    print(f"price of {self.name} is Rs.{self.price}")

  @staticmethod
  def get_disc(price,discount):
    final_price=price-(price*discount/100)
    print(f"After discout of {discount}% the total price of product is {final_price}Rs.")
# mini problem product output k place pr product ka name output mai nhi aya.
p1=product("laptop",60000)
p2=product("phone",20000)
p3=product("cooler",35000)
p1.info_pro()
p1.get_disc(60000,20)
product.get_count()#class method ko fatch karne k liye class name ka use karte hai
 '''

 #QUES-5.Create a bus child clas that inherits from the vehicle class.The  default fare charge
 # of any vehicle is saeting capicity*100.If vehicle is bus instance,we need to add extra 10%
 # on full fare as a maintanance charge.So total fare for bus instance will become
 # the final amount=total fare + 10% of the total fare.
 # NOTE-The bus seating capicity is 50. so the final fare amount should be 5500.you need 
 # to override the fare () method of a vehicle class in bus class.  
class vehicle:
    def __init__(self,type,capicity):
        self.type=type
        self.capicity=capicity
    def fare(self):
        return self.capicity*100
class bus(vehicle):
    def fare(self):
        base_fare=super().fare()
        bus_fare= base_fare+0.1*base_fare  #10%->10/100=0.1
        return bus_fare
obj=bus("school bus",50)
print(obj.fare())



 







