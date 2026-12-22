import random
from core.task import Task

def generate_tasks(n, seed=42, max_deadline=None, max_profit=1000):
    """Génère une instance reproductible de n tâches."""
    if n < 1:
        raise ValueError("n doit être >= 1.")
    rng = random.Random(seed)
    max_deadline = max_deadline or n
    return [
        Task(f"J{i+1}", f"Tâche {i+1}",
             rng.randint(1, max_deadline),
             rng.randint(1, max_profit))
        for i in range(n)
    ]
