'''#Que-create a new file "practice.txt" using python .add the following data in it:
with open("practice.txt","w")as f:
    f.write("Hi everyone\nwe are learning file I/O\nusing python.\nI like programing in java")
#Que-wap that replace accurences of"java" with "python"in above file:
with open("practice.txt","r")as f:
    data=f.read()
    #print(data)
new_data=data.replace("java","python") #string method
print(new_data)
   
with open("practice.txt","w")as f:
    f.write(new_data)'''
#Que-search if the word "learning" exist in the file or not.
'''word="learn"
with open("practice.txt","r") as f:
    data=f.read()
words=data.split()# ye nhi karte to learn dalne pr bhi found output mai aata ..
if word in words:
   print("found")
else:
    print("not found")'''
#QUE-WITH THE HELP OF FUNCTION?
def search_word(word):
#def search_word()    
    #word="learning"
    with open("practice.txt","r")as f:
        data=f.read()
    words=data.split()
    if word in words: 
        print("found")
    else:
        print("not found")
search_word("pytho")  # call        
#search_word()

