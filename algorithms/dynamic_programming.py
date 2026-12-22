from time import perf_counter
from core.validation import validate_tasks
from core.result import build_result

def solve_dynamic_programming(tasks):
    """
    DP exacte. Trier par deadline. dp[i][j] = profit maximal en choisissant
    j tâches parmi les i premières, avec planning faisable.
    Transition : ignorer la tâche ou l'ajouter en position j si deadline >= j.
    Temps/espace : O(nD), D=min(n,max_deadline).
    """
    validate_tasks(tasks)
    start = perf_counter()
    ordered = sorted(tasks, key=lambda t: (t.deadline, t.id))
    n = len(ordered)
    D = min(n, max(t.deadline for t in ordered))
    dp = [[None] * (D + 1) for _ in range(n + 1)]
    take = [[False] * (D + 1) for _ in range(n + 1)]
    dp[0][0] = 0.0

    for i, task in enumerate(ordered, start=1):
        for j in range(D + 1):
            dp[i][j] = dp[i - 1][j]
        for j in range(1, min(i, D, task.deadline) + 1):
            previous = dp[i - 1][j - 1]
            if previous is not None:
                candidate = previous + task.profit
                if dp[i][j] is None or candidate > dp[i][j]:
                    dp[i][j] = candidate
                    take[i][j] = True

    best_j = max(range(D + 1),
                 key=lambda j: dp[n][j] if dp[n][j] is not None else float("-inf"))
    chosen, i, j = [], n, best_j
    while i > 0 and j >= 0:
        if take[i][j]:
            chosen.append(ordered[i - 1])
            i -= 1
            j -= 1
        else:
            i -= 1
    chosen.reverse()
    schedule = {slot: task for slot, task in enumerate(chosen, start=1)}
    return build_result("Dynamic Programming", schedule, perf_counter() - start)
