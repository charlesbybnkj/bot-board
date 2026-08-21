# Package initializer - Makes sure Python treats 'games' as a module folder
# This allows imports like: from .base_game import TicTacToeGame, etc. to work cleanly.

try: 
    # Try importing all game classes defined later in this project structure
    from .base_game import TicTacToeGame, Connect4Game, CheckersGame, OthelloGame, GomokuGame, BattleshipGame, ChessBotGame
    
    __all__ = ['TicTacToeGame', 'Connect4Game'] # List of exported symbols if needed immediately for main.py
    
except ImportError:
    pass  # If files aren't created yet (e.g., base_game), don't crash on load; fallback logic exists elsewhere if needed
