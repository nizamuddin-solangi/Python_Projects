import random
min_num_range = int(input("Enter the minimum value you want to guess: "))
max_num_range = int(input("Enter the maximum value you want to guess: "))
comp = random.randint(min_num_range, max_num_range)
attempts = 5
correct_attempts = 1
while True:
    prompt = int(input(f"Guess the Number (You have {attempts} attempt): "))
    if comp == prompt:
        print(f"Congratulations. You Guessed right! in {correct_attempts} attempts")
        cont = input("Continue (y,n): ")
        if cont == 'y':
            min_num_range = int(input("Enter the minimum value you want to guess: "))
            max_num_range = int(input("Enter the maximum value you want to guess: "))
            comp = random.randint(min_num_range, max_num_range)
            attempts = 5
            correct_attempts = 1
            continue
        elif cont == 'n':
            break
        else:
            print("Invalid Option")
    elif comp != prompt:
        attempts -=1
        correct_attempts += 1
        if prompt > comp and attempts <6 and attempts >=1:
            print("Your value is High")
        elif prompt < comp and attempts <6 and attempts >=1:
            print("Your value is Low")
        else:
            print("You Lost")
            print("You ran out of attempts")
            print(f'Number: {comp}')
            cont = input("Continue (y,n): ")
            if cont == 'y':
                min_num_range = int(input("Enter the minimum value you want to guess: "))
                max_num_range = int(input("Enter the maximum value you want to guess: "))
                comp = random.randint(min_num_range, max_num_range)
                attempts = 5
                correct_attempts = 1
                continue
            elif cont == 'n':
                break
            else:
                print("Invalid Option")
