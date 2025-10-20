import random

answers = []

matchups = {
    1: 3,  # rock (1) beats scissors (3)
    2: 1,  # paper (2) beats rock (1)
    3: 2,  # scissors (3) beats paper (2)
}

names = {
    1: "rock",
    2: "paper",
    3: "scissors",
}

ai_wins = 0
ai_losses = 0
games = 0

def calculate_probabilities(answers, ai_choice):
    total = len(answers)
    win_count = 0
    draw_count = 0

    for choice in answers:
        if matchups[choice] == ai_choice:
            win_count += 1
        elif choice == ai_choice:
            draw_count += 1

    win_chance = win_count / total if total > 0 else 0
    draw_chance = draw_count / total if total > 0 else 0

    return win_chance, draw_chance

while True:
    player_choice = ""
    while player_choice not in ("rock", "paper", "scissors"):
        player_choice = input("rock, paper, or scissors?: ")
	
	
    player_choice = ("rock", "paper", "scissors").index(player_choice) + 1

    if len(answers) >= 5:
        choices = [1, 2, 3]
        probabilities = {}
		
        for ai_choice in choices:
            win_chance, draw_chance = calculate_probabilities(answers, ai_choice)
            total_score = abs(win_chance - 0.34) + abs(draw_chance - 0.37)
            probabilities[ai_choice] = total_score
		
        weights = [1 / probabilities[choice] for choice in choices]
        ai_choice = random.choices(choices, weights=weights, k=1)[0]
    else:
        ai_choice = random.randint(1, 3)

    if len(answers) >= 15:
        del answers[0]

    print("The AI chose", str(names[ai_choice]) + ".")

    if matchups[ai_choice] == player_choice:
        ai_wins += 1
        print("The AI won.")
    elif matchups[player_choice] == ai_choice:
        ai_losses += 1
        print("You won!")

    games += 1

    print("AI win %:", str(round((ai_wins / games) * 100)) + "%")
    print("Player win %:", str(round((ai_losses / games) * 100)) + "%")

    answers.append(player_choice)
	
    print()
