import random

# --- CONFIGURABLE PROPORTIONS ---
# Example: 2x as many 10s, no 5s
card_proportions = {
    '2': 4, '3': 4, '4': 4, '5': 0, '6': 4,
    '7': 4, '8': 4, '9': 4, '10': 8, 'J': 8,
    'Q': 8, 'K': 8, 'A': 4
}

# --- CREATE DECK ---
def create_shoe(proportions, decks=1):
    shoe = []
    for card, count in proportions.items():
        shoe.extend([card] * count * decks)
    random.shuffle(shoe)
    return shoe

# --- CARD VALUE ---
def card_value(card):
    if card in ['J', 'Q', 'K', '10']:
        return 10
    elif card == 'A':
        return 11
    else:
        return int(card)

# --- HAND VALUE (WITH ACE HANDLING) ---
def hand_value(hand):
    value = sum(card_value(c) for c in hand)
    aces = hand.count('A')
    while value > 21 and aces:
        value -= 10
        aces -= 1
    return value

# --- DEALER LOGIC (H17) ---
def dealer_play(hand, shoe):
    while hand_value(hand) < 17 or (hand_value(hand) == 17 and 'A' in hand and sum(card_value(c) for c in hand) > 17):
        hand.append(shoe.pop())
    return hand

# --- PLAYER STRATEGY (basic, simplified) ---
def player_play(hand, dealer_card, shoe):
    # You can plug in a full basic strategy table here.
    # For now: hit if under 12 or dealer shows 7+
    while hand_value(hand) < 12 or (hand_value(hand) < 17 and card_value(dealer_card) >= 7):
        hand.append(shoe.pop())
    return hand

# --- PLAY ONE ROUND ---
def play_round(shoe):
    player = [shoe.pop(), shoe.pop()]
    dealer = [shoe.pop(), shoe.pop()]
    
    # Check for naturals
    if hand_value(player) == 21:
        return 1.5 if hand_value(dealer) != 21 else 0
    elif hand_value(dealer) == 21:
        return -1
    
    player = player_play(player, dealer[0], shoe)
    if hand_value(player) > 21:
        return -1
    
    dealer = dealer_play(dealer, shoe)
    dealer_val = hand_value(dealer)
    player_val = hand_value(player)
    
    if dealer_val > 21 or player_val > dealer_val:
        return 1
    elif player_val == dealer_val:
        return 0
    else:
        return -1

# --- SIMULATE MANY GAMES ---
def simulate(n=10000, decks=1):
    profits = []
    shoe = create_shoe(card_proportions, decks)
    for _ in range(n):
        if len(shoe) < 20:
            shoe = create_shoe(card_proportions, decks)
        result = play_round(shoe)
        profits.append(result)
    return sum(profits) / len(profits)

# --- RUN ---
if __name__ == "__main__":
    ev = simulate(10000)
    print(f"Average EV per hand: {ev:.4f}")

