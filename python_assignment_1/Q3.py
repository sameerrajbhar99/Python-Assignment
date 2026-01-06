#Q3. Ask the user to enter two integers and one float. Convert them all to float and print their average.

first_num = int(input("Enter 1st integers number:"))
second_num = int(input("Enter 2st integers number:"))
third_num = float(input("Enter 3rd float number:"))

avg = float(first_num + second_num + third_num) / 3 #for average

print(avg)