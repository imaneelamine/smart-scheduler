from core.task import Task

def validate_tasks(tasks):
    if not isinstance(tasks, (list, tuple)):
        raise TypeError("Les tâches doivent être fournies dans une liste ou un tuple.")
    if not tasks:
        raise ValueError("La liste des tâches est vide.")
    if not all(isinstance(t, Task) for t in tasks):
        raise TypeError("Chaque élément doit être une instance de Task.")
    ids = [t.id for t in tasks]
    if len(ids) != len(set(ids)):
        raise ValueError("Les identifiants des tâches doivent être uniques.")
    return True

def validate_schedule(schedule):
    """Vérifie les contraintes d'un planning créneau -> tâche."""
    slots = list(schedule.keys())
    if len(slots) != len(set(slots)):
        return False
    for slot, task in schedule.items():
        if not isinstance(slot, int) or slot < 1 or slot > task.deadline:
            return False
    return True
