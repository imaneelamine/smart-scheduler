from collections import deque
from time import perf_counter
from core.validation import validate_tasks
from core.result import build_result

class Edge:
    __slots__ = ("to", "rev", "cap", "cost", "task")
    def __init__(self, to, rev, cap, cost, task=None):
        self.to, self.rev, self.cap, self.cost, self.task = to, rev, cap, cost, task

def _add_edge(graph, u, v, cap, cost, task=None):
    forward = Edge(v, len(graph[v]), cap, cost, task)
    backward = Edge(u, len(graph[u]), 0, -cost, None)
    graph[u].append(forward)
    graph[v].append(backward)

def solve_graph_matching(tasks):
    """
    Appariement biparti de poids maximal via flot de coût minimum.
    Gauche = tâches, droite = créneaux. Une arête tâche->slot existe
    si slot <= deadline, de coût -profit. Les chemins augmentants
    de coût négatif améliorent le profit; on s'arrête lorsque le meilleur
    chemin restant n'apporte plus de profit.
    Méthode exacte, potentiellement coûteuse si D et n sont grands.
    """
    validate_tasks(tasks)
    start = perf_counter()
    n = len(tasks)
    D = min(n, max(t.deadline for t in tasks))
    source = 0
    job_start = 1
    slot_start = job_start + n
    sink = slot_start + D
    V = sink + 1
    graph = [[] for _ in range(V)]

    for i, task in enumerate(tasks):
        _add_edge(graph, source, job_start + i, 1, 0)
        if task.profit > 0:
            for slot in range(1, min(task.deadline, D) + 1):
                _add_edge(graph, job_start + i, slot_start + slot - 1,
                          1, -task.profit, task)
    for slot in range(D):
        _add_edge(graph, slot_start + slot, sink, 1, 0)

    # SPFA shortest augmenting paths on residual graph.
    while True:
        dist = [float("inf")] * V
        parent_v = [-1] * V
        parent_e = [-1] * V
        in_queue = [False] * V
        dist[source] = 0
        queue = deque([source])
        in_queue[source] = True

        while queue:
            u = queue.popleft()
            in_queue[u] = False
            for ei, edge in enumerate(graph[u]):
                if edge.cap > 0 and dist[edge.to] > dist[u] + edge.cost:
                    dist[edge.to] = dist[u] + edge.cost
                    parent_v[edge.to] = u
                    parent_e[edge.to] = ei
                    if not in_queue[edge.to]:
                        queue.append(edge.to)
                        in_queue[edge.to] = True

        if parent_v[sink] == -1 or dist[sink] >= 0:
            break

        v = sink
        while v != source:
            u = parent_v[v]
            edge = graph[u][parent_e[v]]
            edge.cap -= 1
            graph[v][edge.rev].cap += 1
            v = u

    schedule = {}
    for i, task in enumerate(tasks):
        node = job_start + i
        for edge in graph[node]:
            if slot_start <= edge.to < sink and edge.task is task and edge.cap == 0:
                slot = edge.to - slot_start + 1
                schedule[slot] = task
                break

    return build_result("Graph Matching (min-cost flow)", schedule,
                        perf_counter() - start,
                        "Appariement biparti pondéré exact; temps dépendant de la taille du graphe.")
