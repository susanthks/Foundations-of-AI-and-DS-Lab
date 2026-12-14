# Foundations of AI and Data Science Lab

**PCADL407 · B.Tech Semester IV · MET'S School of Engineering, Mala**<br>
Department of Artificial Intelligence and Data Science

This lab covers 12 Python experiments. You’ll start by finding routes through a graph, build a small rule-based expert system, then analyse numerical data and discover patterns in shopping baskets.

> **Repository status:** This repository currently contains the course guide and [licence](LICENSE). The lab manual, Python solutions, notebooks and CSV datasets are not included in this checkout.

## Course details

| Item | Details |
| --- | --- |
| Practical hours | 3 per week |
| Credits | 2 |
| Prerequisites | PCAIT302, PBADT304 |
| Continuous Internal Evaluation (CIE) | 50 marks |
| End Semester Examination (ESE) | 50 marks |
| Practical exam duration | 2 hours 30 minutes |

## Experiments

The examples below follow the lab manual. Use the final column to check your work before submitting each experiment.

### Search, reasoning and knowledge representation

| No. | Experiment | What to demonstrate |
| --- | --- | --- |
| 01 | Breadth-first search (BFS) and depth-first search (DFS) | Trace the queue and stack on the same campus map. Distinguish traversal order from the route to the goal. |
| 02 | A* search | Find a least-cost route and show how the path cost and heuristic determine which junction is explored next. |
| 03 | Constraint satisfaction using backtracking | Solve N-Queens, show a failed placement and explain how the previous state is restored. |
| 04 | Alpha-beta pruning | Compare the optimal move and number of visited nodes with plain minimax. |
| 05 | Hill climbing | Run the same objective from two starting points and check whether both reach the global maximum. |
| 06 | Propositional logic and inference | Trace an eligibility decision using forward and backward chaining. Distinguish false statements from unknown ones. |
| 07 | Knowledge representation | Combine a semantic network, frames and production rules to explain an animal classification. |

### Data analysis and machine learning

| No. | Experiment | What to demonstrate |
| --- | --- | --- |
| 08 | Correlation analysis | Read a CSV file, compare Pearson and Spearman correlations, and interpret a heatmap and scatter plot. |
| 09 | Principal component analysis (PCA) | Compute the covariance matrix and select the fewest components that retain at least 95% of the variance in the standardized Iris data. |
| 10 | Apriori | Find frequent itemsets and interpret support, confidence and lift for a market basket rule. |
| 11 | FP-Growth | Construct an FP-tree and compare its frequent itemsets and support values with Apriori using the same baskets and threshold. |
| 12 | K-Means clustering | Compare cluster counts using the elbow plot and silhouette scores. Interpret the centres in the original units. |

## Set up Python

The companion programs were tested with Python 3.12. Experiments 1–7 use the Python standard library. For experiments 8–12, use the packages listed below.

If you have the separate program ZIP, extract it and open a terminal in the folder containing `requirements.txt`. If you are writing your own solutions, open your project folder instead.

### 1. Create a virtual environment

**Windows (Command Prompt)**

```bat
py -3.12 -m venv .venv
.venv\Scripts\activate.bat
```

**Ubuntu or macOS (Bash or Zsh)**

```bash
python3.12 -m venv .venv
source .venv/bin/activate
```

### 2. Install dependencies

With the companion package, install its tested versions.

```bash
python -m pip install -r requirements.txt
```

For an independent implementation without a requirements file, install the same versions directly.

```bash
python -m pip install numpy==2.3.5 pandas==2.2.3 scipy==1.17.0 matplotlib==3.10.8 seaborn==0.13.2 scikit-learn==1.8.0 mlxtend==0.23.4
```

### 3. Run an experiment

From the extracted companion folder, run the first example.

```bash
python 01_BFS_DFS.py
```

For the supplied campus graph, the expected output is:

```text
BFS A B C D E G
Path A C G
DFS A B D F G
Path A B D F G
```

BFS visits more locations before reaching G, yet its route uses only two edges. Trace the parent links from G back to A to see why.

To work in Jupyter, run the following commands and open the corresponding `.ipynb` file.

```bash
python -m pip install notebook
python -m notebook
```

## Datasets in the companion package

Keep the `datasets/` folder beside the scripts and notebooks.

| File | Experiments | Contents |
| --- | --- | --- |
| `datasets/student_performance.csv` | 08 | 24 synthetic student records with study time, attendance and marks |
| `datasets/iris.csv` | 09, 12 | 150 Iris observations with four measurements in centimetres |
| `datasets/transactions.csv` | 10, 11 | 15 synthetic retail baskets |
| `datasets/large.csv` | 11 | 10,000 synthetic baskets for comparing mining time |

The Iris measurements come from scikit-learn’s copy of the [UCI Iris dataset](https://doi.org/10.24432/C56C76), licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The companion CSV omits species labels and shortens the feature names.

## Lab record checklist

- State the aim, input and assumptions.
- Write the algorithm and draw the flowchart.
- Trace one small example by hand.
- Run the program with the sample input and one changed input.
- Record the actual output, explain any differences and state the result.

## Faculty

**Susanth K S**<br>
Assistant Professor, Department of Artificial Intelligence and Data Science<br>
MET'S School of Engineering, Mala, Thrissur, Kerala

## Licence

This repository is licensed under the [Apache License 2.0](LICENSE).
