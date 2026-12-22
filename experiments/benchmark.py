import statistics
from algorithms.greedy import solve_greedy
from algorithms.greedy_segment_tree import solve_greedy_segment_tree
from algorithms.dynamic_programming import solve_dynamic_programming
from algorithms.brute_force import solve_brute_force
from algorithms.graph_matching import solve_graph_matching
from experiments.data_generator import generate_tasks

ALL_METHODS = {
    "Greedy + DSU": solve_greedy,
    "Greedy + Segment Tree": solve_greedy_segment_tree,
    "Dynamic Programming": solve_dynamic_programming,
    "Graph Matching": solve_graph_matching,
    "Brute Force": solve_brute_force,
}

def benchmark_instance(n, seed=42, repetitions=3, include_exact=True,
                       algorithms=None, brute_limit=18):
    """algorithms : liste de noms à mesurer (None = tous). Brute Force est ignoré si n > brute_limit."""
    tasks = generate_tasks(n, seed=seed)
    names = list(algorithms) if algorithms else list(ALL_METHODS)
    if not include_exact:
        names = [m for m in names if m.startswith("Greedy")]
    rows = []
    for name in names:
        if name == "Brute Force" and n > brute_limit:
            continue
        function = ALL_METHODS[name]
        times, profits = [], []
        for _ in range(repetitions):
            result = function(tasks)
            times.append(result.elapsed_seconds)
            profits.append(result.total_profit)
        rows.append({
            "algorithm": name,
            "n": n,
            "profit": profits[-1],
            "mean_seconds": statistics.mean(times),
            "stdev_seconds": statistics.stdev(times) if len(times) > 1 else 0.0,
            "repetitions": repetitions,
        })
    return rows

def run_benchmark(sizes=(5, 10, 20, 50, 100), seed=42, repetitions=3,
                  algorithms=None, brute_limit=18):
    all_rows = []
    for n in sizes:
        all_rows.extend(benchmark_instance(
            n, seed=seed + n, repetitions=repetitions,
            algorithms=algorithms, brute_limit=brute_limit))
    return all_rows
