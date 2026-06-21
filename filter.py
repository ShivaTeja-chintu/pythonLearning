'''
In this we are going to learn the filter function by passing lambda as a parameter 
'''

nums = [2,46,78,896,34,45,89,55,100]

evens = list(filter(lambda n:n%2 ==0,nums)) # you can see we are passing a function as parameter so here filter is a higher order function
'''
here what filter is doing 
with out loop filter will sending each item in the nums list to lambda condition 
after doing all that we are making it as list because only filter dfunction will return object 
'''
print(evens)

