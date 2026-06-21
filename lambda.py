# lambda is an Anonymous function because it dont have a name 

add = lambda a,b,c: a+b+c

full_name = lambda firstName,lastName: firstName +" "+lastName

operation = lambda fun1,fun2,num: fun1(num) -fun2(num) 

print(add(1,2,3))

print(full_name('Shiva','Teja'))

def squre(num):
    res = num * num
    return res


def cube(num):
    res = num * num * num
    return res

print(operation(squre,cube,5)) # here we are passing functions and num value to the lambda 

