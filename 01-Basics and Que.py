# QUE-1.Calculate square root:
"""import math
num=int(input("enter a num:"))
print(math.sqrt(num))"""

# 2nd method___
"""num=int(input("enter a num"))
sqr=num**0.5
print(sqr)"""

"""#QUE-2 CALCULATE SQUARE__
num=5
print(num**2)

#QUE-3 Calculate area of tringle__
base=int(input("enter A:"))
height=int(input("enter H:"))
Area_tri=0.5*base*height
print(Area_tri)"""

# QUE-4.Programe to check if a num is positive,nagetive and zero__
"""num=int(input("enter a number"))
if num>0:
    print("positive num")
elif num<0:
    print("nagetive num")
else:
    print("zero")"""

"""#QUE-5.Checkm leap year:
y=int(input("enter any year"))
if(y%4==0 and y%100!=0)or(y%400==0):
    print("leap year")
else:
    print("note leap year")"""

'''# QUE-5.Check prime number:2,3,5,7,11...
num = int(input("enter a num:"))
if num == 1:
    print("not prime")
elif num > 1:
    for i in range(2, num):  # range(2,2) loop nahi chalega esliye else chalega
        if num % i == 0:#range num-1 tk chaLEGA
            print("not prime")
            break#num=4,6,8,10.. ki liye loop stop ho jAYega
    else:
        print("prime")'''

"""#QUE-6 Generate a random number___
import random
num=random.randint(0,6)
print(num)"""

'''# QUE-PRINT prime number of given range___
lower = int(input("enter lower range"))
uper = int(input("enter uper ranger"))
for num in range(lower, uper + 1):
    if num > 1:
       for i in range(2, num):
            if num % i == 0:
                 break
            else:
              print(num,end=" ")'''

'''#que7. convert km to miles?
km=int(input("enter the km:"))
convert=km*0.62
print(f"{convert} miles")'''

'''#que-fabonnaci sequence??
n=int(input("enter a number:"))
a,b=0,1
for i in range(n):
    print(a,end=" ")
    a,b=b,a+b'''

'''#que3.Armstrong number??
num=int(input("enter a number:"))
ord=len(str(num))
temp=num
sum=0
while num>0:
    digit=num%10
    sum=sum+digit**ord
    num=num//10
if sum==temp:
    print("Armstrong")
else:
    print("Not Armstrong")'''



'''#que-8 find armstrong number in given interval??
lower=int(input("enter lower limit"))
upper=int(input("enter upper limit:"))
#sum=0
for num in range(lower,upper+1):
   temp=num
   ord=len(str(num))
   sum=0
   while num>0:
      digit=num%10
      sum=sum+digit**ord
      num=num//10
   if sum==temp:
     print(temp)
   else:
     pass'''

'''#que9- sum of the natural number??
num=int(input("enter a number"))
sum=0
for i in range(num+1):
    sum=sum+i
print(sum)'''

'''#que10-sum of every element in list"
list=[1,2,3,4,5,6]
sum=0
for i in list:
    sum+=i
print(sum)'''

'''#with the helf of function??/
l=[1,2,3,4,5,6]
def sum(l):
    sum=0
    for i in l:
        sum+=i
    return sum

print(sum(l))'''
    
'''#que11- square every element in given list??
l=[2,3,4,5,6]
res=[]
for i in l:
    square=i**2
    res.append(square)
print(res)
'''
'''#second method->using list comprehension..
l=[2,3,4,5,6,7]
square=[i**2 for i in l]
print(square)'''

'''#with the help of lambda function??/
l=[1,2,3,4,5]
square=list(map(lambda x:x**2,l))
print(square)'''

'''#swapping  two number??
n1=int(input("enter first num:"))
n2=int(input("enter second num:"))
print("value before swapping are",n1,"and",n2)
#swap..
n1,n2=n2,n1
print("value after swapping are",n1,"and",n2)'''

'''#with the help of function??
def swap(n1,n2):
    return n2,n1
n1=int(input("enter first num:"))
n2=int(input("enter second num:"))
print("value before swapping are",n1,",",n2)
x,y=swap(n1,n2)
print("value after swapping are",x,",",y)''' 

#que-12..

'''n=int(input("enter a number:"))
number=[]
for i in range(n):
    num=int(input("enter a number"))#number input le sakte hai utni bar jitna hm n input lange..
    number.append(num)
square=list(map(lambda x:x**3,number))
print(square)'''

#que-13 power of 2 in given range??
'''nterm=int(input("enter a terms:"))
power=list(map(lambda x:2**x,range(1,nterm+1))) 
print(power)
'''
'''#1**1,2**2,3**3  in given range ka value store karo list mai
nterm=int(input("enter a terms:"))
power=list(map(lambda x:x**x,range(1,nterm+1))) 
print(power)'''

#print inside 1-100 number divisible by 13??
'''for i in range(1,100):
    if i%13==0:
        print(i,end=" ")'''

#given list[5,78,45,55,15,34] store in a list if number divisible by 5??
'''list=[5,78,45,55,15,34]
res=tuple(map(lambda x:x%5==0,list))#list capable nhi hai
print(res)'''
#ye code true or false store karegi list mai

#try another method using->for loop
'''list=[5,78,45,55,15,34]
res=[]
for i in list:
    if i%5==0:
        res.append(i)
    else:
        pass
print(res)'''

#try another method using-> filter--
'''list=[5,78,45,55,15,34]
res=tuple(filter(lambda x:x%5==0,list))#list capable nhi hai
print(res)''' 

#que-14 in give range input a number and store them list and check num is odd or even??
'''n_range=int(input("enter range:"))
res=[]
for i in range(n_range):
    n_list=int(input("enter a number:"))
    res.append(n_list)
print(res)
for i in res:
    if i%2==0:
        print(i,"-even")
    else:
        print(i,"-odd")'''

'''#QUE-15 profit and loss code??
cost=int(input("enter cost price"))
selling=int(input("enter selling price"))
if selling>cost:
    print("profit->",selling-cost,"rs")
elif selling<cost:
    print("loss->",cost-selling,"rs")
else:
    print("NO profit NO loss ")'''

'''#loss and profit percentage??
cost=int(input("enter cost price"))
selling=int(input("enter selling price"))
if selling>cost:
    profit=selling-cost
    profit_per=(profit/cost)*100
    print("profit percent->",profit_per,"%")
elif selling<cost:
    loss=cost-selling
    loss_per=(loss/cost)*100
    print("loss percent->",loss_per,"%")
else:
    print("NO profit NO loss ")'''

#QUE-16.WAP TO convert a character lower case to upper case vise versa,??
#ord()-find ascii value for any char.
#chr()-find char for any ascii value.
#logic-A-65,a-97
#97-65=32
'''char=input("enter any character:")
asc=ord(char)
if char.isupper():#capital-small
    asc=asc+32
    print(chr(asc))
else:
    asc=asc-32#small->capital
    print(chr(asc))'''

'''#QUE-17 enter string and find ascii value for every char??
str=input("enter string:")
for char in str:
    print(char,"-",ord(char))'''

'''#convrt decimal to binary,octal,hexadecimal??
decimal=int(input("enter any decimal num:"))
print(bin(decimal))
print(oct(decimal))
print(hex(decimal))'''

#18.find the factor of number?
'''num=int(input("enter a number:"))
for i in range(1,num+1):
    if num%i==0:
      print(i,end=" ")'''

'''#Que-19.count vowels in given string:
str=input("enter the string:")
vowels="aeiouAEIOU"
count=0
for ch in str:
    if ch in vowels:
        count+=1
print(count)'''

'''#QUE20.count alphabate in str??
str=input("enter the string:")
vowels="aeiouAEIOU"
count=0
for ch in str:
    if ch not in vowels:
        count+=1
print(count)'''

'''#que-21 merge dono code alpha+vowels>>?
str=input("enter the string:")
vowels="aeiouAEIOU"
total_al=[]
total_v=[]
for ch in str:
    if ch in vowels:
        total_v.append(ch)
    else:
        total_al.append(ch)
print("total_alpha->",len(total_al))
print("total_vowels->",len(total_v))
print("str_length_>",len(total_v+total_al))'''

'''#que-22 count digit??
numbers=int(input("enter a numbers:"))
count=0
while numbers>0:
    numbers=numbers//10
    count+=1
print(count)'''

'''#if num=0 user input mai de ??proper work code
numbers=int(input("enter a numbers:"))
if numbers==0:
    count=1
else:
  count=0
  while numbers>0:
    numbers=numbers//10
    count+=1
print(count)'''


'''#Que-23 factorial using recursion??
def fact(n):
    if n==1:
        return n
    else:
        return n*(fact(n-1))
n=int(input("enter a number"))
if n<=0:
    print("facttorial not exist")
else:
    print("factorial of ",n,"is",fact(n))'''

'''#sum of natural numbers using recursion??
def sum_n(n):
    if n==1 & n==0:
        return n
    else:
        return n+(sum_n(n-1))
n=int(input("enter a number"))
if n<0:
    print("NATURAL NUMBER NHI HAI")
else:
    print("sum of",n,"natural number=",sum_n(n))'''



#QUE-24.wap to ask the user to enter three favorite movie and add them into list?
'''movies_list=[]
movie1=input("enter first movie:")
movie2=input("enter second movie:")
movie3=input("enter third movie:")
movies_list.append(movie1)
movies_list.append(movie2)
movies_list.append(movie3)
print(movies_list)'''

'''#range methode
movies=[]
for i in range(3):
    movie=input("enter movies name")
    movies.append(movie)
    print(movies)
    #if print movies in one line 
for j in movies:
    print(j)
    #if print len of movie
print(len(movies))'''


'''# QUE-25.(c,d,a,a,b,d,e) store the value in a list $ sort them?
tup=("c","d","a","a","b","d","e")
print(type(tup))
list=list(tup)
print(list)
list.sort()
print(list)'''

# QUE-26.wap to count the number of student with A grade in the following tuple?
#[c,d,a,a,b,a]
'''grade=["c","d","a","a","b","a"]
print(grade.count("a"))

#QUE-27. question-create a website and login ?
user_name=input("enter user name:")
password=input("enter password")
if(user_name=="dheeraj"and password=="2310"):
    print("login sucessefull")
elif(user_name=="dheeraj" and password!="2310"):
    print("wrong password:")
else:
    print("wrong username:")'''

#Que-28.linear search:{45,34,12,56,78,90,23,54}
'''num=[45,34,12,56,78,90,23,54]
x=78
for i in num:
    if(i==x):
        print("found " i)
        break
    else: print("finding....")'''

'''#also find index num::
num=[45,34,12,56,78,90,23,54]
x=78
idx=0
for val in num:
    if(val==x):
        print( f"{x} found at index => {idx}")  #f-string
        break
    idx+=1'''
'''# Que-29.insert and remove any valuein list?[2,4,5,7,8,9,1]
list=[2,4,5,7,8,9,1]
list.insert(4,0)
list.remove(2)
print(list)'''

#que-30.search for a number x in thise tuple using for loop??
#(1,4,9,16,25,36,49,64,81,100) search x=64
'''tup=(1,4,9,16,25,36,49,64,81,100)
x=9
idx=0
for i in tup:
    if i==x:
       print(idx)
    idx+=1'''
#que-31.search for a number x in thise tuple using while loop??
#(1,4,9,16,25,36,49,64,81,100) search x=64
'''tup=(1,4,9,16,25,36,49,64,81,100)
x=36
i=0
while i<len(list(tup)):
    if tup[i]==x:
       print(i)
    i+=1'''

'''#que-32 wap to find the sum of n numbers using wile loop??
n=int(input("enter a number:"))
sum=0
i=0
while i<=n:
    sum+=i
    i+=1
print(sum)'''

'''#que-33.waf to check prime or not??best method
def prime(n):
    count=0
    for i in range(1,n+1):
        if n%i==0:
            count+=1
    if count==2:
      #return"prime"
      print("prime")
    else:
      print("not prime")
      #return "prime"# aisa karna bhi sahi hai...
prime(1)'''

'''# que-34.find hcf of given number??
def hcf_find(x,y):
    if x<y:
        smallest=x
    else:
        smallest=y
    for i in range(1,smallest+1):
        if(x%i==0) and(y%i==0):
            hcf=i
    return hcf
print(hcf_find(12,30))'''

'''#que-35.illustrate different operation in set like union,intersection,diff,symmetric diff ??
a={1,2,3,6,8,9}
b={3,4,5,6,7,8}
print("union->",a|b)#bar
print("intersection->",a&b)#and
print("diff->",a-b)#hifen
print("symmetric_diff",a^b)#salakam farence'''

'''#que 36.-enter any string and count all words??
str=input("enter string:")
word=str.split()
print(word)
print(len(word))'''

#que 37.-space remove of any string??
'''str=input("enter string:")
res=str.replace(" ","")#aisi str input lo->m y nam e is d heeraj (space ko remove kr dega)
print(res) '''

'''#QUE 38.- remove duplicate element in string??
str=input("enter any str:")
res=" "
for ch in str:
    if ch not in res:
        res+=ch
print(res) '''
'''#que-merge 2 dict?? dict1+dict2 not work..
dict1={"marks":65,"roll":23}
dict2={"marks":30,"roll":22}

merge = {}

for key, value in dict1.items():
    merge.setdefault(key, []).append(value)

for key, value in dict2.items():
    merge.setdefault(key, []).append(value)

print(merge)'''
#que-38.add two list??
'''lst1 = [1,23,4]
lst2 = [1,23,43]
print(lst1 + lst2)'''

'''#using extend()__
lst1 = [1,23,4]
lst2 = [1,23,43]
lst1.extend(lst2)
print(lst1)'''


'''# que-39.que-check string is palindrome or not?
str=input("enter string")
rev=str[::-1]
if str==rev:
    print("palindrome")
else:
    print("not palindrome")'''
'''#if check number is palindrome or not?
num=int(input("enter number:"))
num=str(num)
rev=num[::-1]
if num==rev:
    print("palindrome")
else:
    print("not palindrome")'''

#que 40.-iterate over the dictionary using for loop/
#friend={"rahul":"india","uday":"china","maanu":"dubai"}
'''print(friend)
print(friend.keys())
print(friend.values())'''
#solution--
'''print(friend.items())
for key,val in friend.items():
    print(key,"-",val)'''

#if print only key in line wise??
'''friend={"rahul":"india","uday":"china","maanu":"dubai"}
for key in friend:
    print(key)'''

'''#if print only value in line wise??
friend={"rahul":"india","uday":"china","maanu":"dubai"}
res=friend.values()
print(res)
for i in res:
    print(i)'''
#another method to solve above question??
'''friend={"rahul":"india","uday":"china","maanu":"dubai"}
for i in friend.keys():
    print(i)'''

'''friend={"rahul":"india","uday":"china","maanu":"dubai"}
for i in friend.values():
    print(i)'''
'''#find single key value...
friend={"rahul":"india","uday":"china","maanu":"dubai"}
print(friend["rahul"])# rahul ki value'''

'''#merge dict...wrong method...
dict1={"name":"dheeraj","marks":"92.8","age":"19"}
dict2={"name":"dhee","marks":"94.8","age":"20"}
for i in dict2:
    dict1[i]=dict2[i]

print(dict1)'''

#____enumerate____(ye index or value dono deta hai...)
'''l=["dheeraj",19,"cricket","study"]
for index,value in enumerate(l):
    print(index,value)'''

'''# without enumerate...
l=["dheeraj",19,"cricket","study"]
#print(l[2]) #cricket
for index in range(len(l)):
    val=l[index]#index pr jo value hai 
    print(index,val)'''

#que-41.que-check number in string???
'''str=input("enter a string...")
for ch in str:
    if ch.isdigit():
        print("contain number:")
        break
    else:
        print("No Number:")# if k andar loop lagane se agar hm str mai num na dale
                            # else condition baar bar chalega..
'''     
#correct code..

'''str=input("enter a string...")
for ch in str:
    if ch.isdigit():
        print("contain number:")
        break# yadi if condition true nahi hue to else chalega...
else:
    print("No Number:")'''

'''#QUE-42.MOST FREQUENT CHARACTER... 
str=input("enter the string:")
max_char=" "
max_count=0
for ch in str:
    count=str.count(ch)
    if count>max_count:
        max_count=count
        max_char=ch
print(max_char,"->",max_count)'''

'''#que 43.-check anagram..
#angram-word jismai same letter ho diff ord mai...
str1=input("enter a str1:")
str2=input("enter a str2")
if sorted(str1)==sorted(str2):
    print("Anagram")
else:
    print("Not")'''
'''#que-sort dictionary by value??
dict1={"dhiraj":56,"john":50,"arif":67}
sort_values=sorted(dict1.values())
print(sort_values)'''

'''#que 44.-check the keys alerady present in dict??
dict1={"ayan":56,"abhi":54,"mohit":"50"}
name=input("enter name:")
if name in dict1.keys():
    print("key aleready present")
else:
    print("Not present")'''

'''#que 45.-find duplicate element in tuple??
t=(1,2,3,2,2,4,4)
t=list(t)
res_unique=[]
res_dupli=[]
for i in t:
    if i not in res_unique:
        res_unique.append(i)#ye condition false hoga to elif chalega... 
    elif i not in res_dupli:
        res_dupli.append(i)
     
print(res_unique)
print(res_dupli)'''

'''#que 46.-frequency dictionary??
t=(1,2,2,3,5,4,5)
d={}#empty dict..
for i in t:
    d[i]=t.count(i)#key banya or usmai count dall diya...
print(d)'''

'''# que 47.-word count in a sentence?? not proper work..
#s="thise is is book"
s="thise is is a my my book"
dict1={}
word=s.split()
print(word)
for i in word:
    #print(i)
    dict1[i]=s.count(i)

print(dict1) '''

# right code.
'''s="thise is is a my my book"
dict1={}
word=s.split()
print(word)
for i in word:
    if i not in dict1:
        dict1[i]=1 #dict key mai 1 value chala jayega
    else:
        dict1[i]+=1# yadi i pahle se hi dict1 mai hai to value +1 kr do..

print(dict1)'''

'''#que-48.reverse string without use of slicing?
str1=input("enter string:")
rev=" "
for ch in str1:
    rev=ch+rev

print(rev)'''


'''# QUE-49. dictionary:
info={
    "name": "Dheeraj",
    "course":"B.tech",
    "age":"19",
    "cgpa":"8.7",
}
print(info)
print(type(info))
print(info.keys())
print(info.values())
print(info.items())
print(info["name"])
info["name"]="uday"#change
print(info)
info.update({"city":"khatima"})#es condituon mai {} lagana jaruri hata hai..
print(info)
'''
#Que- 50.student enrolment given a list of tuple with info (name ,subject):
#1.list all unique course
#2.list student enrolled in english 

'''info=[
    ("alice","math"),
    ("bob","science"),
    ("charlie","math"),
    ("bob","math"),
    ("alicce","english"),
    ("charlie","english")
]
unique_course=set() #empty set >( set also given unique value..)
for tup in info:
    unique_course.add(tup[1])
print(unique_course)

for val in info:
    if (val[1]=="english"):
        print(val)
        print(val[0])
'''
'''# Que-51.you are given a list of subject for student. assume one classroom ie required for one subject.how many 
#classroom are needed by all student.
subject=["python","java","c++","python","javasript","java","python","java","c++","c"]
class_no=set()
convert=(set(subject))# set contain only unique value..
for ele in convert:
    class_no.add(ele)
print(class_no)
print("classroom required are=",len(class_no))'''

'''#QUE-52.waf to print the length of a list
heroes=["thor","ironman","captain america","shaktiman"]
def print_len(dhee):
    #print(len(dhee))
    return(len(dhee))
ans=print_len(heroes)   
print(ans)
'''
'''#Que-53.find factorial using fpr loop?
num=int(input("enter any number:"))
if num<0:
    print("nagetive NO.factorial not defind:")
                
if num==0:
    print("factorial of zero is",1)
if num>0:#while bhi use kr sakte hai...
 fact=1
for i in range(1,num+1):
     fact*=i
print(fact)'''

'''#Que-54.waf to print the element 0f a list in a single .(list is the parameter)?
cities=["delhi","gurgoan","noida","pune","banglor"]
def print_list(list):
    for items in list:
        print(items,end=" ")
print_list(cities)'''

# print cities in line by line:
'''for i in cities:
    print(i)'''


'''************#python tricky question*************
#que-1
food="pizza"
food.replace("z","s")
print(food)
#output-pizza  because python ka string immutable hoti hai origianal string ko change nahi
#kiya ja sakta.
#if change-
food=food.replace("z","s")
print(food)'''

'''#que-2 find output...
name="dheeraj"
if name=="uday":
    print("hacker")
elif name:
    print("hardworker")
else:
    print("mannu")'''

'''#que-3 list=[1,2,3,4,5,6,7] find first and last value in given list without 
#using of slicing??
list=[1,2,3,4,5,6,7]
first,*all,last=list
print(first)
print(all)
print(last)'''

'''# QUE 4-remove in string??
s="my name is a dheeraj"
remove=input("enter a remove element")
res=[]
for word in s.split():
    #res.append(word)
    
#print(res)
    
    if word!=remove:
        res.append(word)

print(" ".join(res))'''

'''# Que 5.-WRITE a python program to convert a string to title case without using title()?
s="my name is dheeraj"
l=[]
res=[]
for word in s.split():
    l.append(word)
print(l)
for ele in l:
    res.append(ele[0].upper()+ele[1:].lower())
print(" ".join(res))'''


'''#QUE-6.FIND the lenght of the given string without using len ()??
s="my name is dheeraj"
counter=0
for ch in s:
    counter+=1
print(counter)
#print(len(s))'''

'''#QUE 7.-extract user name from given email??
email="dheeraj@gemai.com"
pos=email.index("@")
#print(pos)
print(email[0:pos])'''

'''#QUE 8.-count the frequency of particular character in provided string??
s="my name is dheeraj kushwaha i am from utter pradesh"
term="e"
count=0
for ch in s:
    if ch==term:
        count+=1
print(count)'''

'''# que-9.REVERSE a specific word in provided string??
s="my name is dheeraj"
target="dheeraj"
#res=s.find(target)//idx dega..
res=[]
for word in s.split():
    if word==target:
        res.append(word[::-1])
    else:
        res.append(word)
print(res)
print(" ".join(res))'''

'''#_________swapcase__________
s="my NAme Is DheeRak"
s1=s.swapcase()
print(s1)'''

'''#QUE 10.-1/1!+2/2!+3/3!+.....
n=int(input("enter the number:"))
res=0
fact=1
for i in range(1,n+1):
    fact=fact*i
    #print(fact)
    res=res+(i/fact) # res mai add karte ja rhai hai...

    print(res,"+" ,end=" ")#loop mai rahega...'''


#_______Recursion______(call itself again and again)

'''def show(n):
    if n==0:
        return
    print(n)
    show(n-1)
show(6)'''

#QUE-1 factorial

'''def fact(num):
    if num==0 or num==1:
        return 1
    else:
        return fact(num-1)*num
print(fact(0))'''


#QUE-2 SUM
'''def sum(num):
    if num==0 :
        return 0
    else:
        return sum(num-1)+num
print(sum(10))'''

#QUE-3 Palindrom
'''def palindrom(text):
    if len(text)<=1:#empty k liye < lagaya kyoki romove karte karte text khali ho jayega or one character to always palin... hota hai
        print("palindrom") #pura text check karne k baad last mai print karega palin...
    else:
        if text[0]==text[-1]:
            palindrom(text[1:-1])#slicing karke first or last wale ko remove karke fir se palindrom ko call kiya kyoki first or last wala equal hota hai palindrome mai 
        else:
            print("Note palindrome")
palindrom("malayalam")
palindrom("madam")
palindrom("python")
palindrom("abba")# sum case k liye hi uper hamne < lagaya tha because ye empty ho jayega slicing k baad
'''

#QUE-4 faboinacci sequence:
'''def fabo(n):
    if n<=1:
        return n
    else:
        return fabo(n-1)+fabo(n-2)
n=int(input("enter a number:"))
if n<=0:
    print("please enter positive num")
else:
    for i in range(n):#sabhi num.. ko loop lagakr call kara raha hu..
        print(fabo(i),end=" ")'''



#*************************************

#separetor;;;
#print("hello",1,2,3,sep="/")

'''#QUE-print all number diviided by 5 in the range of 1 to 50?
#list comprehension---
s=[i for i in range(1,50+1) if i%5==0]
print(s)'''

#QUE- find the languages startwith "p"?
'''#1st method---
languages=["java","javasript","python","sql","c++"]
for i in languages:
    if(i.startswith("p")):
        print(i)'''

'''#2nd method-> list comprehension??

languages=["java","javasript","python","sql","c++","php"]
ans=[i for i in languages if i.startswith("p")]
print(ans)'''

'''# QUE- running sum??
l=[1,2,3,4,5,6]
sum=0
res=[]
for i in l:
    sum+=i
    res.append(sum)
print(res)'''

#QUE-scaler multiplication on vector??
'''l=[1,2,3,4]
s=-2
res=[s*i for i in l]
print(res)'''

'''#QUE- cATisian product of two list??
l1=[1,3,4,5]
l2=[5,6,7,8]
res=[i*j for i in l1 for j in l2]
print(res)'''

'''#____zip()___
l1=[1,2,3,4]
l2=[-1,-2,-3,-4]
#res=list(zip(l1,l2))
#print(res)
list(zip(l1,l2))#list of tuple...
ans=[i+j for i,j in zip(l1,l2)]
print(ans)'''

'''#que-add new item to list after a specified item write a programe
# to add item 7000 after 6000 in the following python list??
list1=[10,20,[300,400,[5000,6000],500],30,40]
print(list1[2][2])
list1[2][2].append(7000)
print(list1)'''

#QUE-check given string is palindrome or not??
#exp -abba,malayalam
'''s="malayalam"
flag=True
for i in range(0,len(s)//2):
    if(s[i]!=s[len(s)-i-1]):
        flage=False
        print("Not palindrome")
if flag==True:
    print("Palindrome")'''

'''#QUE-find union os l1 and l2??
l1=[1,2,3,4,5]
union=[]
l2=[4,5,6,7]
for i in l1:
    if i not in union:
        union.append(i)
for j in l2:
    if j not in union:
        union.append(j)
print(union)'''

#QUE-find common element in two list??
'''l1=[1,2,3,4,5]
l2=[3,2,4,1]
common=[]
for i in l1:
    if i in l2:
        common.append(i) 
print(common)'''

'''#QUE- write a program that confind max number of of each row of matrix??
l=[[1,2,3],[4,5,6],[7,8,9]]
maxi=[]
for i in l:
    #print(max(i))
    maxi.append(max(i))
print(maxi)'''

'''#QUE-CHek is tupple are same or not?
#two tuple would be same if both tuple have same element at same idx.
t1=(1,2,3,0)
t2=(0,1,2,3)
#output-t1 and t2 are not same..
flag=True
res=list(zip(t1,t2))
print(res)
for i,j in res:
    #print(i,j)
    if i==j:
        continue
    else:
        flag=False
        break
if flag==True:
    print("same")
else:
    print("t1 and t2 are not same")'''

'''# QUE-Count no of tuple,list set from a list.
list1=[{"hi","by"},{"gh","bf"},("a","b"),["hi","by"],["m","n"]]
#print(list1[2])
set_count=0
list_count=0
tuple_count=0
for i in list1:
    if type(i)==set:
        set_count+=1
    if type(i)==list:
        list_count+=1
    if type(i)==tuple:
        tuple_count+=1
print("list->",list_count)
print("set->",set_count)
print("tuple->",tuple_count)'''

'''#QUE-select student for many applicant based on required skill??
student=[]
numof_appl=int(input("enter no of applicant:"))
for i in range(numof_appl):#range(2)-> 0 se 1 tk
    print("Enter the detail of",i+1," applicant:")
    name=input("enter name")
    h_edu=input("Enter higher education:")
    p_skill=input("Enter primary skill:")
    yog=int(input("Enter year of graduation:"))
    student.append((name,h_edu,p_skill,yog))#extend bhi use kr sakte hai..
print(student)
print("select student")
req_hedu=input("enter required higher education:")
req_pskill=input("enter req primary skill:")
req_yog=int(input("enter req yog:"))
flag=True
for i in student:
    #print(i)
    if(i[1]==req_hedu and i[2]==req_pskill and i[3]==req_yog):
        flag=False
        print(i)
    if flag==True:
        print("not such candidate")
        break'''

'''#QUE- dictionary comrehension convert km to miles ??
distance={"delhi":1000,"mumbai":2000,"banglor":500}
res={key:value*0.62 for(key,value) in distance.items()}
print(res)# key same rahega value mils mai conver ho jayega...  
#res={key:value for key,value in distance.items()}
#print(res)'''

'''#QUE-write a program to find of common in three list using set??
list1=[1,2,3,4,5]
list2=[45,5,6,4,56]
list3=[5,4,89,34,22]
s1=set(list1)
s2=set(list2)
s3=set(list3)
res1=(s1&s2)#intersection
print(res1&s3)'''

'''#QUE-write a programe to count unique number of vovels using set.include
#uppercse and lower case??
str1="my name is dheeraj .I am from utrakhand "
str1=set(str1)
vowels=set("AEIOUaeiou")
res=str1&vowels# intersection
print(len(res))'''

'''# QUE-write a program to find a string binary or not??
s="010101"
if(len(set(s))==2):
    print("binary")
else:
    print("not binary")

#print(len(s))
#print(len(set(s)))'''

'''#QUE- intersection of two set means we need to take all those element 
#which are common to both of the initial sets and store them into
#anothe set.[only use list comprehension]
set1={15,9,10,7,88,33,90}
set2={15,10,5,4,2,34}
res=[ i for i in set1 if i in set2 ]
print(res)'''

'''#QUE-KEY with maximum unique value
#given a string with given value,extract key whose values has most
#unique value?
text_dict={"capusx":[5,7,9,4,0],"is":[6,7,4,3,3],"best":[9,9,6,5,5 ]}
#required output-campusx
for i in text_dict:
    #print(i) all key dega
    print(text_dict[i])
    print(len(set(text_dict[i])))# unique lenght
max_count=0
max_key=" "   
for i in text_dict:
    if max_count<len(set(text_dict[i])):#value
        max_count=len(set(text_dict[i]))
        max_key=i
print(max_key)'''

'''#QUE-convert a list of tuple into dictionary.
l=[("akash",10),("gbr",12),("dheeru",14),("mayank",14)]
for i ,j in l:
    print(i,"->",j)
dict1={}
for i,j in l:
    dict1[i]=j# key mai value dal diya( key or value baar bar change hota rahta hai )
print(dict1)'''

'''#QUE-sort dictionary key and value??
d={"c":[3],"b":[12,10],"a":[12,6]}
res={}
for i in sorted(d):
    #print(i,end="")# key print hoga..
    res[i]=sorted(d[i])
print(res)'''

#___function__
'''def even_odd(num):
    if num%2==0:
        return "even"
    else:
        return "odd"
#res=even_odd(5)
#print(res)
for i in range(1,11):
    res=even_odd(i)
    print(res,"->",i)'''

'''# if user input string?
def even_odd(num):
    if type(num)==int:
        if num%2==0:
           return "even"
        else:
           return "odd"
    else:
        return "abbe pagal hai kya??"
res=even_odd("hello laude")
print(res)'''

#multiply by function===

'''def multi(num1,num2):
    return num1*num2
res=multi(3,5)
print(res)'''

'''# agr hame bahut se numbero ka multiply karna huaa to kyahm ause parameter
#banate firenge 
#use -> *args
def multi(*args):
    product=1
    for i in args:
        product*=i
    return product
res=multi(2,2,2,2,2)
print(res)'''

'''#QUE-multiply adjasent element (both side) and take sum??
#the original tuple->(1,5,7,8,10)
#resulant tuplle->1*5,5*1+5*7,7*5+7*8,8*7+8*10,10*8
#output-<(5,40,91,136,80)
t=(1,5,7,8,10)#idx=0,1,2,3,4e
res=[]
#print(len(t))#5
n=len(t)#5
#n-1->4
for i in range(n):
    if i==0:
        res.append(t[0]*t[1])#idx 0 k liye
    elif i==n-1:
        res.append(t[i]*t[i-1])#last idx k liye 
    else:
        res.append(t[i]*t[i-1]+t[i]*t[i+1])# bich wali k liye
print(res)'''

























        
        
    












































    





