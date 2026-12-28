import random
players = {}
attempt = 0 
while True:
    con = input("Do you want to play(y/n): ")
    if con == "y":
        while True:
            name = input("Enter your name: ")
            num = random.randint(1, 100)
            guess_num = int(input("Enter a random number to guess: "))
            attempt += 1
            if guess_num > num:
                print(f"Too high!")
            elif guess_num < num:
                print(f"Too low!")
            else:
                print("You guessed it right!")
                print(f"Attempt: {attempt}")
                players[name] = attempt
                break
    else:
        break
