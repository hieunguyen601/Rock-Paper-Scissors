import random

print('Welcome to rock, paper, scissors game')
choices = ['rock', 'paper', 'scissors']

user_choice = input("What would you like to choose (rock, paper, scissors)? ")
computer_choice = random.choice(choices)

if user_choice == 'rock' and computer_choice == 'scissors':
    print(f'You win! You chose {user_choice} and computer chose {computer_choice}')
elif user_choice == 'paper' and computer_choice == 'rock':
    print(f'You win! You chose {user_choice} and computer chose {computer_choice}')
elif user_choice == 'scissors' and computer_choice == 'paper':
    print(f'You win! You chose {user_choice} and computer chose {computer_choice}')
elif user_choice == computer_choice:
    print("It's a draw!")
else:
    print(f'You lose! Computer win. You chose {user_choice} and computer chose {computer_choice}')