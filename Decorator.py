# here we are going to learn the Decoratios in python 

'''
a decorator is a design pattern that allows you to modify or extend the behavior of a function or class without permanently changing its source code.

Think of it like gift wrapping: the decorator wraps around a function, executes some code before or after the target function runs, and then returns the result.

'''

# first create a function to divide two numbers 
def div(a,b):
    if a<b:
        a,b = b,a
    # we are using the above if condition and swap to make sure graternumbr / small number
    return a/b

# next create a function to substract two numbers 
def div(a,b):
    if a<b:
        a,b = b,a
    # we are using the above if condition and swap to make sure grater number - small number 
    return a-b

''' in the above two functions you can see the if condition is same so we can write the code for it in a separate function and add that beheavior to functions where required '''

# Now creatinng a decorator function 
def greaterFirst(func):     #1# decorator accepts a function as parameter
    def wrap(a,b):          #3# if division(2,4) : here a,b = 2,4 -- this wrap acts like a inner fuction
        if a<b:             #4# 2<4
            a,b = b,a       #5# swaping so now a,b = 4,2
        return func(a,b)    #6# here func is division(4,2) will give the return output as 2.0 (check the division function it is returning the a/b)
    return wrap             #2# here we are referencing the function wrap 

# Now we are using the decorator in functions
@greaterFirst # This is the decoorator 
def division(a,b):
    return a/b

print(division(2,4))        # here we are calling division and this function goes to greaterFirst and that will refer wrap function now wrap function

@greaterFirst
def Substraction(a,b):
    return a-b

print(Substraction(6,9))

# Now will see how to accept more arguments as parameters 
