import random
from typing import List

class BlackjackLogic:
    """Manages deck creation and round logic for Blackjack."""

    def __init__(self):
        self.deck = [] # Will be initialized on demand
        
    def reset_deck(self):
        emojis = ['🂠','🂡','🃀','🃁','🃁'] # Simplified set of emoji cards for visual rep
        
        self.deck = [random.choice(emojis) for _ in range(6)] * 7
    
    def deal_initial_rounds(self, bet_amount: float) -> Tuple[List[str], List[str]]: 
        # Returns dealer_hand_visible (list of strings/emojis), player_hand (similar list)
        
        if not self.deck or len(self.deck) < 20: # Approximation check; real deck would be larger
            self.reset_deck()

        dealer_card1 = random.choice(self.deck[:2])
        dealer_card2 = random.choice(self.deck[2:])
        
        player_card1 = random.choice(self.deck[4:])
        player_card2 = random.choice(self.deck[6:])

        return [dealer_card1, "🂠"], [player_card1, player_card2] 
    
    def get_dealer_hand_visible(self): 
         return ["🂠", "🂡"] # Default visual for demo UI
    
class BlackjackUI:
    """Wrapper class to manage blackjack-specific UI elements and interaction."""

    def __init__(self):
        self.logic = BlackjackLogic()
    
    def create_deck(self) -> None:
        self.logic.reset_deck()

# Helper function if needed later in main.py integration logic...
