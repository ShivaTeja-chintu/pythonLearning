# here we are going to learn the reduce function 

#reduce() is used to combine all elements of an iterable into a single value.

#we have to import resuce from functools in python

from functools import reduce

nums = [1,2,3,4,5]

sum = reduce(lambda a,b:a+b,nums)

print(sum)

#finding the largest number in the list 
largest_number = reduce(lambda a,b: a if a>b else b, nums)
print(largest_number)

#finding the smalest number in the list 
smalest_number = reduce(lambda a,b: a if a<b else b, nums)
print(smalest_number)

#combining strings

conversation = ["hi","hello","everyone","today is a good day to start"]

fullConvo = reduce(lambda a,b: a +" "+b,conversation)
print(fullConvo)
#output : hi hello everyone today is a good day to start
