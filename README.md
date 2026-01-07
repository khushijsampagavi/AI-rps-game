# Rock–Paper–Scissors–Plus AI Referee

This project presents a **stateful AI referee system** for a **Rock–Paper–Scissors–Plus** game, implemented to meet the requirements of the **upliance.ai AI Product Engineer (Conversational Agents)** assignment.

The referee operates through a CLI-based interaction loop, explicitly managing game rules, round progression, and score tracking across the entire game lifecycle.


---

## Game Rules (Summary)

- Best of **3 rounds**
- Valid moves:
  - rock
  - paper
  - scissors
  - bomb
- `bomb` beats all other moves and can be used **once per player**
- `bomb` vs `bomb` results in a draw
- Invalid input **wastes the round**
- The game **ends automatically after 3 rounds**

---

## State Model

The game state is maintained using a dedicated `GameState` class (`state.py`).  
State persists across turns and includes:

- Current round number
- Maximum number of rounds (3)
- User score and bot score
- Bomb usage flags for both players

This ensures that game logic **does not rely on prompt memory alone** and remains deterministic, predictable, and easy to test.

---

## Agent and Tool Design

The system separates responsibilities into clear components:

### Intent Understanding
- User input is captured and normalized in the CLI loop.

### Game Logic (Tools)
Core game logic is implemented using explicit tools in `tools.py`:
- `validate_move` – validates user input and enforces bomb usage constraints
- `resolve_round` – determines the round outcome based on game rules and updates scores

All rule enforcement and state mutation occur inside tools.

### Response Generation
- The main conversational loop (`main.py`) displays:
  - Round number
  - Moves played
  - Round winner
  - Final game result

This design mirrors an **agent–tool interaction pattern**, where the agent coordinates flow while tools handle logic and state changes.

---

## Tradeoffs and Future Improvements

## Tradeoffs
- CLI instead of UI
- Random bot strategy

## Future Improvements
- Smarter bot strategy
- Multiple games per session
- Structured JSON outputs
---

## Running the Project

### Prerequisites
- Python 3.x

### Run Instructions

```bash
python3 main.py
