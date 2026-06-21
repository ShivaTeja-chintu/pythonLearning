a = 10   # this is a global variable 

def somthing():
    a = 20   # this is a local variable beccause we are defining this in a function
    print("inside variable is : ", a)


#lets print both 
print("outside variable is : ", a)
somthing()
'''
outside variable is :  10
inside variable is :  20

'''
#if we want to channge the global varible in the functions then we have to use a function global()

# def modify_global():
#     print(globals())

# modify_global()
'''
OUT PUT(formatedin gemini AI)

{
    '__name__': '__main__', 
    '__doc__': None, 
    '__package__': None, 
    '__loader__': <_frozen_importlib_external.SourceFileLoader object at 0x0000024B2A3C3DD0>, 
    '__spec__': None, 
    '__annotations__': {}, 
    '__builtins__': <module 'builtins' (built-in)>, 
    '__file__': 'c:\\Users\\shiva\\OneDrive\\Desktop\\python learning\\global.py', 
    '__cached__': None, 
    
    # Your custom defined variables and functions:
    'a': 10, 
    'somthing': <function somthing at 0x0000024B2A548CC0>, 
    'modify_global': <function modify_global at 0x0000024B2A548D60>
}
'''
# in the above you can see 'a':10 here a is key adn 10 is value so it gives a dictionary 

#to mdodify the globals in functions then use the below method 


def modify_global():
    globals()['a'] = 30 # here in the dictionary  we are changing the value of global key 'a' 
    return a

print(modify_global()) # output 30

