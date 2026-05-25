# Connect Four AI – Search Algorithm Performance Analysis

An AI-powered implementation of the classic **Connect Four** game developed as part of an undergraduate **Artificial Intelligence** course project.

The project focuses on implementing and comparing classical search algorithms used in game-playing AI, including **Minimax**, **Alpha-Beta Pruning**, and **Move Ordering** techniques. It also includes performance analysis based on **decision time** and **expanded node count**, along with a replay-based evaluation framework for fair comparison.

## Features

- 🎮 Playable **Connect Four GUI**
- 🤖 AI opponent using:
  - **Minimax**
  - **Alpha-Beta Pruning**
  - **Alpha-Beta + Move Ordering**
- 📊 Performance tracking:
  - Move decision time
  - Expanded node count
- 📈 Automatic graph generation
- 🔁 Replay-based evaluation for fair algorithm comparison
- 📄 CSV export for performance summaries

---

## Project Structure

```text
.
├── main.py                  # Starts the Connect Four game application
├── ai.py                    # AI algorithms implementation
├── game.py                  # Game logic and board operations
├── gui.py                   # Tkinter-based graphical interface
├── stats.py                 # Performance tracking, graph generation, and reporting
├── replay_experiment.py     # Replay-based algorithm comparison
├── results/                 # Generated graphs and CSV files
└── README.md
```

---

## Algorithms

### Minimax
A classical adversarial search algorithm where the AI maximizes its score while assuming the opponent plays optimally.

### Alpha-Beta Pruning
An optimized version of Minimax that reduces unnecessary node exploration by pruning branches that cannot influence the final decision.

### Move Ordering
An enhancement over Alpha-Beta pruning where promising moves are evaluated first to improve pruning efficiency.

---

## Heuristic Evaluation

Since exploring the full game tree is computationally infeasible, the AI evaluates board states using a heuristic scoring function based on:

- Center column preference
- Consecutive piece formations
- Offensive opportunities
- Defensive blocking against opponent threats

This allows the AI to make competitive decisions within limited search depth.

---

## Performance Evaluation

The project measures:

- **Decision Time** → Time required for the AI to compute a move
- **Expanded Nodes** → Number of nodes explored during search

To ensure a fair comparison between algorithms, a **replay-based evaluation system** is implemented.

The player's moves are recorded during gameplay and replayed across different algorithms under identical conditions.

Generated outputs include:

- Time comparison graphs
- Node expansion graphs
- CSV performance summary

Example outputs:

```text
results/
├── time_comparison.png
├── node_comparison.png
└── performance_summary.csv
```

---

## Installation

Clone the repository:

```bash
git clone https://github.com/eokcu/connect-four-ai.git
cd connect-four-ai
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the game:

```bash
python main.py
```

Run replay-based performance comparison:

```bash
python replay_experiment.py
```

---

## Technologies Used

- Python
- Tkinter
- NumPy
- Matplotlib

---

## Learning Outcomes

This project helped reinforce concepts related to:

- Adversarial Search
- Game Tree Exploration
- Heuristic Evaluation Functions
- Alpha-Beta Optimization
- Algorithm Performance Benchmarking

---

## Future Improvements

Possible future enhancements include:

- Iterative Deepening Search
- Monte Carlo Tree Search (MCTS)
- Reinforcement Learning-based agents

---