import ast
import time
import math
import matplotlib.pyplot as plt
import csv
import os

from game import ConnectFour, PLAYER_PIECE, AI_PIECE
from ai import minimax, alphabeta, DEPTH, reset_node_count, get_node_count


# Oyuncu hamlelerini dosyadan yükle
def load_moves():
    with open("results/player_moves.txt", "r") as f:
        return ast.literal_eval(f.read())


# Oyun tekrarı bir algoritma için
def run_replay(algorithm, moves):
    game = ConnectFour()
    turn = PLAYER_PIECE
    times, nodes_list = [], []
    move_index = 0

    while not game.is_terminal_node() and move_index < len(moves):
        if turn == PLAYER_PIECE:
            col = moves[move_index]
            move_index += 1
            if not game.is_valid_location(col):
                valid = game.get_valid_locations()
                if not valid: break
                col = min(valid, key=lambda x: abs(x - 3))
            row = game.get_next_open_row(col)
            game.drop_piece(row, col, PLAYER_PIECE)
            turn = AI_PIECE
        else:
            reset_node_count()
            start = time.time()
            if algorithm == "Minimax":
                col, _ = minimax(game.board, DEPTH, True)
            elif algorithm == "AlphaBeta":
                col, _ = alphabeta(game.board, DEPTH, -math.inf, math.inf, True, False)
            elif algorithm == "AlphaBeta+MoveOrdering":
                col, _ = alphabeta(game.board, DEPTH, -math.inf, math.inf, True, True)
            
            times.append(time.time() - start)
            nodes_list.append(get_node_count())
            if col is not None and game.is_valid_location(col):
                row = game.get_next_open_row(col)
                game.drop_piece(row, col, AI_PIECE)
            turn = PLAYER_PIECE
    return times, nodes_list


# 3 algoritmayı aynı oyuncu hamleleriyle karşılaştır
def compare_algorithms():
    moves = load_moves()

    algorithms = ["Minimax", "AlphaBeta", "AlphaBeta+MoveOrdering"]
    results = {}

    for algo in algorithms:
        print(f"Running replay for {algo}...")
        times, nodes = run_replay(algo, moves)
        results[algo] = {"times": times, "nodes": nodes}

    return results


# Grafik karşılaştırması
def plot_comparison(results):

    # Time Graph
    plt.figure()

    for algo, data in results.items():
        moves = list(range(1, len(data["times"]) + 1))
        plt.plot(moves, data["times"], label=algo)

    plt.title("Time Comparison (Same Game Replay)")
    plt.xlabel("Move Number")
    plt.ylabel("Time (seconds)")
    plt.legend()
    plt.grid()

    # Node Graph
    plt.figure()

    for algo, data in results.items():
        moves = list(range(1, len(data["nodes"]) + 1))
        plt.plot(moves, data["nodes"], label=algo)

    plt.title("Node Count Comparison (Same Game Replay)")
    plt.xlabel("Move Number")
    plt.ylabel("Nodes Expanded")
    plt.legend()
    plt.grid()

    plt.show()

# Tablo özeti için ortalama hesaplama
def compute_averages(results):
    summary = {}

    for algo, data in results.items():
        times = data["times"]
        nodes = data["nodes"]

        avg_time = sum(times) / max(1, len(times))
        avg_nodes = sum(nodes) / max(1, len(nodes))

        summary[algo] = {
            "avg_time": avg_time,
            "avg_nodes": avg_nodes
        }

    return summary

# Tablo özeti yazdır
def print_table(summary):
    print("\n=== PERFORMANCE TABLE ===\n")
    print(f"{'Algorithm':<25}{'Avg Time (s)':<15}{'Avg Nodes':<15}")
    print("-" * 55)

    for algo, data in summary.items():
        print(f"{algo:<25}{round(data['avg_time'],5):<15}{int(data['avg_nodes']):<15}")


# CSV kaydet
def save_csv(summary):
    if not os.path.exists("results"):
        os.makedirs("results")

    filename = "results/performance_summary.csv"

    with open(filename, mode="w", newline="") as file:
        writer = csv.writer(file)

        # header
        writer.writerow(["Algorithm", "Avg Time (s)", "Avg Nodes"])

        # data
        for algo, data in summary.items():
            writer.writerow([
                algo,
                round(data["avg_time"], 5),
                int(data["avg_nodes"])
            ])

    print(f"\n[INFO] CSV saved: {filename}")


if __name__ == "__main__":
    results = compare_algorithms()
    
    summary = compute_averages(results)
    save_csv(summary)
    print_table(summary)

    plot_comparison(results)