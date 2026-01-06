# Q3. input two lists of integers from user. Merge them into one list and sort the result.

list_1 = list(input("Enter the first list:"))
list_2 = list(input("Enter the second list:"))

merge_list = list_1 + list_2 #merge 2 lists in 1

merge_list.sort() #sorting the merge list

print(merge_list)