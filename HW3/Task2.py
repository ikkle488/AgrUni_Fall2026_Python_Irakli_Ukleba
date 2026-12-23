import random
rank = ['A','K','Q','J','10','9','8','7','6','5','4','3','2']
color = ['Club', 'Diamond', 'Heart', 'Spade']
card = {random.choice(color) : random.choice(rank)}
print(card)