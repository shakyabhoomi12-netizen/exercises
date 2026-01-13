print("Welcome To My First Game That I Have Created.\n")
print('This Is A "Snake Water Gun Game."\n')
print("Rules: Snake drinks water, Gun shoots snake, Water drowns gun.\n")

name=input("Enter Your Name: ")
print(f"Hello {name}!\n")
print("In This Game There Will Be 3 Rounds.\n")
print(f"{name} points: 0 and computer points: 0")
print("Let's Start The Game.\n")
import random
your_points=0
computer_points=0
for i in range(3):
  print(f"----------Round: {i+1}----------\n") 
  print(f'{name} VS Computer')
  player=input(f' Hi!,{name} You Have To Choose Among Them "Snake","Water" or "Gun": ' )
  computer=random.choice(["Snake","Water","Gun"])
  print(f"Computer Choose: {computer}")
  if(player==computer):
    print("It's a tie!")
  elif(player=="Snake" and computer=="Water"):
    print("You win!")
    your_points=your_points+1
  elif(player=="Snake" and computer=="Gun"):
    print("You lose!")
    computer_points=computer_points+1
  elif(player=="Water" and computer=="Snake"):
    print("You lose!")
    computer_points=computer_points+1
  elif(player=="Water" and computer=="Gun"):
    print("You win!")
    your_points=your_points+1
  elif(player=="Gun" and computer=="Snake"):
    print("You win!")
    your_points=your_points+1
  elif(player=="Gun" and computer=="Water"):
    print("You lose!")
    computer_points=computer_points+1
  else:
    print("Invalid Input!")
  print(f'{name} points: {your_points} and computer points: {computer_points}\n')  
  
if(your_points>computer_points):
   print(f"Congratulations! {name} You Won The Game.\n")
elif(your_points==computer_points):
   print("It's a tie!\n")
else:
   print("Sorry! You Lost The Game.\n")
  
print("------------------Game over!----------------")
print("--------------Thanks for playing!--------------")  
