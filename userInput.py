num1 = input("Enter a number: ") #this prompts the user to enter a number and stores it as a string in the variable num1.
num2 = input("Enter another number: ") #this prompts the user to enter another number and stores it as a string in the variable num2.

print(f"The numbers you entered are: {num1} and {num2}") #this prints the values of num1 and num2 that the user entered.
#limitation of the input function: it always returns a string, so if you want to perform mathematical operations on the input, you need to convert it to the appropriate data type (e.g., int or float) using functions like int() or float().

num3 = int(input("Enter a number to add: ")) #this prompts the user to enter a number, converts it to an integer using int(), and stores it in the variable num3.
num4 = int(input("Enter another number to add: ")) #this prompts the user to enter another number, converts it to an integer using int(), and stores it in the variable num4.

print(f"The sum of {num3} and {num4} is: {num3 + num4}") #this calculates the sum of num3 and num4 and prints the result.

#if we want to get the charecters from the user, we can use the input function without converting it to an integer or float. For example:
name = input("Enter your name: ") #this prompts the user to enter their name and stores it as a string in the variable name.
print(f"Hello, {name}!") #this prints a greeting message that includes the name entered by the user.

#if we want to get only one character from the user, we can use the input function and then take the first character of the string. For example:
char = input("Enter a character: ")[0] #this prompts the user to enter a character, takes the first character of the input string using [0], and stores it in the variable char.
print(f"You entered the character: {char}") #this prints the character that the user entered