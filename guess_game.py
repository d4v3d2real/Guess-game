import random
while True:
    secret_num = random.randint(1,20)

    limit = 5
    count = 0
    while count < limit:
        try:
            guess = int(input('Guess the secret number [From 1 to 20]: '))
            count += 1
            if guess == secret_num:
                print('You guessed the secret number!')
                break
            elif guess < secret_num:
                print('Too low!')
            else:
                print('Too high!')

        except ValueError:
            print("I don't understand that, insert a number between 1 and 20")
    else:
        print(f"you couldn't guess the secret number. the secret number was {secret_num}.")

    again = input('Do you want to play again? (y/n): ')
    if again.lower() == 'n':
        break



