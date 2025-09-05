import random
rock="""
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
"""


paper="""
     _______
---'    ____)____
           ______)
          _______)
         _______)
---.__________)
"""


scissor="""
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
"""
list=[rock, paper,scissor]
user=int(input("What do you want to chose? Type 0 for rock,Type 1 for paper,Type 2 for scissor\n"))
if user>=0 and user<= 2:
    print(list[user])
computer=random.randint(0,2)
print("Computre chose:")
print(list[computer])

if user>=3 or user<0:
    print("You typed an invalid number.You lose!")
elif user==0 and computer==2:
    print("You Win!")
elif computer==0 and user==2:
    print("You Lose!")
elif computer>user:
    print("You Lose!")
elif user>computer:
    print("You Win!")
elif user==computer:
    print("It's a Draw!")