import random

print(" Welcome to Lottery Game ")

def generate_ticket():
    numbers = []
    while len(numbers) < 5:
        n = random.randint(1, 20)
        if n not in numbers:
            numbers.append(n)
    return numbers

def verify_ticket(ticket, winning):
    count = 0
    for num in ticket:
        if num in winning:
            count += 1
    return count

num_players = int(input("Enter number of players: "))
players = {}

for i in range(num_players):
    name = input("Enter player name: ")
    ticket = generate_ticket()
    players[name] = ticket
    print(name, "ticket:", ticket)

winning_numbers = generate_ticket()
print("Winning numbers:", winning_numbers)

scores = {}

for name in players:
    match = verify_ticket(players[name], winning_numbers)
    scores[name] = match

max_score = max(scores.values())
winners = []

for name in scores:
    if scores[name] == max_score:
        winners.append(name)

print("Results:")
for name in scores:
    print(name, "matched", scores[name], "numbers")

print("Winner(s):")
for w in winners:
    print(w)