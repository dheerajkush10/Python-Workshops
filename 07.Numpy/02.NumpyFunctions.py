# _______ Mathmatical Operation in numpy _______
#1d____
'''import numpy as np
#arr=np.random.randint(50,60,5)
arr=np.array([10,20,30,40,50])
arr2=np.array([50,60,70,80,90])
print(arr)
print(np.sum(arr))
print(np.mean(arr))
print(np.min(arr))
print(np.max(arr))
print(np.std(arr))#standard deviation
print(np.var(arr))# variance
print(np.prod(arr))# multiply
print(np.median(arr))# bich ka
print(np.dot(arr,arr2))# dot product'''

#NOTE- axis=0->column wise
#axis=1->row wise

'''#2d____
# _____SUM_____
import numpy as np
arr=np.array([[1,2,3],[4,5,6]])
print(np.sum(arr))# all ko add kr dega
print(np.sum(arr,axis=0))#column wise add
print(np.sum(arr,axis=1))#row wise add(sum)'''

#_____MEAN______(average)
'''import numpy as np
arr=np.array([[1,2,3],[4,5,6]])
print(np.mean(arr))# all ka mean
print(np.mean(arr,axis=0))#column wise mean
print(np.mean(arr,axis=1))#row wise mean'''

#____MIN____
'''import numpy as np
arr=np.array([[1,2,3],[4,5,6]])
print(np.min(arr))# all se min
print(np.min(arr,axis=0))#column wise min
print(np.min(arr,axis=1))#row wise min'''

'''#_____MAX____
import numpy as np
arr=np.array([[1,2,3],[4,5,6]])
print(np.max(arr))# all mai se max
print(np.max(arr,axis=0))#column wise max
print(np.max(arr,axis=1))#row wise max'''

'''#___PRODUCT____
import numpy as np
arr=np.array([[1,2,3],[4,5,6]])
print(np.prod(arr))# all ka prod
print(np.prod(arr,axis=0))#column wise prod
print(np.prod(arr,axis=1))#row wise prod'''

#@@@@@____Sorting_____@@@@
#1d___
'''import numpy as np
arr=np.random.randint(10,20,7)#10-20 k bich 7 random num (unsorted)
print(arr)
print("sorted num->",np.sort(arr))

# desending order___# descending order mai sort krne k liye pahle use sort karo fir use reverse kar do
import numpy as np
arr1=np.array([7,8,5,9,4,3,1])
desc=np.sort(arr1)[::-1]
print(desc)'''
#2d____
'''import numpy as np
# ascending order___
arr_2d=np.array([[11,34,67],[79,45,32],[55,14,7]])
#print(arr_2d)
print(np.sort(arr_2d))# by defualt row wise sorting
print(np.sort(arr_2d,axis=0)) #col wise sorting
print(np.sort(arr_2d,axis=1))# row wise sorting

# descending order__
desc=np.sort(arr_2d)[:,::-1]#same
desc=np.sort(arr_2d,axis=1)[:,::-1]#same
print(desc)'''

#@@@@@@@_______NUMPY METHOD____@@@@@
#insert()- kisi position pr new value insert karna
#syntax-insert(arr,idx,value)
#NOTE-axis=0-> row wise insert
#axis=1->column wise insert
'''# 1d___
import numpy as np
arr=np.array([10,20,30,40,50,60])
new_arr=np.insert(arr,1,100)
print(new_arr)'''

'''#2d_____
import numpy as np
arr_2d=np.array([[10,20,23],[30,56,67]])
print(arr_2d)
new_arr=np.insert(arr_2d,1,[4,5,6])# axis=none,1d  ki tarah insert karta hai
#new_2d=np.insert(arr_2d,1,[4,5,6],axis=1)# axis=1,column wise insert ,hamare aar_2d mai keval 2 row hai or hm col mai 3 value insert kr rahe esliye error aa rha haiprint(new_2d)
new_2d=np.insert(arr_2d,1,[4,5],axis=1)#axis=1, col wise insert kr dega
newarr_2d=np.insert(arr_2d,1,[4,5,6],axis=0)# hamare arr_2d mai 3 col hai esliye row wise insert karne k liye 3 value chahiye hoga
x_arr=np.insert(arr_2d,3,[4,5],axis=1)#col=0,1,2 hai lekin col 3 pr bhi insert kra sakte hai (idx=4 karne pr error)
y_arr=np.insert(arr_2d,2,[4,5,6],axis=0)#row=0,1 hai lekin row 2 pr bhi insert kra sakte hai

print(new_arr)
print(new_2d)
print(newarr_2d)
print(x_arr)
print(y_arr)'''

# @2@____append___@2@(value add karna end mai)
'''#1d____
import numpy as np
arr=np.array([1,3,5,7])
new_arr=np.append(arr,[45,34,9.2])
print(new_arr)'''

#2d____
'''import numpy as np
arr_2d=np.arange(6).reshape(2,3) #row=2,col=3
print(arr_2d)
new_arr=np.append(arr_2d,[9,8,7])#axis=none 1d ki tarah append kr dega
#new_2d=np.append(arr_2d,[9,8,7],axis=0)#error dega
new_2d=np.append(arr_2d,[[9,8,7]],axis=0)# row wise->1*3 ka array append hoga(ye error nhi dega)
#new_app=np.append(arr_2d,[9,8],axis=1)$ error dega 
new_app=np.append(arr_2d,[[9],[8]],axis=1)# col wise-> row 0 mai 1*1 ka 9 or row 1 mai 1*1 ka 8
print(new_arr)
print(new_2d)
print(new_app)'''

#@@@@_Concatenate_@@@@@( merge one or more than one array )
#1d_____
'''import numpy as np
arr1=np.array([1,2,3,4])
arr2=np.array([5,6,7,8])
#print(arr1+arr2)
new_arr=np.concatenate((arr1,arr2)) # double parenthises laga na jaruri hai nhi to error ayega
print(new_arr)'''

#2d____
'''#NOTE-
#axis=0->row wise
#axis=1->column wise
import numpy as np
arr1=np.array([[5,6,7],[8,9,10]])
arr2=np.array([[11,12,13],[14,15,16]])
#new_arr=np.concatenate(arr1,arr2,axis=0)# error dega
new_arr=np.concatenate((arr1,arr2),axis=0)# row wise merge
new_2d=np.concatenate((arr1,arr2),axis=1)#col wise merge
print(new_arr)
print(new_2d)'''

# ______delete____
#1d___
'''import numpy as np
arr=np.array([23,56,78,90,87,45])
new_arr1=np.delete(arr,1)#single idx delete
new_arr=np.delete(arr,[0,2])#multiple idx delete
print(new_arr)
print(new_arr1)'''

#2d___
'''#syntax-np.delete(arr,idx,axis)
import numpy as np
arr_2d=np.array([[2,3,4],[6,8,9]])# 2 row and 3 col
new_arr1=np.delete(arr_2d,0,axis=0)# row wise(0th row delete) 1st row bhi delete kr sakte ho
new_arr2=np.delete(arr_2d,0,axis=1)#col wise(0th col delete)
print(new_arr1)
print(new_arr2)'''

#_same work as an merge ki trah_______________________________________________
#vstack()____ vertically stack
#hstack()_____horizontally stack

'''#1d____
import numpy as np
arr1=np.array([1,2,3,4])
arr2=np.array([5,6,7,8])
arr3=np.array([3,4,5,0])
#stack_arr=np.vstack((arr1,arr2,arr3))
#print(stack_arr)#same(double parenthises jaruri hai)
print(np.vstack((arr1,arr2,arr3)))#same
print(np.hstack((arr1,arr2,arr3)))# 1d bna dega '''

#2d____
'''import numpy as np
arr_2d=np.array([[5,6,7],[8,9,10]])
arr1_2d=arr2=np.array([[11,12,13],[14,15,16]])
print(np.vstack((arr_2d,arr1_2d)))# attension on double perenthises
print(np.hstack((arr_2d,arr1_2d)))# attension on double perenthises'''

# split()---->>
# vsplit()----->
# hsplit()------>

#split()____
# 1d__
'''import numpy as np
arr=np.array([1,2,3,4,5,6]) #1d
#new_arr=np.split(arr,2)# 2 array create karna
new_arr=np.split(arr,3)# 3 array create karna(arr,4 error dega kyoki element utne hai hi nhi)
print(new_arr)'''

 #2d___
#exp 1___
'''arr_2d=np.array([[1,3,5],[2,4,6]])
print(arr_2d,arr_2d.ndim)
new_arr=np.split(arr_2d,2)# 2 array create karega 1d ka 
print(new_arr)'''

#exp_2
'''arr_2d=np.array([[1,2,3],[4,5,6],[7,8,9],[1,1,0]])
print(arr_2d)
new_arr=np.split(arr_2d,2)#2 array create karna hai
print(new_arr)'''

#hsplit()____(horizontaly split)
'''arr_2d=np.array([[1,3,5,7],[2,4,6,8]])
print(arr_2d,arr_2d.ndim)
new_arr=np.hsplit(arr_2d,2)# 2 array create karega 2d ka 
print(new_arr)'''

# _____Brodcasting_____
'''#sample----
#without  broadcasting___
prices=[100,90,70,80]
discount=10
final_prices=[]
for p in prices:
  fin_prices=p-(p*discount/100)
  final_prices.append(fin_prices)
print(final_prices)

#with broadcasting__
import numpy as np
prices=np.array([100,90,70,80])
discount=10
final_pricce=prices-(prices*discount/100)
print(final_prices)'''

# _____Scalar broadcasting____
'''import numpy as np
arr=np.array([1,2,3,4,5])
print(arr+5)'''

#___braodcasting rule_____
#!. make the two array have the same number of dimension ,if the number of dimension 
# dimension of the two array are different add new dimension with size one(1)to the 
# head of the array with the smaller dimension.
#2.make each dimension of the two array the same size.if the size of each dimension
#of the two array do not match,dimension with size one(1) are stretched to the size 
#of other array.
#3.if there is a dimension whose size is not 1 in either of the two arrays,it cannot
#broadcasted and error raised.
#exp 1.-(3,3)(3,)->add of head 1 (1,3)->stretched(3,3) broadcasted
#       2d   1d    2d    
#2.(4,3),(3,)->add of head 1 (1,3)->stretched(4,3) broadcasted

#3.(1,3),(3,1)->stretched(3,3),(3,3) broadcasted
#    2d    2d 

#4.(3,4),(3,)->add of head 1 (1,3)->stretched(3,3) note broadcasting
#    2d   1d                   2d

#5.(1,3),(4,1)->stretched(4,3),(4,3) broadcasted keval one ko stretched karna hai
#     2d  2d

#6.(3,4)(4,3) note broadcating because 1 nhi hai stretched kise kare

#7.(4,4),(2,2) note broadcasting--

#code___@@@@@
#1.
'''import numpy as np
a=np.arange(12).reshape(4,3)
b=np.arange(3)#1d
#print(b)
print(a+b)'''#broadcasted
#2--
'''a=np.array([[10,20,30],#2d (2,3)
           [40,50,60]])
b=np.array([1,2,3]) #1d (1,3)
print(a+b)'''#broadcasted
#3.
'''a=np.array([1,2,3,4]) #(1,4)
b=np.array([1,2,3,4])#(1,4)
print(a+b)#broadcasted'''

#4.
'''a=np.arange(3)#(1,3)
print(a)
b=np.arange(3).reshape(3,1)
print(b)
print(a+b)#broadcasted''' 

#5.
'''a=np.arange(3).reshape(1,3)
b=np.arange(4).reshape(4,1)
print(b)
print(a+b)#broadcasted'''

#6.
'''a=np.arange(12).reshape(3,4)
b=np.arange(12).reshape(4,3)
print(a+b) #note broadcasted'''

#7.
'''a=np.arange(4).reshape(2,2)
b=np.arange(16).reshape(4,4)
print(a+b) #note broadcasted'''

# ___mishmatch dimension___
#8.
'''a=np.array([[1,2,3],[4,5,6]])
b=np.array([1,2])
print(a+b)'''

# ....Array capability....
#means- do array ki shape aisi ho ki unpr mathmetical operation kiya ja sake
#exp..
import numpy as np
a=np.array([1,2,3,4])
b=np.array([1,2,3])
print(a.shape==b.shape)#output false'''



#********************************
# .....___Handling Missing Element___......
#np.isnan()-missing value check
#np.nan_to_num()-missing value fill karna
#np.isinf()-->>> 1.posinf() 2.neginf()-fill karne k liye

#____np.isnan___*****______np.nan_to_num()_____
'''import numpy as np
arr=np.array([1,2,np.nan,4,np.nan,6])
print(np.isnan(arr)) #check misiing value
cleaned_arr=np.nan_to_num(arr,nan=23)
print(cleaned_arr)'''

#____np.isinf()_____(infinity)
'''import numpy as np
arr=np.array([1,2,np.inf,4,-np.inf,6])
print(np.isinf(arr)) #check misiing value
cleaned_arr=np.nan_to_num(arr,posinf=100,neginf=200)
print(cleaned_arr)'''

#-------------------------------------------------------------

#____where()_____(condition k bases pr element ko find karna )
'''import numpy as np
arr=np.array([10,20,30,40,50])
print(np.where(arr>30))#30 se bda element ka index print kar dega

# ....value replace,based on condition...
#syntax-(condition,true,false)
print(np.where(arr>30,1,0))# 30 se bda hai to 1,nhi to 0'''

#....comsum()......(comulative sum)- running sum nikalta hai
'''import numpy as np
#1d_____
arr=np.array([10,20,30,40,50])
print(np.cumsum(arr))'''

#2d__
'''arr_2d=np.array([[10,20,30],
           [40,50,60]])

print(np.cumsum(arr_2d))#1d cumsum,by default
print(np.cumsum(arr_2d,axis=0))#col wise 
print(np.cumsum(arr_2d,axis=1))#row wise'''

#____cumprod()___
'''import numpy as np
arr=np.array([10,20,30,40,50])
print(np.cumprod(arr))

#2d__
arr_2d=np.array([[10,20,30],
           [40,50,60]])

print(np.cumprod(arr_2d))#1d cumsum,by default
print(np.cumprod(arr_2d,axis=0))#col wise 
print(np.cumprod(arr_2d,axis=1))#row wise'''


# ____save()____
'''#use-numpy array ko file mai save krne k liye kiya jata hai
# ye array ko .npy mai save karta hai

arr=np.array([1,2,3,4,5])
np.save("data.npy",arr)

#___ load()______
#use-save ki hui .npy file ko vaps load karne k liye kiya jata 
arr=np.load("data.npy")
print(arr)
'''

'''#___unique()____(we get unique value)
import numpy as np
arr=np.array([1,1,3,3,6,7,9,9,4,2,5,2])
#print(np.unique(arr))# ye bhi sahi hai
uni=np.unique(arr)
print(uni)

#___argmax()___(max value ka index no deta hai)
#print(np.argmax(arr)) ye bhi sahi tha
print(np.argmax(uni))

#.....argmin()...(min value ka index no dega )
print(np.argmin(uni))
'''

# ____Percentile()_____(number of value below'x'/ total value)*100
#P=(n/N)*100
#NOTE-main percentile (25,50,75 or 100 )
# 50 percentile median hota hai

'''import numpy as np
arr=np.array([10,20,30,40,50,60])
result=np.percentile(arr,10)#25,75,100 krke dekh sakte ho
print(result)'''


# ___isin()___(check karta hai ki ek array ka element dusray array mai hai ki nahi)
'''import numpy as np
#exp1_
arr1=([1,2,3,4,5])
arr2=([1,2,3,4,6])
print(np.isin(arr1,arr2))

arr1=([1,2,3,4,5])
print(np.isin(arr1,5))#check arr1 mai 5
print(np.isin(arr1,[2,3]))#check arr1 mai list[2,3]
#exp_2
arr1=np.array([1,2,3,4,5])
arr2=np.array([2,4,6])
print(np.isin(arr1,arr2))
# maching values print-*---
print(arr1[np.isin(arr1,arr2)])# thise is called ****masking****
'''

#____flip()___(reverse ord)
'''#1d__
import numpy as np
arr=np.array([1,2,3,4,5])
print(np.flip(arr))
#2d___
arr_2d=np.array([[10,20,30],
           [40,50,60],
           [70,80,90]])
print(np.flip(arr_2d,axis=0))#col wise

print(np.flip(arr_2d,axis=1))# row wise'''

# ___put()___(put new element at specific indexes)
#Syntax-np.put(arr,idx,new_val)
#1d___
'''import numpy as np
arr=np.array([1,2,3,4,5])
np.put(arr,0,50)#single
print(arr)
#multiple__
arr=np.array([1,2,3,4,5])
np.put(arr,[0,2],[23,10])
print(arr)'''

#2d____
'''#NOTE-put()pahle 2d array ko 1d mai convert karta hai fir index ko new value se replace krta hai
import numpy as np
arr_2d=np.array([[1,2,3],#convert 1d -1 2 3 6 5 4
                [6,5,4]])        #idx-0 1 2 3 4 5
np.put(arr_2d,[0,3],[100,200])
print(arr_2d)'''

#_____clip()_____
#use-value ko min_limit or max_limit k range mai rakne k liye
'''#syntax-np.clip(arr,min_limit,max_limit)
import numpy as np
arr=np.array([5,10,15,20,25,40,50]) #5-10 bn gya,40-25 bn gya,50-40 bn gya 
new_arr=np.clip(arr,10,25)
print(new_arr)'''




# ____@@@Set function@@@___
'''#union1d()->all
#intersect1d()->comon
#setdiff1d()
#setxor1d()#sabse alag value(jo ek array mai hai mgr dusare mai nhi)
import numpy as np
n=np.array([1,2,3,4,5])
m=np.array([3,4,5,6,7])
print(np.union1d(n,m))
print(np.intersect1d(n,m))
print(np.setdiff1d(n,m))
print(np.setxor1d(n,m))'''

#====____PLOTING GRAPHS____====
#1.x=y
import numpy as np
import matplotlib.pyplot as plt
x=np.linspace(-10,10,100)#equal point create 
#print(x)
y=x
plt.plot(x,y)
plt.show()

#2.y=x^2
x=np.linspace(-10,10,100)#equal point create 
y=x**2 #(parabola)
plt.plot(x,y)
plt.show()

#3.y=sin(x)
x=np.linspace(-10,10,100)# (start,stop,num) equal point create 
y=np.sin(x) #(parabola)
plt.plot(x,y)
plt.show()

#4.x=xlog(x)
x=np.linspace(-10,10,100)
y=x*np.log(x)
plt.plot(x,y)
plt.show()

# COMPLETE NUMPY 









           










