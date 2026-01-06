# Q3.Create a program that:
# 1. Has a list of numbers: [5, 10, 15, 20, 25]
# 2. Uses a list comprehension to create a new list with only numbers geater than 15.
# 3. Print the new list

number = [5, 10, 15, 20, 25]

new_list = [i for i in number if i > 15]

print(new_list)