# ZipRide Dispatch System

The backend of a ride-hailing app, built from scratch in Python. It matches each passenger to the nearest driver over a road network, decides who gets picked up first, and benchmarks how the day's pickup records get sorted.

No `dict`, no `heapq`, no `sorted()`, no graph libraries. The graph, hash tables, heap, linked list, stack, queue and both sorting algorithms are my own code.

![Python](https://img.shields.io/badge/Python-3-3776AB?logo=python&logoColor=white)
![NumPy](https://img.shields.io/badge/NumPy-013243?logo=numpy&logoColor=white)
![Curtin](https://img.shields.io/badge/Curtin%20University-COMP1002-1F3B5A)

Built for COMP1002 Data Structures and Algorithms at Curtin University.

## What happens to a ride request

```mermaid
flowchart LR
    R[Pickup request] --> P[Passenger table]
    P -- "membership tier M" --> S
    R --> D[Driver table]
    D -- "available drivers" --> J[Dijkstra from each driver]
    G[Road network graph] --> J
    J -- "nearest driver, pickup time T" --> S["Priority = (6 - M) + 1000 / T"]
    S --> H[Max-heap]
    H -- "highest priority first" --> X[Dispatch and mark driver busy]
    X --> E[End-of-day sorting benchmark]
```

1. Look up the passenger in a hash table to get their membership tier.
2. Pull every available driver from the driver table.
3. Run Dijkstra from each driver's location to the pickup point and keep the nearest one.
4. Score the request: `Priority = (6 - M) + 1000 / T`. Top-tier members and short pickup times go first. A driver already at the pickup point (T = 0) is handled without a divide-by-zero.
5. Push the request into a max-heap, dispatch the highest-priority one, and mark that driver busy.

## The four modules

### 1. Road network (graph)
- Weighted, undirected graph stored as an adjacency list. A road network is sparse, so this uses O(V + E) space instead of the O(V²) an adjacency matrix would waste.
- **BFS** groups every reachable location by how many hops it is from a starting point, to show how far the service spreads.
- **DFS** detects cycles and reports the locations involved, which shows where alternative routes exist.
- **Dijkstra** finds the fastest route and driving time between two locations.

### 2. Passenger and driver lookup (hash table)
- Polynomial string hash with a multiplier of 31.
- The table size starts at expected records ÷ 0.7, rounded up to the next prime, so hash values and table size don't share common factors.
- Collisions are resolved with **double hashing** (`step = 7 - (sum of character codes mod 7)`), which avoids the clustering you get with linear probing. Everything stays in one contiguous array, so lookups are cache-friendly.
- The table doubles and rehashes automatically once the load factor passes 0.7.
- Deleted slots are marked as tombstones so probe chains don't break, and the next insert reuses the first tombstone it finds.

### 3. Dispatch scheduling (max-heap)
- Array-backed binary heap on a fixed NumPy array (up to 1,000 requests), with trickle-up on insert and trickle-down on extract, both O(log n).
- I picked a max-heap over a min-heap with negated keys because the most urgent request should simply be at the top, without extra sign-flipping logic.
- If a passenger's membership tier changes, their request's priority is recalculated.

### 4. End-of-day analytics (sorting)
- **Merge sort:** stable, guaranteed O(n log n), costs O(n) extra space.
- **Quick sort:** median-of-three pivot (first, middle and last elements), so sorted and reversed data don't trigger the O(n²) worst case.
- Benchmarked on 100, 500 and 1,000 requests, each in random, nearly sorted and reversed order. Every timing is the average of 4 runs after a discarded warm-up run, and comparisons and swaps are counted.

## Benchmark results (n = 1,000)

| Input | Quick sort comparisons | Merge sort comparisons | Quick sort time | Merge sort time |
|---|---|---|---|---|
| Random | 13,259 | 8,707 | 4.5 ms | 5.5 ms |
| Nearly sorted | 21,251 | 7,619 | 6.5 ms | 5.2 ms |
| Reversed | 17,155 | 5,184 | 9.1 ms | 8.8 ms |

- Median-of-three did its job. Reversed input cost quick sort 17,155 comparisons, against roughly 500,000 for a naive first-element pivot.
- Merge sort made fewer comparisons in every case, and input order barely moved it.
- Nearly sorted data was quick sort's most expensive case, because its pivot picks ended up unbalancing the partitions.

## Complexity

| Operation | Time |
|---|---|
| BFS / DFS | O(V + E) |
| Dijkstra (linear vertex scan) | O(V² + E) |
| Hash table put / get / remove | O(1) expected |
| Heap insert / extract | O(log n) |
| Merge sort | O(n log n) in every case |
| Quick sort | O(n log n) average, O(n²) worst |

## Design

I mapped the system as a pipeline before writing code: boot the data structures, dispatch requests, then run end-of-day analysis.

<img src="docs/pipeline.png" alt="System pipeline: boot-up builds the graph and hash tables, dispatch finds a driver and schedules by priority, end-of-day generates batches, sorts and benchmarks" width="400">

## Known limits

- Road times are fixed when the graph loads, so there's no live traffic.
- Drivers don't move after a dispatch, and rides can't be cancelled.
- Dijkstra uses a linear scan, which is O(V²). A city-sized network would need the heap-based version.
- The benchmark batches use randomly generated pickup times instead of running Dijkstra for each of 1,000 requests, which would take far longer than the sorting being measured.

## Run it

Python 3 and NumPy:

```bash
pip install numpy
```

<!-- Paste the module-by-module run commands from the README you submitted for COMP1002 here. -->

Each module has its own test driver that prints its traces:

- **Graph:** the adjacency list, BFS levels from a starting location, any cycle DFS finds, and Dijkstra routes with driving times.
- **Hash table:** inserts, hits and misses, deletes, a collision with its probe sequence, and the load factor after every 10 inserts.
- **Heap:** each priority calculation and assigned driver, plus the heap array after every insert and extraction.
- **Sorting:** the sorted output and the timing and comparison tables for every size and input order.
