# Q2.Given a list of integers compute the average of all number in the list.

list = [10,20,30,40,50]

sum_numbers = 0

for i in list:
    sum_numbers += i #sum of all numbers

average = sum_numbers / len(list) 

print(f"Average of all number in the list is {average}")