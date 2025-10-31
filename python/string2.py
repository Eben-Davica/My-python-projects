
text = input("Enter some text: ")

text = text.lower()

words = text.split()


articles = ["a", "an", "the"]

count = 0
for word in words:
    if word in articles:
        count += 1

print("Number of articles in the text:", count)
