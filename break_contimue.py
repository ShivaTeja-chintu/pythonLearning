list_names = ["Alice", "Bob", "Charlie", "David", "Eve"]
#for loop with list of names
for name in list_names:
    if name == "Charlie":
        print(name, "is found in the list.")
        break #here we are using the break statement to exit the loop when we find the name "Charlie". The break statement will immediately exit the loop, and the program will continue to execute the code after the loop.


#continue statement example
for i in range(1, 11):
    if i % 2 == 0:
        continue #here we are using the continue statement to skip the even numbers. The continue statement will immediately skip the rest of the code in the loop for that iteration, and move on to the next iteration of the loop.
    print(i) #this will print only odd numbers from 1 to 10. 

  