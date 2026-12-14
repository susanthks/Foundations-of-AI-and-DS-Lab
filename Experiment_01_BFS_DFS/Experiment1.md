# Experiment 01 · Breadth-first and depth-first search

**PCADL407 · Foundations of AI and Data Science Lab · Semester IV**<br>
MET'S School of Engineering, Mala · Department of Artificial Intelligence and Data Science

[PDF manual](Experiment_01_Manual.pdf) · [Editable Word manual](Experiment_01_Manual.docx) · [Jupyter notebook](01_BFS_DFS.ipynb)

## Aim

Implement BFS and DFS on the same directed graph. Compare the order in which locations are visited with the path returned from the campus gate (A) to the lab (G).

```mermaid
flowchart LR
    A[Gate A] --> B[Hall B]
    A --> C[Library C]
    B --> D[Canteen D]
    B --> E[Office E]
    E --> A
    D --> F[Workshop F]
    F --> G[Lab G]
    C --> G
```

## Run the programs

Open a terminal in this folder. The scripts use only the Python standard library and were tested with Python 3.12. On Ubuntu, use `python3` if the `python` command is unavailable.

| Program | Command |
| --- | --- |
| [Breadth-first search](bfs.py) | `python bfs.py` |
| [Depth-first search](dfs.py) | `python dfs.py` |
| [Compare both searches](01_BFS_DFS.py) | `python 01_BFS_DFS.py` |

## Expected output

The [combined output](expected_output.txt) uses the neighbour order shown in the programs.

```text
BFS A B C D E G
Path A C G
DFS A B D F G
Path A B D F G
```

BFS uses a queue and finds a shortest path of two edges. DFS uses a stack and reaches the goal through four edges. Both store parent links to reconstruct the path. Those links also prevent the cycle through E from sending the search back to A.

## Lab exercise

1. Trace the queue and stack after each expansion.
2. Remove C → G and predict both routes before running the programs again.
3. Remove F → G as well. Check that both searches terminate with an empty path.
4. Record your observations and explain why DFS can visit fewer locations while returning a longer route.
