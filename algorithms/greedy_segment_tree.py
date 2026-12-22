from time import perf_counter
from core.validation import validate_tasks
from core.result import build_result
from structures.segment_tree import SegmentTree

def solve_greedy_segment_tree(tasks):
    """Même stratégie gloutonne, avec arbre de segments : O(n log n + n log D)."""
    validate_tasks(tasks)
    start = perf_counter()
    n = len(tasks)
    D = min(n, max(t.deadline for t in tasks))
    tree = SegmentTree(D)
    schedule = {}
    for task in sorted(tasks, key=lambda t: (-t.profit, t.deadline, t.id)):
        if task.profit <= 0:
            continue
        slot = tree.find_rightmost_free(min(task.deadline, D))
        if slot:
            schedule[slot] = task
            tree.occupy(slot)
    return build_result("Greedy + Segment Tree", schedule, perf_counter() - start)
