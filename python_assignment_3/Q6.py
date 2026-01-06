# Q6. Given a list of words:
# words = ["apple", "banana", "kiwi", "cherry", "mango"]
# Create a dictionary that maps each word to its lenght.
# example:{"apple":5, "banana":6, "kiwi":4, ...}      

words = ["apple", "banana", "kiwi", "cherry", "mango"] #given

dict = {} #key with value

for w in words: #counting each word len 
    dict[w] = len(w) 

print(dict)