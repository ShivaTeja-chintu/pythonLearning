#here we are going to learn factorial 

def facttorial(num):
    fact = 1
    for i in range(1,num+1):
        fact = fact * i
    return fact

print(facttorial(12))