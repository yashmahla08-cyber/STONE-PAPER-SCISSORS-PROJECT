import random

CHOICES = ["Stone", "Paper", "Scissors"]

RULES = {
    ("Stone", "Scissors"): "Stone crushes Scissors",
    ("Scissors", "Paper"): "Scissors cuts Paper",
    ("Paper", "Stone"): "Paper covers Stone",
}


def get_computer_choice():
    return random.choice(CHOICES)


def get_winner(player_choice, computer_choice):
    if player_choice == computer_choice:
        return "tie", "It's a Tie! Both chose the same."

    if (player_choice, computer_choice) in RULES:
        reason = RULES[(player_choice, computer_choice)]
        return "player", "You Win! {reason}"

    reason = RULES[(computer_choice, player_choice)]
    return "computer", "Computer Wins!  {reason}"


def validate_choice(user_input):

    mapping = {"1": "Stone", "2": "Paper", "3": "Scissors"}
    return mapping.get(user_input.strip())