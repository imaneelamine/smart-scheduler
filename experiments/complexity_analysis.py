THEORETICAL_COMPLEXITIES = [
    {"Méthode": "Greedy + DSU", "Temps": "O(n log n + n α(n))", "Espace": "O(D)"},
    {"Méthode": "Greedy + Segment Tree", "Temps": "O(n log n + n log D)", "Espace": "O(D)"},
    {"Méthode": "Brute Force", "Temps": "O(2^n · n log n)", "Espace": "O(n) hors stockage des sous-ensembles"},
    {"Méthode": "Dynamic Programming", "Temps": "O(nD)", "Espace": "O(nD)"},
    {"Méthode": "Graph Matching / min-cost flow", "Temps": "Dépend de V, E et des augmentations; SPFA n'a pas de borne polynomiale simple dans le pire cas", "Espace": "O(V+E)"},
]
