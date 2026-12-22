# SMART SCHEDULER
## Résolution du problème d'ordonnancement de tâches et comparaison algorithmique

**Projet de Master ISI — Groupe de cinq étudiants**

## Résumé
Ce projet étudie le problème classique Job Sequencing with Deadlines and Profits.
Chaque tâche occupe une unité de temps, possède une deadline entière et rapporte un profit
si elle est exécutée avant ou à cette deadline. L'objectif est de maximiser le profit total.
Plusieurs méthodes sont implémentées et comparées : algorithme glouton avec Union-Find,
algorithme glouton avec arbre de segments, recherche exhaustive, programmation dynamique
et appariement biparti pondéré.

## 1. Introduction
L'ordonnancement est un problème important en optimisation combinatoire. Les ressources
limitées obligent à sélectionner et ordonner les tâches qui apportent le meilleur bénéfice.
L'étude compare les garanties théoriques, les structures de données et les performances
observées.

## 2. Formulation
Soit un ensemble J de n tâches. Chaque tâche i est caractérisée par une deadline d_i et
un profit p_i >= 0. Chaque tâche dure une unité. On cherche un planning injectif
s : J' -> {1,...,D} tel que s(i) <= d_i, maximisant Σ p_i pour i dans J'.

## 3. Méthodologie
Décrire ici les données, l'environnement matériel, la version de Python, le nombre de
répétitions, les tailles testées et les graines aléatoires utilisées.

## 4. Algorithmes
Présenter les pseudo-codes et les explications de Greedy, Brute Force, DP et Matching.
Utiliser `docs/ETUDE_ALGORITHMIQUE.md` comme base théorique.

## 5. Architecture logicielle
Décrire les couches interface, logique métier, algorithmes, structures et données.
Ajouter un diagramme d'architecture et des captures d'écran de l'application.

## 6. Tests de validation
Exécuter `python -m pytest -q`. Présenter les tests de faisabilité, les cas limites et
les comparaisons entre méthodes exactes et glouton sur de petites instances.

## 7. Résultats expérimentaux
Insérer les tableaux CSV produits par le laboratoire de benchmarks. Tracer les temps moyens
en fonction du nombre de tâches. Ne pas inventer de mesures : rapporter les résultats
obtenus sur la machine réellement utilisée.

## 8. Discussion
Expliquer pourquoi Brute Force devient rapidement coûteux, pourquoi DP dépend de D,
et pourquoi Greedy + DSU est adapté au modèle classique. Discuter les limites de SPFA
et les hypothèses du problème.

## 9. Conclusion et perspectives
SMART SCHEDULER met en œuvre plusieurs paradigmes algorithmiques et structures de données
pour résoudre et analyser un problème d'optimisation. Perspectives : durées variables,
plusieurs machines, dépendances entre tâches, contraintes de ressources et dates calendaires.

## Annexes
- Instructions d'installation.
- Exemples d'entrée et de sortie.
- Résultats complets des tests.
- Captures d'écran.
