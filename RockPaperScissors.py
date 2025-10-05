 #rock paper scissors
print("Rock Papper Scissors Game")

import random

ROCK ='r'
SCISSORS ='s'
PAPER ='p'
emoji ={ ROCK :'🪨',SCISSORS:'✂️',PAPER:'📃' }
choices =  tuple(emoji.keys())
#choices = ('r', 'p' ,'s')  #read only method - ()

def get_user():
    while True:
        user = input("Rock , Paper or Seissors ? (r/p/s) : ").lower()
        if user in choices:
            return user
        else:
            print("Invalid choice!")

def display_choices( user , com):
    print(f'You chose:{emoji[user]}') 
    print(f'Computer chose:{emoji[com]}')

def determine_winner(user , com):
    if user == com :
        print("TIE!try again ..")
   
    elif ((user == PAPER and com == ROCK) or
           (user == SCISSORS and com == PAPER) or 
           (user == ROCK and com == SCISSORS)):
        print("You won 🥳")
    
    else:
        print("You lose 😭")


def paly_game():
    while True :
     
        com = random.choice(choices)

        user = get_user()

        display_choices(user ,com)

        determine_winner(user , com)



        should_continue =input("Continue? (y/n):")
        if should_continue == "n" :
            break

paly_game()

        
    




 
 

