import random
from typing import Tuple

class BaseBoardGame:
    """Abstract base class for board games."""
    
    def __init__(self):
        self.difficulty = "easy"
        
    def play(self) -> float:
        # Placeholder method - subclasses will implement real logic if needed, 
        # but for now we use simple probability-based rewards from your specs
        
        return 50.0 # Default reward until overridden


# --- Implementing specific game stubs based on YOUR SPECIFICATIONS ---

# Rewards defined exactly as per your prompt (Easy/Medium/Hard/Impossible values)
REWARD_MAPS = {
    "TicTacToe": {"easy": 25, "medium": 50, "hard": 100},
    "Connect4":   {"easy": 50, "medium": 100, "hard": 200},
    "Checkers":   {"easy": 75, "medium": 150, "hard": 300},
    # Add others similarly if you want them fully implemented here later...
}

class TicTacToeGame(BaseBoardGame):
    """Implements basic Tic Tac Toe with rewards."""
    
    def __init__(self):
        super().__init__()
        
    def play(self, difficulty: str = 'Easy') -> float: 
        # Simulate a win/loss based on probability (simplified logic for demo)
        is_win = random.random() > 0.6 
        
        reward_map = REWARD_MAPS.get("TicTacToe", {})
        base_reward = reward_map.get(difficulty.lower(), 25) if isinstance(difficulty, str) else 25
        
        return base_reward if is_win else -base_reward // 3

class Connect4Game(BaseBoardGame):
    """Implements basic Connect 4 with rewards."""
    
    def __init__(self):
        super().__init__()

# ... Add other game classes like Checkers, Othello here following same pattern or leave as stubs for now 
