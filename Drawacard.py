suits = ("hearts", "diamonds", "spades", "clubs")
values = ("a","2", "3", "4", "5", "6", "7", "8", "9", "10", "j", "q", "k")
deck = []

for suit in suits: 
    for value in values:
        deck.append((value, suit))

game = {
    "cards":deck
}
import random
drawn_card = random.choice(game["cards"])
print("Your choice!:", drawn_card)