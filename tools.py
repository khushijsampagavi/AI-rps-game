import random
from constants import VALID_MOVES, WIN_MAP
from state import GameState

def validate_move(move: str, state: GameState, player: str):
    move = move.lower().strip()

    if move not in VALID_MOVES:
        return False, "Invalid move"

    if move == "bomb":
        if player == "user" and state.user_bomb_used:
            return False, "User bomb already used"
        if player == "bot" and state.bot_bomb_used:
            return False, "Bot bomb already used"

    return True, move


def resolve_round(user_move: str, state: GameState):
    bot_move = random.choice(list(VALID_MOVES))

    # Track bomb usage
    if user_move == "bomb":
        state.user_bomb_used = True
    if bot_move == "bomb":
        state.bot_bomb_used = True

    # Decide outcome
    if user_move == bot_move:
        winner = "draw"
    elif user_move == "bomb":
        winner = "user"
    elif bot_move == "bomb":
        winner = "bot"
    elif (user_move, bot_move) in WIN_MAP:
        winner = "user"
    else:
        winner = "bot"

    # Update scores
    if winner == "user":
        state.user_score += 1
    elif winner == "bot":
        state.bot_score += 1

    state.round += 1

    return {
        "user_move": user_move,
        "bot_move": bot_move,
        "winner": winner
    }
