# def add(num1,num2): # here nukm1 and num2 are two arguments 
#     sum = num1 + num2
#     return sum

#add(1,2) # we are calling the add function by passing two arguments 
#we should certainly pass the required arguments to avoid the errors 

#---------------------------------------------------------------------------

#default arguments method
# def add(num1 =0,num2=0): #here we are giving the default arg values 
#     sum = num1 + num2    #while calling the function if we dont provide values it take both as 0
#     return sum           #if we provide one value then it consider other as zero(in this case)

# add() #it will give the output as 0 because we are not providing the values 
# add(1)#it will give the output as 1 because it will take aother number as 0 so 1+0=1
# add(1,2)#it will give the output as 3 because it will take the both given values 1+2=3
# add(1,2,3)#it will throw an error because it only anticipates 2 args but we are giving 3 

#limitation to the "method default arguments"
#    -   -   -   -   -   -   -   -  -   -   -
# we can only provide specified arguments and we cannot provide more args then that 

#------------------------------------------------------------------------------------

#variable length arguments method   
# def add(num1,*num2): #here you can see we are using a * as prefix to the num2 so it act as tuple
#     #add(1,2,3,4,5) calling this function like this
#     print(num1) #it will print as 1 because first value goes to num1
#     print(num2) #it will print as (2,3,4,5) because the rest values will goes to num2 as tuple 
#     #if we want to sum all the numbers then we have to run the loop
#     sum = num1
#     for i in num2:
#         sum += i
#     return sum # out put 15

# print(add(1,2,3,4,5)) #now we are calling the function with more args

#limition we cannot provide the keyword args in it 

#---------------------------------------------------------------------------------------

#KeyWordLengthArguments AKA "kwlargs"

#example one

# def customer(name,age):
#     print("name: ",name)
#     print("age: ",age)

# #calling the above function
# customer("shiva",28) 
# '''it will print as 
#     name:  shiva
#     age:  28'''
# #calling the above function again 
# customer(30,"shiva") # here you can see we are first giving the age lets see how it prints
# '''name:  30
#     age:  shiva'''
#so it took age as name and name as age 
#to avoid this we use kwlargs
def customer_kwlargs(name,**kwlargs):#here the two stars will make the rest of the data to a dictonary
    #print("name: ",name)
    #print(kwlargs)
    list = [f"name: {name}"]
    for k,v in kwlargs.items():
        list.append(f"{k} :{v}")
    return list

#calling the above function
#customer_kwlargs(age = 30,name="shiva") 
'''
it will print like
name:  shiva
{'age': 30}
'''
# now will pass more args and will see
#customer_kwlargs(name="shiva",age=28,loc="kadapa",selected=True)
'''
out put
name:  shiva
{'age': 28, 'loc': 'kadapa', 'selected': True}
'''
for i in customer_kwlargs(name="shiva",age=28,loc="kadapa",selected=True):
    print(i)

#output
'''
name: shiva
age :28
loc :kadapa
selected :True

--because in the function we used the forloop and created the list and it will return a clear list not dictionary
'''                                                                                              

