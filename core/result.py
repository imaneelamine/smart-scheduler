from dataclasses import dataclass
from typing import Dict, List
from core.task import Task

@dataclass
class ScheduleResult:
    algorithm: str
    schedule: Dict[int, Task]  # créneau -> tâche
    selected_tasks: List[Task]
    total_profit: float
    elapsed_seconds: float = 0.0
    note: str = ""
    explored: int = 0  # nombre de sous-ensembles/candidats examinés (Brute Force)

def build_result(algorithm, schedule, elapsed=0.0, note="", explored=0):
    schedule = dict(sorted(schedule.items()))
    selected = list(schedule.values())
    return ScheduleResult(
        algorithm=algorithm,
        schedule=schedule,
        selected_tasks=selected,
        total_profit=sum(t.profit for t in selected),
        elapsed_seconds=elapsed,
        note=note,
        explored=explored,
    )
