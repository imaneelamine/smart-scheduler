from dataclasses import dataclass

@dataclass(frozen=True)
class Task:
    """Tâche de durée unitaire, avec deadline entière et profit non négatif."""
    id: str
    name: str
    deadline: int
    profit: float

    def __post_init__(self):
        if not isinstance(self.id, str) or not self.id.strip():
            raise ValueError("L'identifiant ne peut pas être vide.")
        if not isinstance(self.name, str) or not self.name.strip():
            raise ValueError("Le nom ne peut pas être vide.")
        if not isinstance(self.deadline, int) or isinstance(self.deadline, bool) or self.deadline < 1:
            raise ValueError("La deadline doit être un entier positif.")
        if self.profit < 0:
            raise ValueError("Le profit doit être positif ou nul.")
