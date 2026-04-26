from logic import get_computer_choice, get_winner, validate_choice
from display import show_welcome, show_main_menu, show_choice_menu, show_round_result, show_rules, show_final_score, show_goodbye
from controller import play_game

def main():
    show_welcome()

    while True:
        show_main_menu()
        choice = input(" Enter option: ").strip()

        if choice == "1":
            play_game()

        elif choice == "2":
            show_rules()

        elif choice == "3":
            show_goodbye()
            break

        else:
            print("\n  Invalid option! Please enter 1, 2, or 3.")


if __name__ == "__main__":
    main()