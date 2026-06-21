# Higher Ordder function means the funcion which accepts a function as parameter 

def squre(num):
    return num*num

def cube(num):
    return num*num*num

def operation(num,operater):
    return operater(num)
'''
here operater will act as function we are passing
if we pass squre then it is squre(num)
if cube then cube(num).
'''
print(squre(5)) #output 25 

print(cube(5)) #output 125

print(operation(5,squre)) # here we are passing a num as 5 and function as squre

'''
in the above you can see we are passign tghe function squre with out brackets 

if  we give brackets then it is not a higher order function because in that case we are passing the result of functin
'''





