from random import randint

list = []
even_numbers = []

for i in range(20):
    num = randint(1,100)
    list.append(num)
    print("List",i+1,":", num)

total = sum(list)
print("Total is: ", total)
average = total / 20
print("The Average of the list is: ", average)
print("Largest number is: ", max(list))
print("Lowest number is: ", min(list))

sort_num = sorted(list)
print("2nd highest is:", sort_num[-2])
print("2nd lowest is:", sort_num[1])

for num in list:
    if num % 2 == 0:
        even_numbers.append(num)

print("Even Number", even_numbers)
