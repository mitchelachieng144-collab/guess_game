import random


print("Guess game")
player_one_name = input("Welcome Player One! Please enter your name:")
print(f"Hello {player_one_name}, you will be Player One.")
player_two_name = input("Welcome Player Two! Please enter your name:")
print(f"Hello {player_two_name}, you will be Player Two.")

winning_score = 5
players = [player_one_name, player_two_name]
scores = [0, 0]
current_player = 0
target_number = random.randint(1, 5)


def play_turn(player_name, target_number):
    print(f"{player_name}, it's your turn to guess!")
    guess = int(input("Your guess: "))

    if guess == target_number:
        print(f"Congratulations, {player_name}!")
        return True

    print(f"Sorry, {player_name}, that's not correct.")
    return False


def choose_new_target(previous_target):
    possible_targets = [
        number for number in range(1, 6) if number != previous_target
    ]
    return random.choice(possible_targets)


while max(scores) < winning_score:
    if play_turn(players[current_player], target_number):
        scores[current_player] += 1
        if max(scores) < winning_score:
            target_number = choose_new_target(target_number)

    print(f"{players[0]} score: {scores[0]}, {players[1]} score: {scores[1]}")
    current_player = 1 - current_player

winner = scores.index(winning_score)
print(f"{players[winner]} wins!")



