import random
choices = ["rock", "paper", "scissors"]
def rules(P1,computer):
    if P1 == computer:
        return "Tie"
    elif P1 == "rock":
        if computer == "scissors":
            return "Player 1 wins"
        else:
            return "Computer wins"
    elif P1 == "paper":
        if computer == "rock":
            return "Player 1 wins"
        else:
            return "Computer wins"
    elif P1 == "scissors":
        if computer == "paper":
            return "Player 1 wins"
        else:
            return "Computer wins"

Player_choice = input("P1 enter your choice(rock,paper,scissors): ").lower()
computer_choice = random.choice(choices)

print("P1 choice is:", Player_choice)
print("Computer choice is:", computer_choice)
result = rules(Player_choice, computer_choice)
print(result)


        
        

