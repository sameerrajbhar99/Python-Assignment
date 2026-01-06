# Q7. Design a program to continuously input a number n from user & print if it is positive or negative until the user enters "Quit"l

while True:

    user = input("enter the number (or 'Quit' to stop) :")  
    if user.lower() == "quit":                                   #for Quit
        break                                                    #stop loop

    if int(user) > 0:                                            #convert user str to int
        print("Positive")

    elif int(user) < 0:
        print("Negative")
    
    else:
        print("0")
