s = input("Enter a sentence with punctuations: ")
s = s.lower()
s = s.replace("," , " ")
s = s.replace("." , " ")
s = s.replace("!" , " ")
s = s.replace("?" , " ")

print("The result: ", s)
