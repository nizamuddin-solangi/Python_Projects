import random

while True:
    dice = input("Roll the dice? (y/n): ").lower()
    count = 0
    if dice == 'y':
        times = int(input("How many times do u want to roll: "))
        for i in range(times):
            dice1 = random.randint(1,6)
            result = f'({dice1})'
            print(result)
            count += 1
        print(f'Times rolled: {count}')
    elif dice == 'n':
        print("Thanks for Playing!")
        break
    else:
        print("Invalid Option!")
        continue