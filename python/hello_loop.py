from random import randint

num = randint(1, 10)
print("Guess a number between 1 and 10. You have 3 attempts!")

for attempt in range(1, 4):
    guess = int(input(f"Attempt {attempt}: Enter your guess: "))

    if guess == num:
        # assign points depending on attempt
        if attempt == 1:
            points = 10
        elif attempt == 2:
            points = 5
        else:
            points = 2
        print(f"✅ Correct! You got it in attempt {attempt}. You scored {points} points!")
        break   # stop the game once correct
    else:
        print("❌ Wrong guess!")   # tell them immediately
        if attempt == 3:
            print(f"😢 Sorry, you've used all your attempts. The number was {num}. You scored 0 points.")
