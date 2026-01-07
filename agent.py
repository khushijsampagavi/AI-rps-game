from tools import validate_move, resolve_round
from state import GameState

class RefereeAgent:
    def __init__(self):
        self.state = GameState()

    def explain_rules(self):
        return (
            "Rules:\n"
            "1. Best of 3 rounds\n"
            "2. Moves: rock, paper, scissors, bomb\n"
            "3. Bomb can be used once\n"
            "4. Bomb beats everything\n"
            "5. Invalid move wastes the round\n"
        )

    def handle_turn(self, user_input):
        valid, result = validate_move(user_input, self.state, "user")

        if not valid:
            self.state.round += 1
            return f"❌ {result}. Round wasted."

        outcome = resolve_round(result, self.state)

        return (
            f"Round {self.state.round - 1}\n"
            f"You played: {outcome['user_move']}\n"
            f"Bot played: {outcome['bot_move']}\n"
            f"Winner: {outcome['winner']}\n"
        )

    def final_result(self):
        if self.state.user_score > self.state.bot_score:
            return "🏆 You win the game!"
        elif self.state.bot_score > self.state.user_score:
            return "🤖 Bot wins the game!"
        else:
            return "🤝 Game is a draw!"
