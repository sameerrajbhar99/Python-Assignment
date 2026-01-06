# Q2. Create a program that:
# 1. open a file "log.txt" in append mode
# 2. Adds a new log entry (like "Program eun successfully")
# 3. Opens the file in read mode and prints all logs

with open("logs.txt", "a") as f:
    f.write(" \nProgram run successfully")

with open("logs.txt", "r") as f:
    print(f.read())