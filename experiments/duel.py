import statistics
from algorithms.greedy import solve_greedy
from algorithms.brute_force import solve_brute_force
from experiments.data_generator import generate_tasks

def run_duel(sizes, seed=42, repetitions=1):
    """
    Compare Greedy + DSU et Brute Force sur les mêmes instances.
    Retourne une ligne par taille : temps, nombre de sous-ensembles, accélération,
    et vérification que les deux profits sont identiques (optimalité du glouton).
    """
    rows = []
    for n in sizes:
        tasks = generate_tasks(n, seed=seed + n)
        bf_times, gr_times = [], []
        for _ in range(repetitions):
            bf = solve_brute_force(tasks, max_tasks=max(n, 1))
            gr = solve_greedy(tasks)
            bf_times.append(bf.elapsed_seconds)
            gr_times.append(gr.elapsed_seconds)
        bf_t, gr_t = statistics.mean(bf_times), statistics.mean(gr_times)
        rows.append({
            "n": n,
            "sous_ensembles": bf.explored,
            "brute_force_s": bf_t,
            "greedy_s": gr_t,
            "acceleration": bf_t / gr_t if gr_t > 0 else float("inf"),
            "profit_brute_force": bf.total_profit,
            "profit_greedy": gr.total_profit,
            "meme_profit": abs(bf.total_profit - gr.total_profit) < 1e-9,
        })
    return rows
