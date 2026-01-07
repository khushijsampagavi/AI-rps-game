import tkinter as tk
from agent import RefereeAgent

class RPSUI:
    def __init__(self, root):
        self.agent = RefereeAgent()
        self.root = root
        self.root.title("Rock Paper Scissors Plus")

        # Rules
        self.rules_label = tk.Label(
            root,
            text=self.agent.explain_rules(),
            justify="left",
            font=("Arial", 10)
        )
        self.rules_label.pack(pady=10)

        # Output area
        self.output = tk.Label(
            root,
            text="Click a button to start the game",
            font=("Arial", 11),
            justify="left"
        )
        self.output.pack(pady=10)

        # Buttons
        self.button_frame = tk.Frame(root)
        self.button_frame.pack()

        for move in ["rock", "paper", "scissors", "bomb"]:
            btn = tk.Button(
                self.button_frame,
                text=move.upper(),
                width=12,
                command=lambda m=move: self.play_move(m)
            )
            btn.pack(side=tk.LEFT, padx=5)

    def play_move(self, move):
        if self.agent.state.game_over():
            return

        response = self.agent.handle_turn(move)

        if self.agent.state.game_over():
            response += (
                "\n\nFinal Score\n"
                f"You: {self.agent.state.user_score}\n"
                f"Bot: {self.agent.state.bot_score}\n"
                f"{self.agent.final_result()}"
            )

        self.output.config(text=response)
