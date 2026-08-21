import streamlit as st
from datetime import date, timedelta
import random

# --- 1. Dynamic Import Helper for Games (Now imports the real modules!) ---
try:
    # Importing from our new 'games' package structure we just built
    from games.base_game import TicTacToeGame, Connect4Game, CheckersGame \ 
                                 , OthelloGame, GomokuGame, BattleshipGame
    
except ImportError:
    print("Loading default placeholder board games...") 
    
try:
    from games.blackjack_logic import BlackjackUI, BlackjackLogic
    
except ImportError:
    BlackjackUI = None; BlackjackLogic = None


# --- 2. Persistent Wallet Initialization & Helpers (Same logic as before) ---

if 'wallet' not in st.session_state:
    st.session_state.wallet = {
        "balance": 1000.0,      # Starting BB
        "total_earned": 0.0,    
        "total_lost": 0.0,      
        
        # Streaks & Stats Tracking
        "streak": 0,            
        "best_streak": 0,       
        "games_played_normal": 0, 
        
        # Daily Bonus Tracker (YYYY-MM-DD format string to persist across session refreshes if needed)
        "last_bonus_date": None  
    }

# Helper Function: Update Wallet Balance Safely based on outcome
def update_wallet(amount):
    wallet = st.session_state.wallet
    
    new_balance = wallet["balance"] + amount
    
    # Track Totals (Earned/Lost)
    if amount > 0:
        wallet["total_earned"] += abs(amount)
        
    elif amount < 0:
        wallet["total_lost"] += abs(amount)

# --- 3. UI Header & Wallet Display (Same as before, ensuring layout matches specs) ---

st.set_page_config(page_title="BOT BOARD", layout="wide")

st.title("BOT BOARD\nBeat the bots. Build your balance.")

wallet = st.session_state.wallet
col_c1, col_c2, col_c3 = st.columns([4, 1, 4])
with col_c2:
    display_bal = f"{int(wallet['balance']):,} BB" 
    st.markdown(f"**💰 {display_bal}**", unsafe_allow_html=True)

st.divider()


# --- 4. Main Menu Categories (Grid Layout for Board Games & Chess/Blackjack) ---
category_name = "HOME MENU" # Default state if no game is active 

if 'current_game' not in st.session_state or st.button("Back to Menu"):
    category_name = "HOME MENU" 

elif category_name == "HOME MENU":
    # Display Category Grid using columns for nice layout
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("🎲 BOARD GAMES")
        board_opts = ["Tic Tac Toe", "Connect 4", "Checkers", "Othello", 
                      "Gomoku", "Battleship"]
        
        # Create buttons dynamically; each button sets the selected game mode
        for opt in board_opts:
            if st.button(opt):
                category_name = opt

    with col2:
        st.subheader("♟ CHESS")
        # Chess implementation can be added later or use a simplified random bot now.
        # For this version, let's just link it to a stub class or placeholder logic.
        from games.base_game import TicTacToeGame as ChessBotStub # Placeholder mapping
        
        if st.button("Start Chess"): 
             category_name = "Chess" 

        st.divider() 
        
        st.subheader("🃏 CARD GAMES")
        if st.button("Blackjack"):
            category_name = "Blackjack"


# --- 5. Game Execution Logic (Routed by Category Name) ---

if 'game_instance' not in st.session_state:
    st.session_state.game_instance = None
    
# Create the specific game instance based on selected menu item
if category_name == "Tic Tac Toe": 
    try:
        game_cls = TicTacToeGame # Importing from our new base_game.py
        
    except ImportError:
        print("Using placeholder for Tic Tac Toe...") 
        class PlaceholderTTT: 
             def play(self, diff): return 25 if random.random() > 0.6 else -13
            
        game_cls = PlaceholderTTT

elif category_name == "Connect 4":
     try:
         game_cls = Connect4Game
     except ImportError:
         print("Placeholder for Connect 4...") 

# ... Add mappings for others similarly (Checkers, Othello, etc.) ...


st.session_state.game_instance = game_cls() # Initialize the specific game object

# Difficulty selection UI for board games (Standardized selector)
diff = st.selectbox("Difficulty", ["Easy", "Medium", "Hard", "Impossible"])

if st.button(f"Play {category_name} ({diff})"):
    # Call the play method on our instance. Note: We pass difficulty string to TTT/play function if needed.
    try:
        result_amount = st.session_state.game_instance.play(diff) 
        update_wallet(result_amount)
        
        st.success(f"You won! Earned 💰{result_amount} BB")
        
        # Optional: Update streaks here or in a separate helper class later
        
    except Exception as e:
        st.error(f"Game ended with error (or draw): {e}")


elif category_name == "Blackjack":
    bj_ui = BlackjackUI()

    with st.container(border=True): 
        st.markdown("<h2>♠ BLACKJACK ♠</h2>", unsafe_allow_html=True)
        
        col_b1, col_b2 = st.columns(3)
        
        with col_b1:
            available_wagers = [10, 25, 50, 100, 250, 500]
            
            selected_bet = None
            
            # Custom Input Key Safety Check (to avoid overwriting previous input incorrectly if keys change)
            if 'bj_custom' not in st.session_state.wallet: 
                st.session_state.wallet['bj_custom'] = ""

            custom_val = st.text_input("Custom Bet:", key="bj_custom")

            for w in available_wagers:
                if st.button(f"{w} BB", use_container_width=True): 
                    selected_bet = w
            
        with col_b2:
             # Visual Card Representation (Simplified HTML/CSS using emojis as requested)
             dealer_cards_html = "<h3>Dealer:</h3><div class='cards'>🂠 🂡</div>"
             
    # Action Buttons
    action_col1, action_col2 = st.columns(2)
    
    with action_col1:
         hit_btn = st.button("[ HIT ]")
    with action_col2:
         stand_btn = st.button("[ STAND ]")

else:
    st.write("Select a game from the menu above.")


# --- 6. Daily Bonus & Achievements Check (Run on every page load if needed, or before/after games) ---
wallet = st.session_state.wallet

if category_name != "HOME MENU": 
   # Run checks inside each session/game flow to avoid double counting
    
   if wallet['last_bonus_date'] is None:
       today_str = date.today().strftime('%Y-%m-%d')
       
       if 'daily_claimed' not in st.session_state or not st.session_state.daily_claimed:
            # First time bonus claim logic here (e.g., add 250 BB)
             update_wallet(250.0)
             wallet['last_bonus_date'] = today_str
             st.success("Daily Bonus Claimed! (+250 BB)")

# End of Main Logic
