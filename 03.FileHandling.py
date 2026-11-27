#1
'''f=open("demo.txt","r")
data=f.read(7)
print(data)
f.close()
#2
f=open("demo.txt","r")
line1=f.readline()
print(line1)
f.close()
#3
f=open("demo.txt","r")
lines=f.readlines()
print(lines)
f.close()
#4
f=open("demo.txt","r")
line1=f.readline()
print(line1)
line2=f.readline()
print(line2)
f.close()
#output mai ek line k badd next line(\n) automatic lg jata hai.'''
#5
f=open("demo.txt","r")
data=f.read()
print(data)
line1=f.readline()
print(line1)
line2=f.readline()
print(line2)#line1 and line2 read nhi honge kyoki pahle hi data ko read kr liya gya hai

