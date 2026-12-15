from collections import deque
import heapq
import os
import time

import matplotlib.pyplot as plt


maze1 = [
    [0, 0, 0, 1, 0, 0, 0, 0, 0],
    [1, 1, 0, 1, 0, 1, 1, 1, 0],
    [0, 0, 0, 0, 0, 0, 0, 1, 0],
    [0, 1, 1, 1, 1, 1, 0, 1, 0],
    [0, 0, 0, 0, 0, 1, 0, 0, 0],
    [1, 1, 1, 1, 0, 1, 1, 1, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0]
]

maze2 = [
    [0, 0, 1, 0, 0, 0, 1, 0, 0, 0, 0],
    [1, 0, 1, 0, 1, 0, 1, 0, 1, 1, 0],
    [0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0],
    [0, 1, 1, 1, 1, 1, 1, 1, 0, 1, 0],
    [0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0],
    [1, 1, 1, 1, 1, 1, 0, 1, 1, 1, 0],
    [0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0],
    [0, 1, 1, 1, 0, 1, 1, 1, 1, 1, 0],
    [0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0]
]


start = (0, 0)
goal1 = (6, 8)
goal2 = (8, 10)


OUTPUT_DIR = "output_images"


def display_maze(maze, start, goal):
    for row in range(len(maze)):
        for col in range(len(maze[row])):
            if (row, col) == start:
                print("S", end=" ")
            elif (row, col) == goal:
                print("G", end=" ")
            elif maze[row][col] == 1:
                print("#", end=" ")
            else:
                print(".", end=" ")
        print()


def get_neighbors(maze, position):
    row, col = position

    directions = [
        (-1, 0),
        (1, 0),
        (0, -1),
        (0, 1)
    ]

    neighbors = []

    for dr, dc in directions:
        new_row = row + dr
        new_col = col + dc

        if 0 <= new_row < len(maze) and 0 <= new_col < len(maze[0]):
            if maze[new_row][new_col] == 0:
                neighbors.append((new_row, new_col))

    return neighbors


def build_path(parent, start, goal, found):
    if not found:
        return []

    path = []
    current = goal

    while current != start:
        path.append(current)
        current = parent[current]

    path.append(start)
    path.reverse()
    return path


def bfs(maze, start, goal):
    queue = deque([start])
    visited = {start}
    parent = {}
    visited_order = []

    while queue:
        current = queue.popleft()
        visited_order.append(current)

        if current == goal:
            break

        for neighbor in get_neighbors(maze, current):
            if neighbor not in visited:
                visited.add(neighbor)
                parent[neighbor] = current
                queue.append(neighbor)

    return build_path(parent, start, goal, goal in visited_order), visited_order


def dfs(maze, start, goal):
    stack = [(start, None)]
    visited = set()
    parent = {}
    visited_order = []

    while stack:
        current, par = stack.pop()

        if current in visited:
            continue

        visited.add(current)
        visited_order.append(current)

        if par is not None:
            parent[current] = par

        if current == goal:
            break

        for neighbor in reversed(get_neighbors(maze, current)):
            if neighbor not in visited:
                stack.append((neighbor, current))

    return build_path(parent, start, goal, goal in visited), visited_order


def ucs(maze, start, goal):
    priority_queue = [(0, start)]
    visited = set()
    parent = {}
    cost = {start: 0}
    visited_order = []

    while priority_queue:
        current_cost, current = heapq.heappop(priority_queue)

        if current in visited:
            continue

        visited.add(current)
        visited_order.append(current)

        if current == goal:
            break

        for neighbor in get_neighbors(maze, current):
            new_cost = current_cost + 1

            if neighbor not in cost or new_cost < cost[neighbor]:
                cost[neighbor] = new_cost
                parent[neighbor] = current
                heapq.heappush(priority_queue, (new_cost, neighbor))

    return build_path(parent, start, goal, goal in visited), visited_order


def heuristic(position, goal):
    row1, col1 = position
    row2, col2 = goal
    return abs(row1 - row2) + abs(col1 - col2)


def greedy(maze, start, goal):
    priority_queue = [(heuristic(start, goal), start, None)]
    visited = set()
    parent = {}
    visited_order = []

    while priority_queue:
        _, current, par = heapq.heappop(priority_queue)

        if current in visited:
            continue

        visited.add(current)
        visited_order.append(current)

        if par is not None:
            parent[current] = par

        if current == goal:
            break

        for neighbor in get_neighbors(maze, current):
            if neighbor not in visited:
                heapq.heappush(
                    priority_queue,
                    (heuristic(neighbor, goal), neighbor, current)
                )

    return build_path(parent, start, goal, goal in visited), visited_order


def astar(maze, start, goal):
    priority_queue = [(heuristic(start, goal), 0, start)]
    visited = set()
    parent = {}
    cost = {start: 0}
    visited_order = []

    while priority_queue:
        _, current_cost, current = heapq.heappop(priority_queue)

        if current in visited:
            continue

        visited.add(current)
        visited_order.append(current)

        if current == goal:
            break

        for neighbor in get_neighbors(maze, current):
            new_cost = current_cost + 1

            if neighbor not in cost or new_cost < cost[neighbor]:
                cost[neighbor] = new_cost
                parent[neighbor] = current
                priority = new_cost + heuristic(neighbor, goal)
                heapq.heappush(
                    priority_queue,
                    (priority, new_cost, neighbor)
                )

    return build_path(parent, start, goal, goal in visited), visited_order


def draw_maze(ax, maze, start, goal, path, visited_order, title):
    ax.imshow(maze, cmap="binary")

    if visited_order:
        ax.scatter(
            [c[1] for c in visited_order],
            [c[0] for c in visited_order],
            color="orange", s=40, label="Visited"
        )

    if path:
        ax.plot(
            [c[1] for c in path],
            [c[0] for c in path],
            color="blue", linewidth=2.5, label="Path"
        )

    ax.scatter(start[1], start[0], color="green", s=110, label="Start", zorder=3)
    ax.scatter(goal[1], goal[0], color="red", s=110, label="Goal", zorder=3)

    ax.set_title(title, fontsize=10)
    ax.set_xticks(range(len(maze[0])))
    ax.set_yticks(range(len(maze)))
    ax.tick_params(labelsize=7)
    ax.grid(True, alpha=0.3)


def validate_path(maze, path, start, goal):
    if not path:
        return False

    if path[0] != start or path[-1] != goal:
        return False

    for row, col in path:
        if maze[row][col] != 0:
            return False

    for i in range(len(path) - 1):
        row1, col1 = path[i]
        row2, col2 = path[i + 1]

        if abs(row1 - row2) + abs(col1 - col2) != 1:
            return False

    return True


def run_maze(maze_name, maze, start, goal):
    print("\n")
    print("=" * 60)
    print(maze_name)
    print("=" * 60)

    display_maze(maze, start, goal)

    print("\nValid neighbors of Start:")
    print(get_neighbors(maze, start))

    algorithms_to_run = {
        "BFS": bfs,
        "DFS": dfs,
        "UCS": ucs,
        "Greedy": greedy,
        "A*": astar,
    }

    results = {}

    for name, func in algorithms_to_run.items():
        t0 = time.perf_counter()
        path, visited_order = func(maze, start, goal)
        elapsed = time.perf_counter() - t0
        results[name] = (path, visited_order, elapsed)

    for name, (path, visited_order, execution_time) in results.items():
        print(f"\n{name} Results:")

        if path:
            print("Path:", path)
            print("Path Length (nodes):", len(path))
            print("Path Cost (steps):", len(path) - 1)
            print("Visited Nodes:", len(visited_order))
            print(f"Execution Time: {execution_time:.8f} seconds")
        else:
            print("No path found!")

    print("\nAlgorithm Comparison")
    print("-" * 80)
    print(
        f"{'Algorithm':<12} "
        f"{'Path Nodes':<12} "
        f"{'Path Steps':<12} "
        f"{'Visited Nodes':<15} "
        f"{'Execution Time (s)'}"
    )
    print("-" * 80)

    for name, (path, visited_order, execution_time) in results.items():
        nodes = len(path) if path else "No path"
        steps = len(path) - 1 if path else "No path"
        print(
            f"{name:<12} "
            f"{str(nodes):<12} "
            f"{str(steps):<12} "
            f"{len(visited_order):<15} "
            f"{execution_time:.8f}"
        )

    print("\nPath Validation:")
    for name, (path, visited_order, execution_time) in results.items():
        print(f"{name}: {validate_path(maze, path, start, goal)}")

    os.makedirs(OUTPUT_DIR, exist_ok=True)
    file_prefix = maze_name.lower().replace(" ", "_")

    fig, axes = plt.subplots(2, 3, figsize=(16, 9))
    axes = axes.flatten()

    for ax, (name, (path, visited_order, _)) in zip(axes, results.items()):
        steps = len(path) - 1 if path else "-"
        title = f"{name} | steps: {steps} | visited: {len(visited_order)}"
        draw_maze(ax, maze, start, goal, path, visited_order, title)

    axes[0].legend(loc="upper right", fontsize=7)
    axes[-1].axis("off")
    fig.suptitle(maze_name + " - Algorithms", fontsize=14)
    fig.tight_layout()
    fig.savefig(os.path.join(OUTPUT_DIR, file_prefix + "_algorithms.png"), dpi=150)

    names = list(results.keys())
    visited_counts = [len(results[n][1]) for n in names]
    execution_times = [results[n][2] for n in names]

    fig2, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))

    ax1.bar(names, visited_counts, color="orange")
    ax1.set_title("Visited Nodes")
    ax1.set_xlabel("Algorithm")
    ax1.set_ylabel("Number of Visited Nodes")

    ax2.bar(names, execution_times, color="steelblue")
    ax2.set_title("Execution Time")
    ax2.set_xlabel("Algorithm")
    ax2.set_ylabel("Seconds")

    fig2.suptitle(maze_name + " - Comparison")
    fig2.tight_layout()
    fig2.savefig(os.path.join(OUTPUT_DIR, file_prefix + "_comparison.png"), dpi=150)

    plt.show()

    return results


def main():
    easy_results = run_maze("Easy Maze", maze1, start, goal1)
    hard_results = run_maze("Hard Maze", maze2, start, goal2)

    print("\n")
    print("=" * 75)
    print("EASY MAZE VS HARD MAZE")
    print("=" * 75)

    print(
        f"{'Algorithm':<12}"
        f"{'Easy Steps':<13}"
        f"{'Hard Steps':<13}"
        f"{'Easy Visited':<15}"
        f"{'Hard Visited':<15}"
    )
    print("-" * 75)

    for name in ["BFS", "DFS", "UCS", "Greedy", "A*"]:
        easy_path = easy_results[name][0]
        hard_path = hard_results[name][0]

        easy_steps = len(easy_path) - 1 if easy_path else "No path"
        hard_steps = len(hard_path) - 1 if hard_path else "No path"

        print(
            f"{name:<12}"
            f"{str(easy_steps):<13}"
            f"{str(hard_steps):<13}"
            f"{len(easy_results[name][1]):<15}"
            f"{len(hard_results[name][1]):<15}"
        )

    print("\nProject Finished Successfully!")


if __name__ == "__main__":
    main()
