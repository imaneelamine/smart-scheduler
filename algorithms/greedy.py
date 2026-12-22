from time import perf_counter
from core.validation import validate_tasks
from core.result import build_result
from structures.union_find import DisjointSet

def solve_greedy(tasks):
    """
    Greedy optimal pour le Job Sequencing classique (durée unitaire).
    Tri profit décroissant puis placement dans le dernier créneau libre <= deadline.
    Temps : O(n log n + n alpha(n)); espace : O(D), D=min(n,max_deadline).
    """
    validate_tasks(tasks)
    start = perf_counter()
    n = len(tasks)
    D = min(n, max(t.deadline for t in tasks))
    dsu = DisjointSet(D)
    schedule = {}
    for task in sorted(tasks, key=lambda t: (-t.profit, t.deadline, t.id)):
        if task.profit <= 0:
            continue
        slot = dsu.find(min(task.deadline, D))
        if slot:
            schedule[slot] = task
            dsu.occupy(slot)
    return build_result("Greedy + DSU", schedule, perf_counter() - start)
