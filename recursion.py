'''
in this we are going to learn Recursion
recursion is calling the same function in tne function

'''
def recur_greet():
    print("welcome")
    recur_greet()
'''
Note by default the recursion limit is 1000 so the above will print welcome 1000 times
However we can change the limit of the recursion with sys fumction 

'''
import sys

sys.setrecursionlimit(1500)
# to know whether it is changed we have to use the get method 
print(sys.getrecursionlimit()) # output 1500

