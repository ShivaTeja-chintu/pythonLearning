# here we are fgoing to learn List comprehensins

# lis = [1,2,3,4,5,6]

# evens = [x for x in lis if x%2 ==0]

# print(evens)

#with function 
def fivemultiples(num):
    if num%5 ==0:
        return num
    pass

fivemultilist = [fivemultiples(x) for x in range(1,101) if fivemultiples(x) is  None ]

''' 
To understand the above expressions see below 

python will say "Do the expression'fivemultiples(x)' for x in range(1,101) only when the condition if fivemultiples(x) is  None "

1 first for loop will run then check the condition and last the expression will run
'''

print(fivemultilist)

