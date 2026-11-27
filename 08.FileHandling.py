#QUE-FROM A FILE CONTAINING NUMBER SEPARATED BY COMMA,PRINT THE COUNT OF EVEN NUMBER?
'''with open("sample.txt","r")as f:
    data=f.read()
print(data)
list_num=data.split(",")
print(list_num)
#count even no..
count=0

with open("sample.txt","r")as f:
    data=f.read()
list_num=data.split(",")
for val in list_num:
    if (int(val)%2==0):
     print(val,end=" ") #even num..(end lagane se ek hi line mai print hoga.)
     count+=1
print(count)# count'''

# use of split....>>>>
#---- ye string ko seperate kartya hai or list bna deta hai">>>>>>
#1.split() - use in space
#2.split(",")- use in comma
#3.split("-")-use in hyphen

with open("sample.txt","r")as f:
    data=f.read()
    print(data)#>>>
numbers=[]
dk=data.split(",")
print(dk)#>>>
for i in dk:
    numbers.append(int(i)) # list mai aapend method lagta hai(str ko int mai convert kiya ..)
print(numbers)#>>>>



      