import random
Rock='''
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
'''
paper='''
     _______
---'   ____)____
          ______)
          _______)
         _______)
---.__________)
'''
scissor='''
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
'''
game_image=[Rock,paper,scissor]
user_choice=int(input("enter the choice:0 for rock,1 for paper,2 for scissors:"))
if user_choice>=3 and user_choice<0:
    print("Invalid choice you given you lose")
else:
    print("user_choice is",user_choice)
    print(game_image[user_choice])
    computer_choice=random.randint(0,2)
    print("computer choice is :",computer_choice)
    print(game_image[computer_choice])
    if user_choice==computer_choice:
        print("Both win draw")
    elif user_choice == 0 and computer_choice == 2:
        print("you win")
    elif user_choice == 2 and computer_choice == 0:
        print("you loss")
    elif user_choice<computer_choice:
        print("you loss")
    elif user_choice>computer_choice:
        print("you win")


