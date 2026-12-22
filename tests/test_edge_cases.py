import random
import pytest
from core.task import Task
from core.validation import validate_schedule
from algorithms.greedy import solve_greedy
from algorithms.greedy_segment_tree import solve_greedy_segment_tree
from algorithms.brute_force import solve_brute_force
from algorithms.dynamic_programming import solve_dynamic_programming
from algorithms.graph_matching import solve_graph_matching
from experiments.data_generator import generate_tasks

FAST = [solve_greedy, solve_greedy_segment_tree, solve_dynamic_programming, solve_graph_matching]
ALL = FAST + [solve_brute_force]

def check_valid(result):
    assert validate_schedule(result.schedule)
    ids = [t.id for t in result.selected_tasks]
    assert len(ids) == len(set(ids))
    assert result.total_profit == sum(t.profit for t in result.selected_tasks)

@pytest.mark.parametrize("solver", ALL)
def test_single_task(solver):
    r = solver([Task("A", "A", 5, 42)])
    assert r.total_profit == 42
    check_valid(r)

@pytest.mark.parametrize("solver", ALL)
def test_all_deadline_one_keeps_best(solver):
    tasks = [Task(f"T{i}", f"T{i}", 1, p) for i, p in enumerate([10, 70, 30, 70, 5])]
    assert solver(tasks).total_profit == 70

@pytest.mark.parametrize("solver", ALL)
def test_all_zero_profit(solver):
    r = solver([Task("A", "A", 1, 0), Task("B", "B", 2, 0)])
    assert r.total_profit == 0 and r.selected_tasks == []

@pytest.mark.parametrize("solver", ALL)
def test_equal_profits(solver):
    tasks = [Task(f"T{i}", f"T{i}", 2, 10) for i in range(5)]
    assert solver(tasks).total_profit == 20      # 2 créneaux seulement

@pytest.mark.parametrize("solver", ALL)
def test_huge_deadline(solver):
    tasks = [Task("A", "A", 10**9, 5), Task("B", "B", 10**9, 7), Task("C", "C", 1, 3)]
    assert solver(tasks).total_profit == 15

@pytest.mark.parametrize("solver", ALL)
def test_empty_list_rejected(solver):
    with pytest.raises(ValueError):
        solver([])

def test_invalid_tasks_rejected():
    with pytest.raises(ValueError):
        Task("A", "A", 0, 10)
    with pytest.raises(ValueError):
        Task("A", "A", 1, -5)
    with pytest.raises(ValueError):
        Task("", "A", 1, 5)

def test_random_comparison_many_instances():
    for seed in range(300):
        rng = random.Random(seed)
        n = rng.randint(1, 9)
        tasks = generate_tasks(n, seed=seed, max_deadline=rng.randint(1, n + 2), max_profit=30)
        results = [s(tasks) for s in ALL]
        for r in results:
            check_valid(r)
        assert len({round(r.total_profit, 9) for r in results}) == 1, f"seed={seed}"

def test_greedy_matches_exact_methods_on_larger_instances():
    for seed in range(20):
        tasks = generate_tasks(60, seed=seed, max_deadline=40)
        results = [s(tasks) for s in FAST]
        for r in results:
            check_valid(r)
        assert len({round(r.total_profit, 9) for r in results}) == 1, f"seed={seed}"

@pytest.mark.parametrize("n", [1, 5, 10])
def test_brute_force_explores_2n_minus_1(n):
    tasks = generate_tasks(n, seed=1)
    assert solve_brute_force(tasks).explored == 2 ** n - 1
