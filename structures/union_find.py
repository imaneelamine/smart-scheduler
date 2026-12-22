class DisjointSet:
    """
    DSU successor : find(x) renvoie le plus grand créneau libre <= x.
    Le créneau 0 est un sentinelle signifiant qu'aucun créneau n'est libre.
    find est itératif (compression de chemin) : aucune limite de récursion Python.
    """
    def __init__(self, max_slot: int):
        self.parent = list(range(max_slot + 1))

    def find(self, x: int) -> int:
        if x < 0 or x >= len(self.parent):
            raise IndexError("Créneau hors limites.")
        root = x
        while self.parent[root] != root:
            root = self.parent[root]
        while self.parent[x] != root:          # compression de chemin
            nxt = self.parent[x]
            self.parent[x] = root
            x = nxt
        return root

    def occupy(self, slot: int) -> None:
        self.parent[slot] = self.find(slot - 1)
