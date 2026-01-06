# Q10. let's create a "Number Guessing Game". Given a secret number (already decided by you), write a program 
# that asks the user to guess it and print.
# "Too high" if the guess is above the number.
# "Too low" if the guess is below 
# "correct" if the guess match

while True:

    user = int(input("guess the correct number:"))

    if user == 10:
        print("Correct")
        break
    elif user < 10:
        print("Too low")
    else:
        print("Too high")