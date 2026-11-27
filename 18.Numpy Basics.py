#______Numpy____
# python list vs numpy arrays___
#1.Numpy arrays are faster(optimised in c)
#2.NUmpy store data in contin0us memory location 
#3.use less memory .
#4.Built in mathmetical function 
#5.Suport direct vecterized operation.

#Exp.
'''import numpy as np
arr=np.array([1,2,3,4,5])
print(arr,type(arr))'''

#So why is numpy faster?
#1.Homogeneous data type and contineous memory location.
#2. vector operation & c implimentation.
#3.FAST mathmetical operation..

'''# Comparison python list vs numpy array
import numpy as np
import time
#____Executin performance python list___
size=1000000 #(1m or 10 lakh)
python_list=list(range(size))# list mai convert
#sq_list=[x**2  for x in python_list]
#print(sq_list)
start_t=time.time()
sq_list=[x**2  for x in python_list]#use kiya list comprehension
end_t=time.time()
print(f" python_list Execution time {end_t-start_t} sec")#fstring

#---Execution performance numpy array----
numpy_arr=np.array(python_list)
start=time.time()
sq_arr=numpy_arr**2 #vectorized operation..
end=time.time()
print(f"numpy_arr Execution time {end-start} sec")'''

#--------Function-------
'''import numpy as np
arr1=np.zeros((2,3),dtype="int64") # int mai print hogi sari value float mai nhi.
print(arr1,arr1.shape)
print(type(arr1))

arr2=np.ones((5,2),dtype="int") #row columns
#arr2=np.ones((5))
print(arr2,arr2.shape)
print(type(arr2))

arr3=np.full((3,4),10)#fill_value
print(arr3,arr3.shape)
print(type(arr3))

arr4=np.eye((2),dtype='int64')# identity matrix
print(arr4,arr4.shape)

arr5=np.arange(0,11,2)#strat:stop:step
#arr5=np.arange((12))#same
#arr5=np.arange(0,11)#same
print(arr5,type(arr5),arr5.shape)

arr6=np.random.random((3,4))#0-1 k bich mai random value generate krke dega 3*4 ka matrix
print(arr6)

arr7=np.linspace(1,100,3)#evenly space arange kr dega::
print(arr7,arr7.shape,type(arr7))

arr7=np.random.randint(1,100,24)# 1-100 k bich 24 random number ka array
print(arr7)'''

'''#____Properties______
import numpy as np
arr=np.array([[1,2,3],[4,5,6],[7,8,9]]) #dtype change-dtype="int16"
print(arr)
print(arr.shape)
print(arr.size)
print(arr.dtype)
print(arr.ndim)
#----Typecasting----
float_arr=arr.astype(float) # ya  aise np.float64 bhi kr sakte hai
print(float_arr,float_arr.dtype)'''

#__QUE-1
'''import numpy as np 
arr=np.array([1.2,1.3,1.6,4.6])
print(arr.dtype)
int_arr=arr.astype(np.int64)# keval int bhi kr sakte hai
print(int_arr)
print(int_arr.dtype)'''

#------->>>>>>Operations of numpy array------>>>>>

#1.reshaping
#2.indexing
#3.fancy & boolean indexing
#4.slicing

'''#___Reshaping___(change dimension)
import numpy as np
arr=np.array([[1,2,3],[4,5,6]])
print(arr,arr.dtype,arr.shape,arr.size,arr.ndim)
x=arr.reshape((3,2))
print(x,x.dtype,x.shape,x.size,x.ndim)'''

'''#____flatten____(2d-->1d)
import numpy as np
arr=np.array([[1,2,3],[4,5,6]])
print(arr,arr.dtype,arr.shape,arr.size,arr.ndim)
x=arr.flatten()
print(x,x.dtype,x.shape,x.size,x.ndim)

arr1=np.array([[1,2,3],[4,5,6]])
print(arr1.flatten())'''

#_____INDEXING_____
'''#1D_
import numpy as np
arr=np.array([1,2,3,4,5])
print(arr[0])

#2D_
arr1=np.array([[1,2,3],[4,5,6]])
print(arr1[0])# 0th row print karega
print(arr1[1])#1th row
print(arr1[0][1])# 0th row 1 column ki value=2
#print(arr1[2])row 2 hai hi nahi
print(arr1[1][2]) #otput 6'''

#___3D___
'''import numpy as np
arr_3d=np.array([
    [[1,2],[3,4]],
    [[5,6],[7,8]]
])
print(arr_3d,arr_3d.shape,arr_3d.size,arr_3d.ndim)# mere do 2d array output mai ayenge 1. 0th-2d_arr,2.1st-2d_arr
print(arr_3d[0,1,0])#0th 2d_arr,row=1,col=0 output=3
print(arr_3d[1,0,1])#1st 2d_arr'''

#-------------------
'''import numpy as np
a3=np.arange(27).reshape(3,3,3)#2d k liye-np.arange(3,3)
#print(a3,a3.shape,a3.ndim,a3.size,a3.dtype) #teen 2d array output mai ayega ->0th,1st,2nd
print(a3[1])# 1st 2d_arr
#print(a3[3])#error dega kyoki 0,1,2 hi hai keval
print(a3[2])
#find specific value__
print(a3[2,2,2]) #2nd-2d_arr,2nd_row,2nd_col
print(a3[::2,0,::2])#jump= 0th or 2nd 2d__arr,0th row,jump=0th or 2nd col
print(a3[::2]) # jump=0th or 2nd 2d_arr
print(a3[0,1,:])#0th 2d_arr,1st row,all col
print(a3[1,:,1])# 1st 2d_arr,all_row,1st col
print(a3[2,1:,1:])#2nd 2d_arr,1st row se all row,1st col se all col
print(a3[0,1:,:2]) #0th 2d_arr,1 se all row,starting se  2 tk col(last-1)
print(a3[1,::2,::2])#1 2d_arr,jump=oth or 2nd row,jump=oth col or 2nd col'''


#_____Slicing___
'''import numpy as np
arr=np.array([1,2,3,4,5])
print(arr[1:4])
print(arr[:3])
print(arr[0:5:2])#start:stop:step
# list-copy create(original no change)
# np_arr-view create(original change)'''

'''#exp-list
num=[1,2,3,4,5]
print(num)
sub_list=num[1:4]#slicing
print(sub_list)
sub_list[0]=200
print(sub_list)
print(num)#no change'''

'''# ____1D___
#Exp_np_array
arr=np.array([1,2,3,4,5])
print(arr)
sub_arr=arr[0:3]
print(sub_arr)
sub_arr[2]=20
print(sub_arr)
print(arr)#change'''

'''#____2D____
import numpy as np
arr=np.array(([0,1,2,3],
             [4,5,6,7],
             [8,9,10,11]))

#print(arr,arr.shape,arr.dtype,arr.size,arr.ndim)
print(arr[:,1])#row all,col 1
print(arr[0,:])# row 0,col all
print(arr[0][3]) #output=3
print(arr[1])#row 1
print(arr[1,2])#row 1 col 2,output=6
print(arr[0,:])#row 0 or columns all
print(arr[0,:2]) # row 0 or column starting se 2 tk, output=[0 1],(last-1) 
print(arr[1,1:3]) #row 1 or column 1 se 3 tak,output=[5,6],(last-1)
print(arr[1:,1:3])#row 1 se last tk or column 1 se 3 tk ,(last-1)
print(arr[:2,2:])# row starting se 2 tk,(last-1) or column 2 se last tk
print(arr[::2,::3])# row mai 2 ka jump,column mai 3 ka jump
print(arr[::2,::2])
print(arr[::2,:2])
print(arr[0:2,0:3]) # row 0 se 2 tk (last-1) or column 0 se 3 tk(last-1)
print(arr[::2])#same 
print(arr[::2,:])#same 1 row or last row
print(arr[1,::3])# row 1 and col mai 3 ka jump


#pechida ;;;;
print(arr[::2,1:])#col 1 se last tk
print(arr[::2,1:3])#col 1 se 3 tak(last-1)
print(arr[::2,2:]) #col 2 se last
print(arr[::2,1::2])
print(arr[0:2,1:])'''

# ___revel()vsflatten()______
# revel()->use multiple demension to convert 1-D
# 1.veiw return karta hai
#2. original array change ho jati hai 

# flatten()-> 
#1.copy return karta hai
#2.original array no change

# _____revel____
'''import numpy as np
arr=np.arange(9).reshape(3,3)
print(arr)
new_arr=arr.ravel()
print(new_arr)
new_arr[1]=400
print(new_arr)
print(arr) #change ho gya '''

'''#____flatten____(2d-->1d)
import numpy as np
arr=np.array([[1,2,3],[4,5,6]])
print(arr,arr.dtype,arr.shape,arr.size,arr.ndim)
x=arr.flatten()
print(x,x.dtype,x.shape,x.size,x.ndim)

arr1=np.array([[1,2,3],[4,5,6]])
print(arr1.flatten())'''

#____tranpose()_____
'''import numpy as np
arr=np.arange(6).reshape(3,2)
print(arr)
new_arr=arr.transpose()
print(new_arr)'''

#___fancy indexing_____
'''#1D_____
import numpy as np
arr=np.arange(11,16)
print(arr)
idx=[0,1,3]
print(arr[idx])#same
print(arr[[0,1,3]])# same fancy indexing -use [] bracket'''

'''# 2D__
import numpy as np
arr=np.arange(24).reshape(6,4)
#print(arr)
#print(arr[[0,1,2]])# fancy idexing mai [] bracket lagana padta hai(output mai 0,1,2 row print hoga)
print(arr[:,[0,2,3]]) # row all col 0,2,3
print(arr[:,[2]]) # row all,col only 2
print(arr[[0,1],:])# row 0,1 and col all'''


'''#____Iterating______
# 1d___
import numpy as np
arr=np.array([4,5,7,8,9,0,11])
for i in arr:
    print(i)

#2d___
#np.nditer()-2D OR 3D array pr iterating karne k liye function
arr=np.array([[3,4,5],[5,6,7],[7,8,9]])
#print(arr,arr.shape,arr.ndim)
for i in np.nditer(arr):
    print(i)

#3d___
arr=np.array([
    [[1,2,3],[5,7,9]],
    [[11,12,13],[9,3,1]]

])
print(arr,arr.shape,arr.ndim)
# note work___
#for i in np.nditer(arr):
    #print(arr)
#print(arr.flatten()) # sahi hai mgr loop lagane k liye ek variable mai store karna padega
list=arr.flatten()
for i in list:
    print(i)'''

'''# ___Boolean indexing____(based on condition)
# 1d____
import numpy as np
arr=np.arange(12)
print(arr[arr>5])
print(arr[arr%2==0])
print(arr[arr%2!=0])

#2d___
arr=np.random.randint(1,100,24).reshape(6,4) # 1 se 100 k bich 24 random num ka array..
print(arr)
print(arr[arr>50])
print(arr[arr%2==0])

#QUE-Print all num greater than 40 and also even >>
print(arr[(arr>40) & (arr%2==0)])'''

















