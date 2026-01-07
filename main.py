from agent import RefereeAgent

def main():
    agent = RefereeAgent()

    print(agent.explain_rules())

    while not agent.state.game_over():
        user_input = input(f"Round {agent.state.round} - Enter your move: ")
        response = agent.handle_turn(user_input)
        print(response)

    print("Final Score:")
    print(f"You: {agent.state.user_score}")
    print(f"Bot: {agent.state.bot_score}")
    print(agent.final_result())

if __name__ == "__main__":
    main()
