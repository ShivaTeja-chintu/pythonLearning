salary = 50000
#below is the example of if statement:
print("-if statement example-")
if salary > 30000:
    print("You are eligible for a loan.")

if salary < 30000:
    print("You are not eligible for a loan.")

#above two if statements are independent of each other. So, if the salary is greater than 30000, the first if statement will execute and print "You are eligible for a loan." The second if statement will not execute because the condition is false.
#we dont need to use two if statements here. We can use an if-else statement to achieve the same result.
#below is the if-else statement that achieves the same result as the above two if statements.
print("-if-else statement example-")
if salary > 30000:
    print("You are eligible for a loan.")
else:
    print("You are not eligible for a loan.")

print("-Nested if and elif statements-")
#below is the example of nested if:
if salary > 30000:
    print("You are eligible for a basic loan.")
    if salary > 50000:
        print("You are eligible for a premium loan.")
#in the above nested if statement, the first if statement checks if the salary is greater than 30000. If it is, it prints "You are eligible for a basic loan." Then, it checks if the salary is greater than 50000. If it is, it prints "You are eligible for a premium loan."

print("-elif statement example-")
#below is the example of elif statement:
if salary > 50000:
    print("You are eligible for a premium loan.")
elif salary > 30000:
    print("You are eligible for a basic loan.")
else:
    print("You are not eligible for a loan.")


ivr = input("Enter your choice: ") #this prompts the user to enter their choice and stores it as a string in the variable ivr.
print("-match statement example-")
#below is the example of match statement:
match ivr:
    case "1":
        print("You have selected option 1.")
    case "2":
        print("You have selected option 2.")
    case "3":
        print("You have selected option 3.")
    case _:
        print("Invalid option selected.")

#the difference between if-elif-else and match-case is that if-elif-else is used for conditional branching based on boolean expressions, while match-case is used for pattern matching based on the value of a variable. In if-elif-else, you can have multiple conditions to check, while in match-case, you can have multiple patterns to match against a single variable.
#in if-elif-else, the conditions are evaluated in oorder, if the condition is true in the last elif then it is executed the all the conditions before it are not checked. In match-case, the patterns are matched in order, and the first matching pattern is executed, and the rest are not checked.