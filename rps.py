"""
workflow of project:
1- input from user(rock , paper , sciessor),
2- computer choice ('randomely)
3- result print

logic-

cases:
A- rock

rock - rock = tie
rock - paper = paper
rock - scissor = rock

B - paper

paper - paper = tie
paper- rock = paper
paper - scissor = scissor

C - scissor

scissor - scissor = tie
scissor - paper = scissor
scissor - rock = rock
"""

import random
list_item=['rock' , 'paper' , 'scissor']
user_choice=input('enter your move/choice = rock , paper or scissor :-')
comp_choice=random.choice(list_item)
print(f'user choice ={user_choice}, computer choice ={comp_choice}')
if user_choice==comp_choice:
    print('both choosen same := Match Tie')
    
elif user_choice=='rock':
    if comp_choice=='paper':
        print('paper covers rock = computer win !')
    else:
        print('rock smashes scissor = you win !')

elif user_choice=='paper':
    if comp_choice=='rock':
        print('paper covers rock = you win!')
    else:
        print('scissor cuts paper = computer win!')
        
elif user_choice=='scissor':
    if comp_choice=='paper':
        print('scissor cuts paper = you win!')
    else:
        print('rock smashes scissor = computer win!')
        
    
else:
    print('invalid choice!')