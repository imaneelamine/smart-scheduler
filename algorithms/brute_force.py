from itertools import combinations
from time import perf_counter
from core.validation import validate_tasks
from core.result import build_result

DEFAULT_MAX_TASKS = 24   # 2^24 ≈ 16,7 M sous-ensembles : plusieurs dizaines de secondes

def solve_brute_force(tasks, max_tasks=DEFAULT_MAX_TASKS):
    """
    Explore tous les sous-ensembles non vides (2^n - 1). Un sous-ensemble est
    faisable si, après tri par deadline croissante, le job de rang k a deadline >= k.
    Méthode exacte, réservée aux petites instances.
    """
    validate_tasks(tasks)
    if len(tasks) > max_tasks:
        raise ValueError(
            f"Brute Force limité à {max_tasks} tâches pour éviter un calcul excessif."
        )
    start = perf_counter()
    best_profit, best_subset = 0.0, []
    explored = 0
    for size in range(1, len(tasks) + 1):
        for subset in combinations(tasks, size):
            explored += 1
            ordered = sorted(subset, key=lambda t: (t.deadline, t.id))
            if all(task.deadline >= position
                   for position, task in enumerate(ordered, start=1)):
                profit = sum(t.profit for t in subset)
                if profit > best_profit:
                    best_profit, best_subset = profit, ordered
    schedule = {slot: task for slot, task in enumerate(best_subset, start=1)}
    return build_result("Brute Force", schedule, perf_counter() - start,
                        f"{explored} sous-ensembles explorés (2^n - 1).", explored)
