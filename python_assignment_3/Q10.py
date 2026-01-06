# Q10.Ask the user for a string and print:
# all unique characters
# The count of Unique character 

text = input("Enter a string: ")

unique = set()   # to store unique characters

for ch in text:      # loop on each character
    unique.add(ch)   # add value in unique

print("Unique characters:", unique)
print("Count of unique characters:", len(unique))
