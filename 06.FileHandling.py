#------->>>>> with syntax------->>>>>
'''with open("demo.txt","r") as f:
    data=f.read()
    print(data) # file ko close karni jaruri nahi hoti hai..
    with open("demo.txt","w")as f:
        f.write("new data")
#------->>>>>Deleting file------>>>>
import os
os.remove("demo.txt")'''

