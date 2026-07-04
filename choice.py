guess:int
print('Please enter valid number')

import random
guess:int = random.randint(1, 100)


while True:
    try:
        choice:int = int(input("Guess the number between 1 and 100:\t "))
    #guess:int = random.randint(1, 100)

        if choice < guess :
           print(f"Too Low")
        elif choice > guess :
           print("Too High")
        else:
           choice == guess
           print(f"You guessed right")
           break
    except ValueError:
       print(f"Please enter a valid number:\t")

print(f"Correct: {guess}")