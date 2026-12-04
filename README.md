# Genetic task scheduling for two processor cores

How much time can a better task assignment save when the tasks themselves run at exactly the same speed?

This small Python experiment grew out of my interest in embedded scheduling during a software development internship at Analog Devices. I supported exploratory work on scheduling. I built this separate educational example with AI assistance using synthetic task durations. It contains no company source, internal design or device measurements. The example and its results are independent of any official ADI product.

## Run the example

Python 3.10 or later is sufficient. From the repository root, run:

```sh
python scheduling/ga_demo.py --seed 7
python scheduling/ga_demo.py --seed 19
python -m unittest discover -s scheduling -p "test_*.py" -v
```

The [implementation](scheduling/ga_demo.py) prints the best assignment, core loads and completion time in each generation. A separate exhaustive check scores all 16 assignments after the search.

## Why the assignment matters

Four independent jobs A, B, C and D take 6, 5, 4 and 3 ms. Each job runs to completion on one of two identical cores. Each gene specifies the core assigned to the corresponding job.

| Assignment | Core 1 | Core 2 | Makespan |
|---|---|---|---:|
| `[1, 1, 2, 2]` | A then B, 11 ms | C then D, 7 ms | 11 ms |
| `[1, 2, 2, 1]` | A then D, 9 ms | B then C, 9 ms | 9 ms |

The second schedule saves 2 ms of elapsed time by reducing idle time. The total work remains 18 core-ms. For loads $L_1$ and $L_2$, the objective is $\min_x \max(L_1(x),L_2(x))$. Any valid schedule needs at least half the total work and at least the duration of the longest task. Here the lower bound is $\max(18/2,6)=9$ ms, so the second assignment is provably optimal.

## How the search works

```mermaid
flowchart TD
    A[Sample six assignments] --> B[Compute both core loads]
    B --> C{Lower bound reached or generation limit hit?}
    C -->|Yes| D[Return the best assignment]
    D --> E[Compare with exhaustive enumeration]
    C -->|No| F[Retain the best assignment]
    F --> G[Select two parents by tournament]
    G --> H[Cross at one cut and mutate each gene with probability 0.12]
    H --> I{Next population full?}
    I -->|No| G
    I -->|Yes| B
```

| Seed | Initial best | Final best | Generation reaching 9 ms |
|---:|---:|---:|---:|
| 7 | 10 ms | 9 ms | 4 |
| 19 | 9 ms | 9 ms | 0 |

Seed 19 already contains an optimum at initialization. These runs illustrate the effect of initialization. With only 16 assignments, enumeration is practical and both methods are easy to check. No speed advantage over other schedulers is claimed.

## Limits and extensions

The current problem optimizes task placement. With dependencies, task order and communication delays also affect completion time. A more realistic evaluator would construct a feasible timeline, account for core-specific execution costs and reject hard deadline or memory violations. The four-task example makes no real-time guarantees.

Background reading: [Hou, Ansari and Ren, A Genetic Algorithm for Multiprocessor Scheduling, IEEE Transactions on Parallel and Distributed Systems, 1994](https://researchwith.njit.edu/en/publications/a-genetic-algorithm-for-multiprocessor-scheduling/).

