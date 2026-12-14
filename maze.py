from collections import deque
import heapq
import matplotlib.pyplot as plt
import time


# ==========================================
# AI Maze Challenge
# Step 1: Maze Representation
# ==========================================

# Easy Maze
maze1 = [
    [0, 0, 0, 1, 0, 0, 0, 0, 0],
    [1, 1, 0, 1, 0, 1, 1, 1, 0],
    [0, 0, 0, 0, 0, 0, 0, 1, 0],
    [0, 1, 1, 1, 1, 1, 0, 1, 0],
    [0, 0, 0, 0, 0, 1, 0, 0, 0],
    [1, 1, 1, 1, 0, 1, 1, 1, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0]
]

# Hard Maze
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

# Start and Goals
start = (0, 0)
goal1 = (6, 8)
goal2 = (8, 10)


# ==========================================
# Step 2: Display Maze
# ==========================================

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


# ==========================================
# Step 3: Get Valid Neighbors
# ==========================================

def get_neighbors(maze, position):

    row, col = position

    directions = [
        (-1, 0),  # Up
        (1, 0),   # Down
        (0, -1),  # Left
        (0, 1)    # Right
    ]

    neighbors = []

    for dr, dc in directions:

        new_row = row + dr
        new_col = col + dc

        if (0 <= new_row < len(maze) and
                0 <= new_col < len(maze[0])):

            if maze[new_row][new_col] == 0:
                neighbors.append((new_row, new_col))

    return neighbors


# ==========================================
# Step 4: Breadth First Search (BFS)
# ==========================================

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

        neighbors = get_neighbors(maze, current)

        for neighbor in neighbors:

            if neighbor not in visited:

                visited.add(neighbor)
                parent[neighbor] = current
                queue.append(neighbor)

    path = []

    if goal in visited:

        current = goal

        while current != start:
            path.append(current)
            current = parent[current]

        path.append(start)
        path.reverse()

    return path, visited_order


# ==========================================
# Step 5: Depth First Search (DFS)
# ==========================================

def dfs(maze, start, goal):

    stack = [start]
    visited = {start}
    parent = {}
    visited_order = []

    while stack:

        current = stack.pop()
        visited_order.append(current)

        if current == goal:
            break

        neighbors = get_neighbors(maze, current)

        for neighbor in neighbors:

            if neighbor not in visited:

                visited.add(neighbor)
                parent[neighbor] = current
                stack.append(neighbor)

    path = []

    if goal in visited:

        current = goal

        while current != start:
            path.append(current)
            current = parent[current]

        path.append(start)
        path.reverse()

    return path, visited_order


# ==========================================
# Step 6: Uniform Cost Search (UCS)
# ==========================================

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

        neighbors = get_neighbors(maze, current)

        for neighbor in neighbors:

            new_cost = current_cost + 1

            if neighbor not in cost or new_cost < cost[neighbor]:

                cost[neighbor] = new_cost
                parent[neighbor] = current

                heapq.heappush(
                    priority_queue,
                    (new_cost, neighbor)
                )

    path = []

    if goal in visited:

        current = goal

        while current != start:
            path.append(current)
            current = parent[current]

        path.append(start)
        path.reverse()

    return path, visited_order


# ==========================================
# Step 7: Heuristic Function
# ==========================================

def heuristic(position, goal):

    row1, col1 = position
    row2, col2 = goal

    return abs(row1 - row2) + abs(col1 - col2)


# ==========================================
# Step 8: Greedy Best First Search
# ==========================================

def greedy(maze, start, goal):

    priority_queue = [(heuristic(start, goal), start)]
    visited = set()
    parent = {}
    visited_order = []

    while priority_queue:

        _, current = heapq.heappop(priority_queue)

        if current in visited:
            continue

        visited.add(current)
        visited_order.append(current)

        if current == goal:
            break

        neighbors = get_neighbors(maze, current)

        for neighbor in neighbors:

            if neighbor not in visited:

                parent[neighbor] = current

                heapq.heappush(
                    priority_queue,
                    (heuristic(neighbor, goal), neighbor)
                )

    path = []

    if goal in visited:

        current = goal

        while current != start:
            path.append(current)
            current = parent[current]

        path.append(start)
        path.reverse()

    return path, visited_order


# ==========================================
# Step 9: A* Search
# ==========================================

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

        neighbors = get_neighbors(maze, current)

        for neighbor in neighbors:

            new_cost = current_cost + 1

            if neighbor not in cost or new_cost < cost[neighbor]:

                cost[neighbor] = new_cost
                parent[neighbor] = current

                priority = new_cost + heuristic(neighbor, goal)

                heapq.heappush(
                    priority_queue,
                    (priority, new_cost, neighbor)
                )

    path = []

    if goal in visited:

        current = goal

        while current != start:
            path.append(current)
            current = parent[current]

        path.append(start)
        path.reverse()

    return path, visited_order


# ==========================================
# Step 10: Draw Maze
# ==========================================

def draw_maze(maze, start, goal, path, visited_order, title):

    plt.figure(figsize=(9, 7))

    plt.imshow(maze, cmap="binary")

    if visited_order:

        visited_rows = [cell[0] for cell in visited_order]
        visited_cols = [cell[1] for cell in visited_order]

        plt.scatter(
            visited_cols,
            visited_rows,
            color="orange",
            s=60,
            label="Visited"
        )

    if path:

        path_rows = [cell[0] for cell in path]
        path_cols = [cell[1] for cell in path]

        plt.plot(
            path_cols,
            path_rows,
            color="blue",
            linewidth=3,
            label="Path"
        )

    plt.scatter(
        start[1],
        start[0],
        color="green",
        s=150,
        label="Start"
    )

    plt.scatter(
        goal[1],
        goal[0],
        color="red",
        s=150,
        label="Goal"
    )

    plt.title(title)
    plt.legend()
    plt.grid(True)
    plt.show()


# ==========================================
# Step 11: Path Validation
# ==========================================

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


# ==========================================
# Step 12: Run All Algorithms
# ==========================================

def run_maze(maze_name, maze, start, goal):

    print("\n")
    print("=" * 60)
    print(maze_name)
    print("=" * 60)

    display_maze(maze, start, goal)

    print("\nValid neighbors of Start:")
    print(get_neighbors(maze, start))

    results = {}

    # BFS
    start_time = time.time()
    path, visited_order = bfs(maze, start, goal)
    bfs_time = time.time() - start_time

    results["BFS"] = (path, visited_order, bfs_time)

    # DFS
    start_time = time.time()
    dfs_path, dfs_visited_order = dfs(maze, start, goal)
    dfs_time = time.time() - start_time

    results["DFS"] = (dfs_path, dfs_visited_order, dfs_time)

    # UCS
    start_time = time.time()
    ucs_path, ucs_visited_order = ucs(maze, start, goal)
    ucs_time = time.time() - start_time

    results["UCS"] = (ucs_path, ucs_visited_order, ucs_time)

    # Greedy
    start_time = time.time()
    greedy_path, greedy_visited_order = greedy(maze, start, goal)
    greedy_time = time.time() - start_time

    results["Greedy"] = (greedy_path, greedy_visited_order, greedy_time)

    # A*
    start_time = time.time()
    astar_path, astar_visited_order = astar(maze, start, goal)
    astar_time = time.time() - start_time

    results["A*"] = (astar_path, astar_visited_order, astar_time)

    # Print Results
    for name, (path, visited_order, execution_time) in results.items():

        print(f"\n{name} Results:")

        if path:

            print("Path:", path)
            print("Path Length:", len(path))
            print("Visited Nodes:", len(visited_order))
            print("Execution Time:", execution_time, "seconds")

        else:
            print("No path found!")

    # Draw All Algorithms
    for name, (path, visited_order, execution_time) in results.items():

        draw_maze(
            maze,
            start,
            goal,
            path,
            visited_order,
            maze_name + " - " + name
        )

    # Algorithm Comparison
    print("\nAlgorithm Comparison")
    print("-" * 75)

    print(
        f"{'Algorithm':<12} "
        f"{'Path Length':<15} "
        f"{'Visited Nodes':<17} "
        f"{'Execution Time'}"
    )

    print("-" * 75)

    for name, (path, visited_order, execution_time) in results.items():

        print(
            f"{name:<12} "
            f"{len(path):<15} "
            f"{len(visited_order):<17} "
            f"{execution_time:.8f}"
        )

    algorithms = list(results.keys())

    visited_counts = [
        len(results[name][1]) for name in algorithms
    ]

    execution_times = [
        results[name][2] for name in algorithms
    ]

    # Visited Nodes Chart
    plt.figure(figsize=(8, 5))
    plt.bar(algorithms, visited_counts)

    plt.title(maze_name + " - Visited Nodes Comparison")
    plt.xlabel("Algorithm")
    plt.ylabel("Number of Visited Nodes")

    plt.show()

    # Execution Time Chart
    plt.figure(figsize=(8, 5))
    plt.bar(algorithms, execution_times)

    plt.title(maze_name + " - Execution Time Comparison")
    plt.xlabel("Algorithm")
    plt.ylabel("Execution Time (seconds)")

    plt.show()

    # Path Validation
    print("\nPath Validation:")

    for name, (path, visited_order, execution_time) in results.items():

        print(
            name + ":",
            validate_path(maze, path, start, goal)
        )

    return results


# ==========================================
# Step 13: Run Both Mazes
# ==========================================

easy_results = run_maze(
    "Easy Maze",
    maze1,
    start,
    goal1
)

hard_results = run_maze(
    "Hard Maze",
    maze2,
    start,
    goal2
)


# ==========================================
# Step 14: Final Comparison
# ==========================================

print("\n")
print("=" * 75)
print("EASY MAZE VS HARD MAZE")
print("=" * 75)

print(
    f"{'Algorithm':<12}"
    f"{'Easy Path':<12}"
    f"{'Hard Path':<12}"
    f"{'Easy Visited':<15}"
    f"{'Hard Visited':<15}"
)

print("-" * 75)

for name in ["BFS", "DFS", "UCS", "Greedy", "A*"]:

    easy_path = len(easy_results[name][0])
    hard_path = len(hard_results[name][0])

    easy_visited = len(easy_results[name][1])
    hard_visited = len(hard_results[name][1])

    print(
        f"{name:<12}"
        f"{easy_path:<12}"
        f"{hard_path:<12}"
        f"{easy_visited:<15}"
        f"{hard_visited:<15}"
    )

print("\nProject Finished Successfully!")
