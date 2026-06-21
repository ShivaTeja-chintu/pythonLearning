from array import *

array1 = array("i", [23,56,7,89,90,12,34,56,78,90])
#in the anove line we have created an array of integers using the array module. The first argument "i" specifies that the array will contain integers. The second argument is a list of integers that will be stored in the array.
print("The array is: ",array1) # it will print the array in the format array('i', [23, 56, 7, 89, 90, 12, 34, 56, 78, 90])
print("The type of the array is: ",type(array1)) # it will print the type of the array which is <class 'array.array'>
print(array1.typecode) #this will print the type of values present in array 

#below is the example of functions in arrays

#add a new value to the array1 
array1.append(100)
print(f"after adding the number 100 the new array1 is {array1}")

#remove a number from the array1
array1.remove(56)
print(f"after removing the number 56 the new array1 is {array1}")

