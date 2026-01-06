#Q9. Given a list, print all elements that appear more than once in the list


numbers = [1, 2, 3, 2, 4, 5, 1, 6, 3]

seen = set()
duplicates = set()

for num in numbers:

    count = 0
    # check how many times num appears in seen
    for x in seen:
        if x == num:
            count += 1

    if count == 1:       # already exists
        duplicates.add(num)
    else:
        seen.add(num)

print("Duplicates:", duplicates)
