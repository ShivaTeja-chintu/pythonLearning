import math as m #this imports the math module and gives it an alias 'm' for easier access to its functions.
from math import sqrt #this imports the sqrt function from the math module, allowing you to use it directly without the module prefix.
num1 = 16
num2 = 5.4

sqrt_num1 = sqrt(num1) #this calculates the square root of num1 using the sqrt function from the math module.
#in the above line, we use the sqrt function directly without the module prefix because we imported it specifically from the math module.
ceil_num2 = m.ceil(num2) #this calculates the ceiling of num2 using the ceil function from the math module.
#in the above line, we use the alias 'm' to access the ceil function from the math module.
print(f"the ceiling of {num2} is {ceil_num2}") #this prints the ceiling value of num2.that is 6 in this case.

"""there are many other functions in the math module that can be used for various mathematical operations, such as floor, factorial, log, etc. you can explore the math module documentation for more details."""