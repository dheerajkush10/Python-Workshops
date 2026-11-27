#________PANDAS_________
#What is pandas?
#Ans-pandas is powerful and popular python library desinged for Data Manipulation
#(transforming and structuring data) and Data Analysis.
#____Data manipulation____
#Data manipulation is the process of changing ,organizing ,filtering,and transforming
#data to make it useful for analysis.
#exp..filtering,sorting,adding new col,merzing
#_____Data Analysis____
#Data analysis means studing data to find useful information ,pattern and trends.
#exp..Average,mean,min,max etc.

# __why do we use pandas?
#1.Reading data from csv,exel,and other files
#2.Organizing data-store data in row and col using dataframe
#3.#filtering and sorting data
#4.Handling missing values..

# use platform...
#1.vscode
#2.google colab
#3.jupyter.org
#4.anoconda
#5.replit

# @@@@@@@@@ Dataframe @@@@@@@@@@@@
#Dataframe is a two dimensional data structure in pandas that store data in the form of
#row and columns, similar to exel sheet or database table.
#____Create using dictionary____
'''import pandas as pd
data={
    "name":["dheeraj","uday","maanu"],
    "age":[19,20,18],
    "city":["Ghazipur","Azamghar","Agra"]
}
df=pd.DataFrame(data)
print(df)'''
#important key point....
#1.two dimesional
#2.size-mutable ,(row and column add or delete kr sakte hai)
#3.Heterogeneous-diff-diff data type store kr sakte hai(int,float,string,booleaN)

# _____REMOVE_INDEXES____
'''import pandas as pd
data=({
    "name":["aman","marshal","suraj","abhay","shubham"],
    "department":["HR","IT","IT","HR","IT"],
    "salary":[45000,55000,50000,70000,60000]
})
df=pd.DataFrame(data)
print(df.to_string(index=False))'''


'''# __Creating using list___
import pandas as pd
df=pd.DataFrame([11,12,13],columns=['col_name'])
print(df)
print(type(df))'''

# ____pandas properties____
#1.head()-top row
#2.tail()-last row
#3.shape
#4.columns-kon kon se col hai hanare dataframe mai unke name
#5.rename()-change col name and index name..(use of dict.)
#6.index()
#7.values()
#8.duplicated()-find duplicated row(in boolean form mai)
#9.info()-dataframe ka information deta hai
#10.describe()-Numerical col ka stastical summary deta ahi
#11.set_index()-index change karna
#12.reset_ndex()
#13. sort_values()-numerical or str sort
#14. sort_index()
#15.where()--
#16.unique()-only appli-series
#17.nunique()no of unoque
#18.astype()-datatype chane-(cetegory,float,int etc)
#19.value_counts()-kisi col k unique value ki frequency count.
#20.insert()-specific position pr col add karna
#21,copy()-df ka copy banane k lye use(original df safe rahta hai)

'''import pandas as pd
data={
    "name":["dheeraj","uday","maanu","arif","ayan","mohit"],
    "age":[19,20,18,19,18,17],
    "gender":["male","male","female","6ka","dropadi","telchatai"],
    "cgpa":[8.2,8,7.5,7.9,6.7,6.5],
    "salary":[90000,70000,50000,45000,35000,55000]
}
df=pd.DataFrame(data)
print(df)

#  ___head() 0r tail()
print(df.head(2))# top k do rows, if 5 se jyada col hoga to by default top k 5 col show hoga 
#if 5 se km col hai to quantity dekr top ka dekha ja sakta hai
print(df.tail(2))#bottum k do rows
print(df.shape)
print(df.columns)

#____rename_____(extra facilyty-chane index name with the help of dict..)
print(df.rename(columns={"salary":"month_salary"}))
print(df)#df is not chane parmanetly
print(df.rename(columns={"salary":"month_salary"},inplace=True))
print(df)# inplace=True-(change parmanent)

df.info()
print(df.describe())
print(df.describe(include="all"))
print(df.duplicated())# output boolean form

# ***Important point***
#NOTE-by default describe() sirf numerical col ka summary deta hai(int,float),if you all col summary,so
#you can do-> df.describe(include="all")

#____Concept of large std.vs small std.___(standard deviation)
#Large std__
#exp->[48,49,50,51,52]-mean=50,data mean k pass-pass hai

#small std__
#exp-[10,30,50,70,90]-mean=50,data mean se dur-dur hai'''

# ____duplicated()&drop_dupliicates(____
'''import pandas as pd
data={
    "name":["dheeraj","uday","rahul","aryan","rahul"],
    "age":[17,16,15,19,15]
}
df=pd.DataFrame(data)
print(df)
print(df.duplicated(data))#check duplicated
print(df[df.duplicated()])#print duplicat by help of masking
print(df.duplicated().sum())#print duplicat ka sum
print(df.drop_duplicates())# delete duplicates
'''

# ___ROW & COLUMNS SELECTION______
'''import pandas as pd
data={
    "name":["dheeraj","uday","maanu","arif","ayan","mohit"],
    "age":[19,20,18,19,18,17],
    "gender":["male","male","female","6ka","dropadi","telchatai"],
    "cgpa":[8.2,8,7.5,7.9,6.7,6.5],
    "salary":[90000,70000,50000,45000,35000,55000]
}
df=pd.DataFrame(data)
#print(df[["name"]])#select single col-series(double square bracket imp..)
#print(df[["name","salary"]])#select multi col

# ____use of loc[] & iloc[]_____(select row and columns)
#loc-lable based indexing,syntax-[row,col_name]
#iloc-value based indexing,syntax-[row_n0,col_no]

print(df.loc[1,"name"])#print first row ka name
print(df.loc[:,["name","gender"]])# all row ka name or gender
print(df.iloc[:,[0,2]]) # row all and col 0,2(name or gender)
print(df.iloc[0:2])#(start:stop:step)# keval 0,1 row
print(df.iloc[0:2,0:2])#0-1 tk row and 0-1 tk col
print(df.loc[(df.name=="arif")])#keval arif ka info
print(df.loc[(df.name=="arif")&(df.salary>=45000)])#condition based'''

#NOTE- BITWISE & OR BITWISE ! hamesha boolean value pr lagaya jata hai.

#___filtering____(Masking)
'''import pandas as pd 
data={
    "name":["dheeraj","uday","maanu","arif","ayan","mohit"],
    "age":[19,20,18,19,18,17],
    "gender":["male","male","female","6ka","dropadi","telchatai"],
    "cgpa":[8.2,8,7.5,7.9,6.7,6.5],
    "salary":[90000,70000,50000,45000,35000,55000]
}
df=pd.DataFrame(data)
#print(df[df["age"]>=18])
#print(df[(df["age"]>=18)&(df["salary"]>=50000)])#same
print(df[df["cgpa"]>7])
#print(df[df["name"]!="dheeraj"])#dheeraj ka data nhi
#print(df[df["name"]=="dheeral"])#use loc[]

#____query()_____(same work as a filter)
#print(df.query("age>=18 & salary>=50000"))#same
#print(df.query("cgpa>7"))'''



#____where()____,new facility- other option
'''print(df.where(df["age"]>=18))
print(df.where(df["age"]>=18,other="not eligible)'''

# ___value_counts()____
'''import pandas as pd 
data={
    "name":["dheeraj","mohit","dheeraj","arif","ayan","mohit"],
    "age":[19,20,18,19,18,17],
    "gender":["male","male","female","6ka","dropadi","telchatai"],
    "cgpa":[8.2,8,7.5,7.9,6.7,6.5],
    "salary":[90000,70000,50000,45000,35000,55000]
}
df=pd.DataFrame(data)
print(df["name"].value_counts())'''


#____Adding new column_____
'''import pandas as pd 
data={
    "name":["dheeraj","uday","maanu","arif","ayan","mohit"],
    "age":[19,20,18,19,18,17],
    "gender":["male","male","female","6ka","dropadi","telchatai"],
    "cgpa":[8.2,8,7.5,7.9,6.7,6.5],
    "salary":[90000,70000,50000,45000,35000,55000]
}
df=pd.DataFrame(data)
df["team"]=["CEO","HR","CTO","DA","HOD","HM"]#lenth km nhi hona chahiye
df["bonus"]=df['salary']*0.2 #2o%
print(df)'''

'''#____set_index()_____
import pandas as pd 
data={
    "name":["dheeraj","uday","maanu","arif","ayan","mohit"],
    "age":[19,20,18,19,18,17],
    "gender":["male","male","female","6ka","dropadi","telchatai"],
    "cgpa":[8.2,8,7.5,7.9,6.7,6.5],
    "salary":[90000,70000,50000,45000,35000,55000]
}
df=pd.DataFrame(data)
print(df)
df.set_index("name",inplace=True)# index-0,1,2,3.. ko name se change ker diya parmanently
print(df)
df.reset_index(inplace=True)#inplace lagana jaruri hai
print(df)

#____ reset_index_____
#use-ye wapas col ko pahle jaisa kr deta hai (0,1,2,...)'''

# ____sort_index____
#use-index ko sort karna.applicable on str indexes..

'''import pandas as pd 
data={
    "name":["dheeraj","uday","maanu","arif","ayan","mohit"],
    "age":[19,20,18,19,18,17],
    "gender":["male","male","female","6ka","dropadi","telchatai"],
    "cgpa":[8.2,8,7.5,7.9,6.7,6.5],
    "salary":[90000,70000,50000,45000,35000,55000]
}
df=pd.DataFrame(data)
print(df)
df.set_index("name",inplace=True)# index-0,1,2,3.. ko name se change ker diya parmanently
df.sort_index(ascending=True,inplace=True)#ASCENDING ORD MAI..
print(df)'''


# _____Update value using index name___

'''import pandas as pd 
data={
    "name":["dheeraj","uday","maanu","arif","ayan","mohit"],
    "age":[19,20,18,19,18,17],
    "gender":["male","male","female","6ka","dropadi","telchatai"],
    "cgpa":[8.2,8,7.5,7.9,6.7,6.5],
    "salary":[90000,70000,50000,45000,35000,55000]
}
df=pd.DataFrame(data)
#print(df)
#df.loc[0,"salary"]=95000#same 0 row ka salary
#print(df)
df.set_index("name",inplace=True)#same index ko name mai set ker diya
df.loc["dheeraj","salary"]=95000 # row dheeraj,col salary
print(df)'''

#___drop()_____row or column ko delete krna.
#syntax-df.drop(labels,axis)
#axis=0->row delete
#axis=1-> column delete
'''import pandas as pd 
data={
    "name":["dheeraj","uday","maanu","arif","ayan","mohit"], 
    "age":[19,20,18,19,18,17],
    "gender":["male","male","female","6ka","dropadi","telchatai"],
    "cgpa":[8.2,8,7.5,7.9,6.7,6.5],
    "salary":[90000,70000,50000,45000,35000,55000]
}
df=pd.DataFrame(data)
print(df)
x=df.drop(1)#row 1 delete
print(x)
y=df.drop("age",axis=1)#age col delete(inplace=True karne se parmanently delete ho jayega)
print(y)
#___multiple row and col delete___
x=df.drop([0,2])#row delete (by default axis=0)
print(x)
y=df.drop(["name","cgpa"],axis=1)#col delete(inplace=True karne se parmanently delete)
print(y)'''

#_______sort_values()________(column k base pr ascending ord ya descending ord mai sort )
#syntax-df.sort_values(by="col_name")
#inplace=True se parmanently changes ho jayega
#NOTE-1.YE str pr bhi applicable hai
#2.sort values karne pr nan value sabse last mai chali jati hai.
'''import pandas as pd 
data={
    "name":["dheeraj","uday","maanu","arif","ayan","mohit"],
    "age":[19,20,18,19,18,17],
    "gender":["male","male","female","6ka","dropadi","telchatai"],
    "cgpa":[8.2,8,7.5,7.9,6.7,6.5],
    "salary":[90000,70000,50000,45000,35000,55000]
}
df=pd.DataFrame(data)
#print(df)
#ascending ord_(by default ascending=True)
x=df.sort_values(by="salary")#single col;
print(x)
y=df.sort_values(by=["age","salary"])#[] aksar ye multiple k liye lagaya jata hai
print(y)#age sort karne k badd jo age same hai unko salary k base pr sort kr dega
z=df.sort_values(by="name")
print(z)

#descending ord__(ascending=False)
a=df.sort_values(by="salary",ascending=False)#bada se chhota
print(a)
b=df.sort_values(by="cgpa",ascending=False)
print(b)
c=df.sort_values(by=["age","salary"],ascending=[True,False])
print(c)'''

# @@@@____Seaborn available datadet___@@@@
'''import seaborn as sns
#print(sns.get_dataset_names())
dataset=sns.get_dataset_names()
print(dataset)

# output show in one line
for i in dataset:
    print(i)
#load dataset__
df=sns.load_dataset("tips")
print(df.head())# 5 row show hoga keval
#go forward i work in like thise dataset'''

# ____Handling missing value____(Nan-Not a number)
#1.isnull()-missing value check karna (dataframe+series)
#2.dropna()-missing value remove karna-jis row mai missing value hogi o row delete ho jayegi
#3.fillna()
'''import pandas as pd
import numpy as np
data={
    "name":["motu","patlu",np.nan,"dr.ghasita"],
    "age":[37,36,np.nan,39],
    "point":[5,8,np.nan,7,],
    "habit":["samoah","news_paper",np.nan,np.nan]#janha true aayega nan hoga
}
df=pd.DataFrame(data)
#print(df)
print(df.isnull())
print(df.isnull().sum())#gives how much null value in any columns
print(df.dropna())#row delet jismai null value tha
#print(df.dropna(inplace=True))#parmanently change
print(df.dropna(how="all"))#sirf vahi row delete hogi jis row mai saare value nan hoga.
print(df.fillna(0))#null value 0 se fill ho jayegi all place pr--

#_alag-alag fill__
df["age"]=df["age"].fillna(0)
df["habit"]=df["habit"].fillna("D")#inplace=True ,parma...
print(df)
#----EK Hi col ki alag alag missing value ko alag alag value se fill karna...
df.loc[2,"habit"]="gun_fire"#(row ,col)
df.loc[3,"habit"]="dr"
print(df)

#___multiple col fill karna with diffrent values___
#exp...
print(df)
df=df.fillna({
    "age":99,
    "point":10,
    "habit":"d"#problem dono place pr d
})
print(df)

#exp1
df.loc[2,"age"]=100#(row,col)
df.loc[2,"name"]="chingam sir"
df.loc[2,"point"]=10
df["habit"]=df["habit"].fillna({
    2:"gun_fire",#row-key,value
    3:"dr"
})
print(df)'''

#___insert()____
#use-specific position pr col add karna
#syntax-df.insert(position,"col_name",values)
import pandas as pd
df=pd.DataFrame({
    "name":["monu","karan","pullu","marshal"],
    "age":[17,22,16,26]
})
print(df)
#df.insert(1,"salary",[10,50,10,500])
#print(df)#add ho gya 

#if col ka datatype str ho tb???
'''df.insert(1,"fav_movie",["kfg","puspa","dna","avengers"])
print(df)'''

#_____copy()____
df1=df.copy()
print(df1)





#____Nan banana_____
'''import pandas as pd
import numpy as np
data={
    "name":["motu","patlu","chingam sr","dr.ghasita"],
    "age":[37,36,31,39],
    "point":[5,8,10,7],
    "habit":["samoah","news_paper","gun_fir","dr"]
}
df=pd.DataFrame(data)
df.loc[1,"age"]=np.nan#patlu ka age nan ho gya
print(df)


#____null in series _____(single col=series)

import pandas as pd
import numpy as np
data={
    "name":["motu","patlu",np.nan,"dr.ghasita"],
    "age":[37,36,np.nan,39],
    "point":[5,8,np.nan,7,],
    "habit":["samoah","news_paper",np.nan,np.nan]#janha true aayega nan hoga
}
df=pd.DataFrame(data)
print(df)
x=df["name"].dropna()#name col ka nan remove ho jayega
print(x)
y=df["name"].fillna("unknown")
print(y)'''

'''#____interpolate()____
#means-fill missing value see the nearest of the data.
#common method-linear,nearest,polynomial
import pandas as pd
import numpy as np
data=({
    "time":[1,2,3,4,5],
    "value":[10,np.nan,30,np.nan,50]

})
df=pd.DataFrame(data)
df["value"]=df["value"].interpolate(method="linear")
print(df)'''


# @@@@@@@@@@@@ Aggregation & Groupby @@@@@@@@@@@
#Aggregation-combining multiple values and find statical summary is called agg.
#1.sum()-total
#2.mean()-average
#3.max()-maximum
#4.min()-minimum
#5.count()-number of value
#6.median()-middle_value
#7.std()
#8.var()

#groupby()-groupby is used to split data into groups based on one or more col and then apply agg. function.
#hindi_version-:same name k data ka group 
#QUE-
'''import pandas as pd
data=({
    "name":["aman","marshal","suraj","abhay","shubham"],
    "department":["HR","IT","IT","HR","IT"],
    "salary":[45000,55000,50000,70000,60000]
})
df=pd.DataFrame(data)
print(df)
print(df.groupby("department")["salary"].sum())#first-make group of department then apply agg.fun
#que-find number of employee in every department?
print(df.groupby("department")["name"].count())
#NOTE-Output mai "Name" alag se print hota hai ye hamara column ka name hota hai jispr agg.fun apply hota hai and dtype bhi print hota hai uska
#remove- .to_frame() ka use kare
print(df.groupby("department")["name"].count().to_frame())'''

'''#___convert csv to excel_____
#important-dowload first pip install openpyxl
import pandas as pd
#IMPORT_____(IMPORT csv file)
df=pd.read_csv("movies_metadata.csv")#file name
#EXPORT___(export means-data ko kisi file mai save karna..)
df.to_excel("movies_metadata.xlsx")#index=False karne se excel file mai index save nhi hoga..
#succesfully ho jayega----'''








































