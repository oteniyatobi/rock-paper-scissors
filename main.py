import os
import sys
import time 
import getpass


# while True:
#     if player_one not in [r, p, s] or player_two not in [r, p, s]:
#         print("Invalid input. Please enter rock, paper, or scissors.")
#     else:
#         break

while True:
    
    print("\nWelcome to rock paper scissors\n")
    time.sleep(3)

    r= "rock" 
    p= "paper" 
    s= "scissors" 

    player_one = getpass.getpass("Player one, whats your move?= ").lower().strip()
    player_two = getpass.getpass("Player two, whats your move?= ").lower().strip()

    if player_one not in [r, p, s] or player_two not in [r, p, s]:
        print("Invalid input. Please enter rock, paper, or scissors, try again.")

    if player_one == r and player_two == s:
        print("Player one wins!")
        time.sleep(3)
    elif player_one == s and player_two == r:
        print ("Player two wins!")
        time.sleep(3)
    elif player_one == r and player_two == p:
        print("Player two wins!")
        time.sleep(3)
    elif player_one == p and player_two == r:
        print ("Player one wins!" )
        time.sleep(3)
    elif player_one == s and player_two == p:
        print("Player one wins!")
        time.sleep(3)
    elif player_one == p and player_two == s:
        print ("player two wins!")    
        time.sleep(3)
    elif player_one == r and player_two == r:
        print ("No one wins, keep playing!")
        time.sleep(3)
    elif player_one == p and player_two == p:
        print ("No one wins, keep playing!")
        time.sleep(3)
    elif player_one == s and player_two == s:
        print ("No one wins, keep playing!")
        time.sleep(3)
    

