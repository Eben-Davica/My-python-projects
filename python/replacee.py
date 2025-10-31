text = input("Enter a sentence: ")
print(text)
for i in range(3):
    rep = input("Enter a word to replace: ")
    text = text.replace(rep,"****")
    text = text.replace(rep,"****")
    text = text.replace(rep,"****")
print("You entered prohibited words: ", text , end = '')



