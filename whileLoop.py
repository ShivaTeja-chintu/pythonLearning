#single while loop example
count = 1
while count <= 5:
    print("chintu is ",end="") #here end="" is used to print the next statement in the same line. If we dont use end="", then the next statement will be printed in the next line.
    print("software engineer")
    count += 1

#nested while loop example
counter = 1
while counter <= 3:
    print("outer loop iteration ",counter)
    inner_counter = 1 #here we are initializing the inner_counter variable to 1 before the inner while loop starts. This is important because we want the inner loop to start from 1 for each iteration of the outer loop.
    #if we place the inner_counter outside the outer while loop, then the inner loop will not start from 1 for each iteration of the outer loop. Instead, it will continue from where it left off in the previous iteration of the outer loop.
    while inner_counter <= 2:
        print("inner loop iteration ",inner_counter)
        inner_counter += 1
    counter += 1

#do-while loop example
#python does not have a do-while loop, but we can simulate it using a while loop. The do-while loop executes the code block at least once, and then checks the condition. If the condition is true, it continues to execute the code block. If the condition is false, it exits the loop.
while True: # DO #here we are using a while loop with a condition that is always true. This will create an infinite loop, which we will break out of when the user enters a positive number.
    num = int(input("Enter a positive number: "))

    print("You entered:", num)

    if num > 0:#While the condition become true #here we are checking if the number entered by the user is positive. If it is, we will break out of the loop. If it is not, we will continue to prompt the user to enter a positive number.
        break #here we are using the break statement to exit the loop when the user enters a positive number. The break statement will immediately exit the loop, and the program will continue to execute the code after the loop.

#using whlile loop to print the items in the list
fruits = ["apple", "banana", "cherry", "date", "elderberry"]
index = 0

while index < len(fruits):
    print(fruits[index])
    index += 1