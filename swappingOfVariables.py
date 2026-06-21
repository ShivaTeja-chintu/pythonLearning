a = 5
b = 6

#swapping of variables Method 1: using a temporary variable
temp = a
a = b 
b = temp
print(f"After swapping using temporary variable: a = {a}, b = {b}")

#limitation of method 1: it requires an extra variable to hold the value temporarily, which can be inefficient in terms of memory usage, especially for large data types or in situations where memory is limited.

#swapping of variables Method 2: using mathod of addition and subtraction
a = a + b #this adds the values of a and b and assigns the result to a. Now, a holds the sum of the original values of a and b. that is a = 5 + 6 = 11
b = a - b #this subtracts the original value of b from the new value of a and assigns the result to b. Now, b holds the original value of a. that is b = 11 - 6 = 5
a = a - b #this subtracts the new value of b from the new value of a and assigns the result to a. Now, a holds the original value of b. that is a = 11 - 5 = 6

#limitation of method 2: it can lead to overflow or underflow errors if the values of a and b are very large or very small, respectively. Additionally, this method may not work correctly for non-numeric data types.

#swapping of variables Method 3: using the tuple unpacking method
a, b = b, a #this swaps the values of a and b using tuple unpacking. The right-hand side creates a tuple (b, a) and then unpacks it into the variables a and b, effectively swapping their values.
#limitation of method 3: it may not be as intuitive or readable for some programmers