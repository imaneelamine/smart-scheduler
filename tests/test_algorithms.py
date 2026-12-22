import random
import pytest
from core.task import Task
from algorithms.greedy import solve_greedy
from algorithms.greedy_segment_tree import solve_greedy_segment_tree
from algorithms.brute_force import solve_brute_force
from algorithms.dynamic_programming import solve_dynamic_programming
from algorithms.graph_matching import solve_graph_matching
from experiments.data_generator import generate_tasks

def sample():
    return [
        Task("J1", "Développement", 2, 100),
        Task("J2", "Test", 1, 80),
        Task("J3", "Sécurité", 2, 60),
        Task("J4", "Documentation", 3, 40),
        Task("J5", "Déploiement", 1, 20),
    ]

def test_example_all_exact_methods_agree():
    tasks = sample()
    profits = [
        solve_greedy(tasks).total_profit,
        solve_greedy_segment_tree(tasks).total_profit,
        solve_brute_force(tasks).total_profit,
        solve_dynamic_programming(tasks).total_profit,
        solve_graph_matching(tasks).total_profit,
    ]
    assert profits == [220, 220, 220, 220, 220]

def test_all_algorithms_agree_on_random_small_instances():
    for seed in range(15):
        tasks = generate_tasks(7, seed=seed, max_deadline=7, max_profit=50)
        values = [
            solve_greedy(tasks).total_profit,
            solve_brute_force(tasks).total_profit,
            solve_dynamic_programming(tasks).total_profit,
            solve_graph_matching(tasks).total_profit,
        ]
        assert len(set(values)) == 1

def test_schedule_is_feasible_and_has_no_duplicate_task():
    tasks = sample()
    result = solve_greedy(tasks)
    assert len(result.schedule) == len(set(result.schedule))
    assert len({t.id for t in result.selected_tasks}) == len(result.selected_tasks)
    for slot, task in result.schedule.items():
        assert 1 <= slot <= task.deadline

def test_duplicate_ids_rejected():
    tasks = [Task("X", "A", 1, 10), Task("X", "B", 2, 20)]
    with pytest.raises(ValueError):
        solve_greedy(tasks)

def test_brute_force_limit():
    tasks = [Task(str(i), f"T{i}", i + 1, i + 1) for i in range(4)]
    with pytest.raises(ValueError):
        solve_brute_force(tasks, max_tasks=3)

def test_zero_profit_jobs_are_not_selected():
    tasks = [Task("A", "A", 1, 0), Task("B", "B", 2, 5)]
    assert solve_greedy(tasks).total_profit == 5
