# here we are going to learn map() in python 

'''
if we want to apply a same function to the all elements in the list(or any) we can use map() function

'''

nums = [1,2,3,4,5]

''' i want to make all the numbers in the nums list double like 2,4,6,8,10'''

doubles = list(map(lambda n: n*2,nums))

''' here each item will push to the lambda function without a loop '''

print(doubles)
# output : [2, 4, 6, 8, 10]