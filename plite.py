import random
op= ["rock","paper","scissors"]
machine_choice=random.choice(op)
user_choice=input("Enter your choice:")
print(machine_choice)
if (user_choice=="rock" and machine_choice=="paper") or (user_choice=="paper"and machine_choice=="scissors") or(user_choice=="scissors" and machine_choice=="rock"):
    print("you lose")
if (machine_choice=="rock" and user_choice=="paper") or (machine_choice=="paper"and user_choice=="scissors") or(machine_choice=="scissors" and user_choice=="rock"):

    print("you Won")
if machine_choice==user_choice:
    print("draw")