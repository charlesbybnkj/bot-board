import streamlit as st
from datetime import date, timedelta
import random

# --- 1. Dynamic Import Helper for Games ---
try:
    from games.base_game import TicTacToeGame, Connect4Game, CheckersGame, OthelloGame, GomokuGame, BattleshipGame, ChessBotGame
    
except ImportError:
    # Fallback if you haven't created the 'games' folder yet in GitHub
    print("Loading default placeholder board games...")
    class BaseBoardGame: pass 
    class TicTacToeGame(BaseBoardGame): pass 
    class Connect4Game(BaseBoardGame): pass 
    # Add others as needed; they will be placeholders until you create their files

from games.blackjack_logic import BlackjackUI

# --- 2. Persistent Wallet Initialization (Session State) ---
if 'wallet' not in st.session_state:
    st.session_state.wallet = {
        "balance": 1000.0,      # Starting BB
        "total_earned": 0.0,    
        "total_lost": 0.0,      
        "biggest_win": 0.0,     
        
        "streak": 0,            
        "best_streak": 0,       
        
        "games_played_normal": 0, 
        
        # Daily Bonus Tracker (YYYY-MM-DD format string to persist across session refreshes if needed)
        "last_bonus_date": None  
    }

# Helper Function: Update Wallet Balance Safely
def update_wallet(amount):
    wallet = st.session_state.wallet
    
    new_balance = wallet["balance"] + amount
    
    # Track Totals (Earned/Lost)
    if amount > 0:
        wallet["total_earned"] += abs(amount)
        # Check for biggest win ever in any game type
        if amount > wallet["biggest_win"]:
            wallet["biggest_win"] = amount
            
    elif amount < 0:
        wallet["total_lost"] += abs(amount)
    
    # Streak Logic (Simple Increment/Decrement based on outcome passed or inferred later, 
    # but here we assume 'amount' reflects a net change. For streaks specifically tracked separately, add logic inside caller.)

# Helper: Track Specific Game Stats (Optional detailed tracking per game type)
def update_normal_game_stats(game_type_name, won):
    st.session_state.wallet['games_played_normal'] += 1
    if won:
         pass # Could track specific win counts per game if needed in future

# --- 3. UI Header & Wallet Display ---
st.set_page_config(page_title="BOT BOARD", layout="wide")

st.title("BOT BOARD\nBeat the bots. Build your balance.")

wallet = st.session_state.wallet
col_c1, col_c2, col_c3 = st.columns([4, 1, 4])
with col_c2:
    display_bal = f"{int(wallet['balance']):,} BB" 
    st.markdown(f"**💰 {display_bal}**", unsafe_allow_html=True)

st.divider()


# --- 4. Main Menu Categories (Grid Layout) ---
category_name = "HOME MENU" # Default state if no game is active and user hasn't selected yet

if 'current_game' not in st.session_state or st.button("Back to Menu"):
    category_name = "HOME MENU" 

elif category_name == "HOME MENU":
    # Display Category Grid using columns for nice layout
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("🎲 BOARD GAMES")
        board_opts = ["Tic Tac Toe", "Connect 4", "Checkers", "Othello", 
                      "Gomoku", "Battleship"]
        
        for opt in board_opts:
            if st.button(opt):
                category_name = opt

    with col2:
        st.subheader("♟ CHESS")
        if st.button("Start Chess"):
             category_name = "Chess"

        st.divider() # Visual separation
        
        st.subheader("🃏 CARD GAMES")
        if st.button("Blackjack"):
            category_name = "Blackjack"


# --- 5. Game Execution Logic (Routed by Category Name) ---
if 'game_instance' not in st.session_state:
    st.session_state.game_instance = None
    
if category_name == "Tic Tac Toe": 
    game_cls = TicTacToeGame # Placeholder import works from earlier block or dynamic loading
    
elif category_name == "Connect 4":
    game_cls = Connect4Game

# ... Add mappings for others similarly (Checkers, Othello, etc.) ...

st.session_state.game_instance = game_cls() 

# Difficulty selection UI for board games
diff = st.selectbox("Difficulty", ["Easy", "Medium", "Hard", "Impossible"])

if st.button(f"Play {category_name} ({diff})"):
    # Simulate a round call (In real code, you'd do: result = game_obj.play(diff))
    # For this demo structure, let's assume we get a reward amount from the play function
    
    # Mocking a win/loss outcome with random chance for demonstration of flow
    is_win = random.random() > 0.5 
    if category_name == "Tic Tac Toe":
        base_rewards = {"easy": 25, "medium": 50, "hard": 100}
        reward_amount = base_rewards.get(diff, 25) if is_win else -reward_amount // 2 # Slight loss on lose? Prompt says no auto-loss unless specific rule. Let's stick to prompt: only reward ON WIN.
        
        update_wallet(reward_amount * (1 if is_win else 0))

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
