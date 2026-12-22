class SegmentTree:
    """
    Arbre de segments stockant 1 si un créneau est libre, 0 sinon.
    find_rightmost_free(q) renvoie le plus grand créneau libre <= q.
    Complexité d'une recherche et mise à jour : O(log n).
    """
    def __init__(self, n: int):
        self.n = max(1, n)
        self.tree = [0] * (4 * self.n)
        self._build(1, 1, self.n)

    def _build(self, node, left, right):
        if left == right:
            self.tree[node] = 1
            return
        mid = (left + right) // 2
        self._build(node * 2, left, mid)
        self._build(node * 2 + 1, mid + 1, right)
        self.tree[node] = self.tree[node * 2] + self.tree[node * 2 + 1]

    def _rightmost(self, node, left, right, q):
        if left > q or self.tree[node] == 0:
            return 0
        if left == right:
            return left
        mid = (left + right) // 2
        # Chercher d'abord à droite, car on veut le dernier créneau libre.
        ans = self._rightmost(node * 2 + 1, mid + 1, right, q)
        if ans:
            return ans
        return self._rightmost(node * 2, left, mid, q)

    def find_rightmost_free(self, q: int) -> int:
        if q < 1:
            return 0
        return self._rightmost(1, 1, self.n, min(q, self.n))

    def _remove(self, node, left, right, pos):
        if left == right:
            self.tree[node] = 0
            return
        mid = (left + right) // 2
        if pos <= mid:
            self._remove(node * 2, left, mid, pos)
        else:
            self._remove(node * 2 + 1, mid + 1, right, pos)
        self.tree[node] = self.tree[node * 2] + self.tree[node * 2 + 1]

    def occupy(self, pos: int):
        if pos < 1 or pos > self.n:
            raise IndexError("Créneau hors limites.")
        if self.find_rightmost_free(pos) != pos:
            raise ValueError("Ce créneau est déjà occupé.")
        self._remove(1, 1, self.n, pos)
