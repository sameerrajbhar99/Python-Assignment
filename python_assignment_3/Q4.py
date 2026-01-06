# Q4. Given a tuple of integers,create:
# A tuple of all even number 
# A tuple of all odd number

tuple = (1,2,3,4,5,6,7,8,9)

even_tuple = []

odd_tuple = []

for num in tuple:
    if num % 2 == 0:
        even_tuple.append(num)  #store in new even tuple 

    else:
        odd_tuple.append(num)  #tstore in new odd tuple

print("Even tuple",even_tuple)
print("Ood Tuple",odd_tuple)