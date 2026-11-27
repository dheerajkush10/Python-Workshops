#1
'''f=open("demo.txt","r+")# read+overwrite(pointer start mai rahega)
f.write("dk")
f.close()
#2
f=open("demo.txt","r+")
f.write("my")
print(f.read()) #both read and overwrite
f.close()
#3
f=open("demo.txt","w+")#both read and write 
#f.write("dk")
print(f.read())# truncate(khali)
f.close()'''
#4
f=open("demo.txt","w+")
print(f.read()) #truncate
f.write("lkj")#overwrite
f.close()
#5
f=open("demo.txt","a+")
print(f.read())#truncate
f.write("ukj")#append(naya data end mai add ho jata hai )
f.close() 