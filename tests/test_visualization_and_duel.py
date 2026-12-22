import pandas as pd
from algorithms.greedy import solve_greedy
from experiments.data_generator import generate_tasks
from experiments.duel import run_duel
from experiments.benchmark import run_benchmark
from visualization.charts import gantt_figure, duel_figure, benchmark_figure

def test_gantt_figure_builds():
    tasks = generate_tasks(12, seed=3)
    fig = gantt_figure(tasks, solve_greedy(tasks))
    assert fig.axes

def test_gantt_handles_no_selected_task():
    from core.task import Task
    tasks = [Task("A", "A", 1, 0)]
    assert gantt_figure(tasks, solve_greedy(tasks)).axes

def test_duel_rows_and_optimality():
    rows = run_duel([4, 6, 8])
    assert [r["n"] for r in rows] == [4, 6, 8]
    assert all(r["meme_profit"] for r in rows)
    assert [r["sous_ensembles"] for r in rows] == [2**4 - 1, 2**6 - 1, 2**8 - 1]
    assert duel_figure(rows).axes

def test_benchmark_filter_and_brute_limit():
    rows = run_benchmark((5, 25), repetitions=1,
                         algorithms=["Greedy + DSU", "Brute Force"], brute_limit=10)
    got = {(r["algorithm"], r["n"]) for r in rows}
    assert got == {("Greedy + DSU", 5), ("Brute Force", 5), ("Greedy + DSU", 25)}
    assert benchmark_figure(pd.DataFrame(rows)).axes
