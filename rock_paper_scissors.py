import random
print("Rock paper scissors game")
vs = input("Do you want to play with friend or computer (f/c): ")
choices = ('r', 'p', 's')
emoji = {'r': '🪨', 'p': '📄', 's':'✂️'}
if vs == 'c':
    print("Rock, Paper, Scissors\nPack of 3")
    user_win = 0
    com_win = 0
    draw = 1
    while True:
        user = input("Enter your choice (r,p,s): ").lower()
        if user not in choices:
            print("Invalid Choice!")
        else:
            comp_choice = random.choice(choices)
            print(f'You chose {emoji[user]}')
            print(f'Computer chose {emoji[comp_choice]}')
            if user == comp_choice:
                print('Draw!')
                draw += 1
            elif(user == 'r' and comp_choice == 's' or 
            user == 's' and comp_choice == 'p' or 
            user == 'p' and comp_choice == 'r'):
                print("You won!")
                user_win += 1
            else:
                print("Computer Won!")
                com_win += 1
            if user_win == 2 or com_win == 2:
                if user_win > com_win:
                    print(f"\n----------- You won! the pack of {user_win}")
                    break
                elif user_win < com_win:
                    print(f"\n----------- Computer won! the pack of {com_win}")
                    break
                elif user_win == com_win:
                    print("\nDraw")
                    break
                break
    print(f'\nUser win: {user_win}')
    print(f'Computer win: {com_win}')
    print(f'Draw: {draw}')
elif vs == 'f':
    user_n1 = 0
    user_n2 = 0
    draw = 1
    while True:
        first_person = input("Enter First Person Choice (r/p/s): ").lower()
        second_person = input("Enter Second Person Choice (r/p/s): ").lower()

        if first_person and second_person not in choices:
            print("Invalid")
        else:
            print(f'First person chose {emoji[first_person]}')
            print(f'Second person chose {emoji[second_person]}')
            
            if(first_person == 'r' and second_person == 's' or
            first_person == 's' and second_person == 'p' or 
            first_person == 'p' and second_person == 'r'):
                print("First person won!")
                user_n1 +=1
            elif first_person == second_person:
                print("Draw")
                draw +=1
            else:
                print("Second person won!")
                user_n2 +=1
            if user_n1 == 2 or user_n2 == 2:
                if user_n1 > user_n2:
                    print("\n----------- First person won! the pack of 2")
                    break
                elif user_n1 < user_n2:
                    print("\n----------- Second person won the pack of 2")
                    break
                elif user_n1 == user_n2:
                    print("\nDraw")
                    break
                break
    print(f'\nFirst person win: {user_n1}')
    print(f'Second person win: {user_n2}')
    print(f'Draw: {draw}')
else:
    print("Invalid Option")