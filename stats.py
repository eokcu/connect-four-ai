import matplotlib.pyplot as plt
import os

class GameStats:
    def __init__(self):
        self.move_times = []
        self.node_counts = []

    def add_move(self, time, nodes):
        self.move_times.append(time)
        self.node_counts.append(nodes)

    def get_summary(self):
        total_moves = len(self.move_times)
        total_time = sum(self.move_times)
        total_nodes = sum(self.node_counts)

        avg_time = total_time / max(1, total_moves)
        avg_nodes = total_nodes / max(1, total_moves)

        return {
            "total_moves": total_moves,
            "total_time": total_time,
            "total_nodes": total_nodes,
            "avg_time": avg_time,
            "avg_nodes": avg_nodes
        }

    def plot_and_save(self, algorithm_name):
        # sonuçlar için klasör oluştur
        if not os.path.exists("results"):
            os.makedirs("results")

        moves = list(range(1, len(self.move_times) + 1))

        # Time Graph
        plt.figure()
        plt.plot(moves, self.move_times)
        plt.title(f"{algorithm_name} - Time per Move")
        plt.xlabel("Move Number")
        plt.ylabel("Time (seconds)")
        plt.grid()

        time_filename = f"results/{algorithm_name}_time.png"
        plt.savefig(time_filename)
        plt.close()

        # Node Graph
        plt.figure()
        plt.plot(moves, self.node_counts)
        plt.title(f"{algorithm_name} - Nodes per Move")
        plt.xlabel("Move Number")
        plt.ylabel("Nodes Expanded")
        plt.grid()

        node_filename = f"results/{algorithm_name}_nodes.png"
        plt.savefig(node_filename)
        plt.close()

        print(f"[INFO] Graphs saved:")
        print(time_filename)
        print(node_filename)