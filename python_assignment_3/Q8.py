# Q8. Write a program to check whether two lists share no common elements.
# # share no common elements list1 =[1,2,3,4] list2 =[5,6,7,8]
# # share common elements list1 =[1,2,3] list2 =[3,4]

list_1 = list(input("enter the 1st list:"))
list_2 = list(input("enter the 2nd list:"))

#Convert in set
set_A = set(list_1) 
set_B = set(list_2)

if set_A.intersection(set_B): #check common elements
    print("Common elements")

else:
    print("No common elements")