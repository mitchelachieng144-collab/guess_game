import random


print("Guess game")
player_one_name = input("Welcome Player One! Please enter your name:")
print(f"Hello {player_one_name}, you will be Player One.")
player_two_name = input("Welcome Player Two! Please enter your name:")
print(f"Hello {player_two_name}, you will be Player Two.")

target_number = random.randint(1, 5)

print(f"There is a number between 1 and 100. Try to guess it!")

p1_score = 0 
p2_score = 0

players = [player_one_name, player_two_name]
current_player = 0
successful_hits = []
print(f"{players[current_player]}, it's your turn to guess!")
p1_attempt = input()
p1_attempt = int(p1_attempt)  

if p1_attempt == target_number:
    print(f"Congratulations {player_one_name}! You guessed the number correctly!")
    p1_score += 1
    successful_hits.append(player_one_name)
else:
    print(f"Sorry {player_one_name}, that's not the correct number.")





current_player=1-current_player

print(f"{players[current_player]}, it's your turn to guess!")

p2_attempt = input()
p2_attempt = int(p2_attempt)  


if p2_attempt == target_number:
    print(f"Congratulations {player_two_name}! You guessed the number correctly!")
    p2_score += 1
    successful_hits.append(player_two_name)
else:
    print(f"Sorry {player_two_name}, that's not the correct number.")
     
 


