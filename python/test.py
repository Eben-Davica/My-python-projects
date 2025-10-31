print("10 test scores")

total = 0
highest = -1000
lowest = 1000
second_highest = -1000
second_lowest = 1000

for i in range(10):
    score = int(input("Test Score " + str(i+1) + ":"  ))
    total += score
    total2 = total - (second_lowest + lowest)    
    
    if score > highest:
        second_highest = highest
        highest = score
    else:
        if score > second_highest and score < highest:
            second_highest = score
   
    if score < lowest:
        second_lowest = lowest
        lowest = score
    elif score < second_lowest and score > lowest:
        second_lowest = score

    
    average = total / 10
    average2 = total2 / 8
    
    
    if score > 100:
        print("Warning score is above 100.") 
        exit()

print("Result")
print("The Highest is", highest, "The lowest is", lowest)
print("Total Score", total)
print("Average", average)
print("Second Highest", second_highest)
print("Second Lowest", second_lowest)
print("Average of the rest of them", average2)
 
