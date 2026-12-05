Secrete_no = 9
guess_count = 0
guess_limit = 3
print("You have only 3 chances to guess no b/w 1 to 9")
while(guess_count < guess_limit):
    Guess = int(input(print("Guess the secrete no b/w 1 to 9")))
    guess_count += 1
    if (Guess == Secrete_no):
        print("You Won!")
        break
else:
    print("You'r failed")