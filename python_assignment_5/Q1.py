# Q1. Create a program that:
# 1. Open a file "names.txt" in write mode
# 2. Write 5 names(one per line) entered by the user 
# 3. Then opens the same file in read mode and print all names

with open("sample.txt", "w") as f: 
    for i in range(5):
        user = input("enter 5 name:") #one name for each line
        f.writelines(user + "\n")

with open("sample.txt", "r") as f:
    print(f.readlines()) #readlines in a list