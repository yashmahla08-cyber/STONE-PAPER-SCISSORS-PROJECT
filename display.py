def show_welcome():
    print("\n" + "=" * 45)
    print("    STONE – PAPER – SCISSORS GAME  ")
    print("=" * 45)


def show_main_menu():
    print("\n  MAIN MENU")
    print("-" * 30)
    print("  1. Play Stone – Paper – Scissors")
    print("  2. View Rules")
    print("  3. Exit")
    print("-" * 30)


def show_choice_menu():
    print("\n  Your Move:")
    print("  1.   Stone")
    print("  2.   Paper")
    print("  3.   Scissors")
    print("  0.   Back to Main Menu")


def show_round_result(player, computer, result_msg, score):
    print("  You chose   :", {player})
    print("  Computer    :", {computer})
    print("  Result      :", {result_msg})
    print("-" * 35)
    print("  Score  →  You: {score['player']}  |  "
          "Computer: {score['computer']}  |  Ties: {score['ties']}")


def show_rules():
    print("\n  RULES")
    print("-" * 35)
    print("   Stone  beats   Scissors")
    print("   Scissors  beats  Paper")
    print("   Paper  beats   Stone")
    print("  Same choice = Tie")
    print("-" * 35)


def show_final_score(score):
    print("\n" + "=" * 35)
    print(" FINAL SCORE")
    print("=" * 35)
    print("  You      :", {score['player']})
    print("  Computer :", {score['computer']})
    print("  Ties     :", {score['ties']})
    total = score['player'] + score['computer'] + score['ties']
    print("  Total rounds played: {total}")
    if score['player'] > score['computer']:
        print("\n  Overall Winner: YOU!")
    elif score['computer'] > score['player']:
        print("\n  Overall Winner: COMPUTER!")
    else:
        print("\n  Overall: It's a Draw!")
    print("=" * 35)


def show_goodbye():
    print("\n  Thanks for playing! Goodbye \n")