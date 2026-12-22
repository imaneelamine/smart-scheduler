# Étude algorithmique

## 1. Greedy + DSU
Trier les tâches par profit décroissant. Pour chaque tâche, rechercher le dernier créneau
libre qui ne dépasse pas sa deadline. Si un créneau existe, l'occuper.
Complexité : O(n log n + n α(n)); mémoire O(D), avec D=min(n,max deadline).

## 2. Greedy + arbre de segments
Même choix glouton, mais une structure d'arbre de segments recherche le créneau libre le
plus à droite dans [1,d]. Recherche et mise à jour en O(log D).
Complexité : O(n log n + n log D).

## 3. Brute Force
Énumérer les 2^n sous-ensembles. Pour chaque sous-ensemble, trier les tâches par deadline.
Un sous-ensemble de k tâches est faisable si, après tri, la tâche de rang j vérifie
d_j >= j. Complexité indicative O(2^n n log n). Réservé aux petits n.

## 4. Programmation dynamique
Après tri par deadline, dp[i][j] représente le profit maximal obtenu en choisissant j tâches
parmi les i premières, de manière faisable. Une tâche ajoutée en position j est admissible
si sa deadline est au moins j.
Complexité O(nD) en temps et O(nD) en mémoire dans cette implémentation.

## 5. Appariement biparti pondéré
Construire un graphe biparti :
- côté gauche : tâches;
- côté droit : créneaux 1..D;
- arête tâche i -> créneau t si t <= deadline_i;
- poids de l'arête = profit_i.

Un appariement de poids maximal correspond à un planning de profit maximal.
Le code transforme le problème en flot de coût minimum avec coût -profit et utilise des
chemins augmentants SPFA. Cette implémentation est exacte, mais SPFA n'offre pas une
borne polynomiale simple dans le pire cas. Elle sert surtout à l'étude de la modélisation
par graphes et à la validation sur des tailles modérées.

## 6. Pourquoi le glouton est optimal ici
Les ensembles de tâches faisables forment un matroïde (matroïde de scheduling).
La propriété d'échange garantit que le choix répété de la tâche de profit maximal qui
préserve la faisabilité conduit à un ensemble de profit maximal. Le placement au dernier
créneau libre conserve les créneaux précoces pour les tâches ayant des deadlines courtes.

## 7. Limite fondamentale
Ces résultats supposent une durée identique d'une unité pour toutes les tâches.
Avec des durées arbitraires, le problème change et l'optimalité de cet algorithme glouton
n'est plus garantie.
