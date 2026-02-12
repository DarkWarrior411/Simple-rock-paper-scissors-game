import random
def choicemade():
    p_choice=input("Enter your choice(rock,paper,scissors): ").lower()
    options=["rock","paper","scissor"]
    while p_choice not in options:
        print("You have entered an invalid choice.")
        p_choice=input("Enter your choice(rock,paper,scissors): ").lower()

    c_choice=random.choice(options)
    choices={"Player":p_choice,"Computer":c_choice}
    return choices

def check(Player,Computer):
    print(f"Player chose {Player} and computer chose {Computer}")
    if Player==Computer:
        return "Its a tie"
    if Player == "rock":
        if Computer == "paper":
            return "Paper catches the rock. You Lose!!"
        else:
            return "Rock crushes the scissor. You Win!!"
    elif Player == "paper":
        if Computer == "rock":
             return "Paper catches the rock. You Win!!"
        else:
            return "Scissors cut through the paper. You Lose!!"
    elif Player == "scissor":
        if Computer == "rock":
            return "Rock crushes the scissor. You Lose!!"
        else:
            return "Scissors cut through the paper. You Win!!"

choices=choicemade()
result=check(choices["Player"],choices["Computer"])
print(result)