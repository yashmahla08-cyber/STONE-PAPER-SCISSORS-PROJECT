from logic import get_computer_choice, get_winner, validate_choice
from display import show_choice_menu, show_round_result, show_rules, show_final_score

def play_game():
    """Handles a full game session with score tracking."""
    score = {"player": 0, "computer": 0, "ties": 0}

    while True:
        show_choice_menu()
        user_input = input("\n  Enter your choice: ").strip()

        if user_input == "0":
            show_final_score(score)
            break

        player_choice = validate_choice(user_input)

        if player_choice is None:
            print("\n Invalid choice! Please enter 1, 2, 3, or 0.")
            continue

        computer_choice = get_computer_choice()
        winner, result_msg = get_winner(player_choice, computer_choice)

        if winner == "player":
            score["player"] += 1
        elif winner == "computer":
            score["computer"] += 1
        else:
            score["ties"] += 1

        show_round_result(player_choice, computer_choice, result_msg, score)