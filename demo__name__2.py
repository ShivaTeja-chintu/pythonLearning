from demo__name__1 import *

print("Name in demo__name__2  = ",__name__)


'''
--> here you can observe we are importing a module demo_name_1, 
    if we run this file it will also run the code in the imported module 
    in the imported module there is a print function which is print("Name is  = ",__name__)
    if we run the code from this file when it go to the imported module there __name__ will becole the module name

    you can see the below output 
    Name is  =  demo__name__1
    Name is  =  __main__
'''

'''
Why we have to use it?

if developer want to run some part of the code only when it run it directly 

example if he made some print function there in the module to see the experimental output but those prints should not print when others imported the module right.. so 

to avoid this we use if __name__ -- "__main__" 

'''
