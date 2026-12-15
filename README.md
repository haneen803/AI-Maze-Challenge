# AI Maze Challenge

## 1. Project Overview

AI Maze Challenge is an Artificial Intelligence project developed using Python.

The project aims to find a valid path from a starting point to a goal inside a maze using different AI search algorithms.

The system visualizes the search process and compares the performance of five algorithms using path length, visited nodes, and execution time.

## 2. Team Information

- Discussion Number: 77
- Team Leader Seat Number: 2099123

### Team Members

1. Basmala Khaled Hassan Hassan Eleraky — 2024685
2. Haneen Hazem Refaat Mohamed Abu Otman — 2024076
3. Donia Mohamed Ramadan El Saeed Abdel Khalek — 2024083
4. Aya Ayman Helmy Abu Salem — 2024057

## 3. Problem Description

Finding a valid path from the starting point to the goal in a maze can be challenging, especially when the maze contains obstacles.

Our project solves this problem using AI search algorithms.

The maze is represented as a two-dimensional grid:

- 0 represents a free cell.
- 1 represents a wall.
- S represents the starting point.
- G represents the goal.

The algorithms can move in four directions:

- Up
- Down
- Left
- Right

Each movement has a cost of 1.

The project includes two different mazes:

- Easy Maze (7 × 9), Start = (0, 0), Goal = (6, 8)
- Hard Maze (9 × 11), Start = (0, 0), Goal = (8, 10)

## 4. AI Search Algorithms

The project implements five search algorithms. All of them return the final path and the list of visited nodes in the order they were expanded. A helper function (`build_path`) rebuilds the path from the parent dictionary.

### 4.1 Breadth First Search (BFS)

BFS explores the maze level by level using a Queue.

It finds the shortest path when all movements have equal cost.

### 4.2 Depth First Search (DFS)

DFS explores one path as deeply as possible before backtracking, using a Stack.

A node is marked as visited when it is removed (popped) from the stack, which follows the standard DFS behavior.

It can find a valid path, but it does not guarantee the shortest path.

### 4.3 Uniform Cost Search (UCS)

UCS expands the node with the lowest accumulated path cost using a Priority Queue.

It finds the least-cost path.

### 4.4 Greedy Best First Search

Greedy selects the next node based on its estimated distance to the goal using a heuristic function.

The parent of each node is stored together with the node inside the priority queue, so the final path is always consistent.

It may reach the goal with fewer visited nodes, but it does not guarantee the shortest path.

### 4.5 A* Search

A* combines the actual cost and the estimated cost to reach the goal.

It uses the following evaluation function:

f(n) = g(n) + h(n)

Where:

- g(n) is the actual cost from the start node.
- h(n) is the estimated cost to the goal.

With the Manhattan heuristic and equal movement costs, A* can find an optimal path in this maze problem.

## 5. Heuristic Function

The project uses Manhattan Distance as the heuristic function.

h(n) = |row1 - row2| + |col1 - col2|

It calculates the estimated distance between the current position and the goal, assuming movement in four directions.

## 6. Performance Evaluation

The algorithms are compared using the following metrics:

- **Path Length (Nodes):** Number of cells in the final path, including the start and goal.
- **Path Steps:** Number of moves in the final path. Path Steps = Path Length - 1.
- **Visited Nodes:** Number of nodes expanded by the algorithm.
- **Execution Time:** Time taken by the algorithm to find a path, measured using `time.perf_counter()`.

## 7. Experimental Results

### 7.1 Easy Maze Results

| Algorithm | Path Length (Nodes) | Path Steps | Visited Nodes |
| --------- | ------------------: | ---------: | ------------: |
| BFS       |                  15 |         14 |            34 |
| DFS       |                  19 |         18 |            23 |
| UCS       |                  15 |         14 |            34 |
| Greedy    |                  15 |         14 |            15 |
| A*        |                  15 |         14 |            15 |

### 7.2 Hard Maze Results

| Algorithm | Path Length (Nodes) | Path Steps | Visited Nodes |
| --------- | ------------------: | ---------: | ------------: |
| BFS       |                  21 |         20 |            44 |
| DFS       |                  21 |         20 |            45 |
| UCS       |                  21 |         20 |            45 |
| Greedy    |                  23 |         22 |            23 |
| A*        |                  21 |         20 |            24 |

### 7.3 Execution Time

The following values were recorded during one project run.

**Easy Maze:**

| Algorithm | Execution Time (seconds) |
| --------- | -----------------------: |
| BFS       |               0.00005285 |
| DFS       |               0.00003734 |
| UCS       |               0.00005815 |
| Greedy    |               0.00010156 |
| A*        |               0.00004701 |

**Hard Maze:**

| Algorithm | Execution Time (seconds) |
| --------- | -----------------------: |
| BFS       |               0.00006388 |
| DFS       |               0.00006129 |
| UCS       |               0.00009996 |
| Greedy    |               0.00003909 |
| A*        |               0.00003962 |

Execution times are very small and change from one run to another depending on the computer and the execution conditions. Therefore, the number of visited nodes is a more reliable metric for comparing the algorithms.

### 7.4 Easy Maze vs Hard Maze

| Algorithm | Easy Steps | Hard Steps | Easy Visited | Hard Visited |
| --------- | ---------: | ---------: | -----------: | -----------: |
| BFS       |         14 |         20 |           34 |           44 |
| DFS       |         18 |         20 |           23 |           45 |
| UCS       |         14 |         20 |           34 |           45 |
| Greedy    |         14 |         22 |           15 |           23 |
| A*        |         14 |         20 |           15 |           24 |

## 8. Results Analysis

Based on the experiments:

- BFS found the shortest path in both mazes.
- UCS found the shortest path in both mazes. Since all moves cost 1, it behaves like BFS.
- DFS found valid paths in both mazes. Its path was longer in the easy maze (18 steps instead of 14), and it visited more nodes than BFS in the hard maze (45 instead of 44).
- Greedy visited the fewest nodes in both mazes, but it did not find the shortest path in the hard maze (22 steps instead of 20).
- A* found the shortest path in both mazes while expanding fewer nodes than BFS and UCS (15 vs 34 in the easy maze and 24 vs 44/45 in the hard maze).

The results demonstrate that visiting fewer nodes does not always mean finding the shortest path, and that A* gives the best balance between path quality and search effort.

## 9. Path Validation

A validation function was implemented to check that:

- The path starts at the correct starting point.
- The path ends at the goal.
- The path does not pass through walls.
- Each movement is between two adjacent cells.

All 10 validation results (5 algorithms × 2 mazes) were True.

## 10. Visualization

The project uses Matplotlib to visualize:

- The maze structure.
- Visited nodes.
- The final path.
- The starting point.
- The goal.

For each maze, one figure shows the results of all five algorithms side by side, with the number of steps and visited nodes in each title.

A second figure shows the comparison charts for:

- Visited Nodes.
- Execution Time.

All figures are saved automatically as PNG images in the `output_images` folder:

- `easy_maze_algorithms.png`
- `easy_maze_comparison.png`
- `hard_maze_algorithms.png`
- `hard_maze_comparison.png`

## 11. Technologies Used

- Python 3
- Matplotlib
- Collections (deque)
- Heapq
- Time
- OS

## 12. Project Structure

```text
project-folder/
├── maze_solver.py      # Main program (mazes, algorithms, visualization)
├── README.md           # Project documentation
└── output_images/      # Generated figures (created automatically)
```

## 13. How to Run the Project

1. Install Python 3.
2. Install Matplotlib:

```bash
pip install matplotlib
```

3. Open the project folder in Visual Studio Code.
4. Open the terminal.
5. Run the following command:

```bash
python maze_solver.py
```

6. The program runs both mazes automatically, prints the results in the terminal, and saves the figures in the `output_images` folder.
7. Two figure windows appear after each maze (the algorithms figure and the comparison figure). Close them to continue to the next maze.

## 14. Conclusion

AI Maze Challenge demonstrates how different AI search algorithms solve maze problems.

The experimental results show that different algorithms have different behaviors in terms of path length, visited nodes, and execution time.

A* provided a good balance between finding the shortest path and reducing the number of expanded nodes in both mazes.

The project helped us understand and compare different AI search techniques through practical implementation and visualization.
