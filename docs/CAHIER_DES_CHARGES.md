# Cahier des charges — SMART SCHEDULER

## 1. Contexte
SMART SCHEDULER est une application pédagogique d'optimisation combinatoire consacrée au
problème Job Sequencing with Deadlines and Profits.

## 2. Problématique
Étant donné n tâches unitaires, chacune associée à une deadline entière d_i et un profit
p_i >= 0, sélectionner et placer certaines tâches dans des créneaux entiers afin de
maximiser la somme des profits, sous les contraintes :
- un seul travail par créneau;
- une tâche placée au créneau t doit vérifier t <= d_i;
- chaque tâche est exécutée au plus une fois.

## 3. Périmètre de la version livrée
- Gestion des tâches en mémoire et import/export CSV.
- Greedy avec DSU.
- Greedy avec arbre de segments.
- Recherche exhaustive pour petites instances.
- Programmation dynamique exacte.
- Appariement biparti pondéré par flot de coût minimum.
- Interface Streamlit.
- Tests unitaires et benchmarks reproductibles.

## 4. Hors périmètre / hypothèses
Les durées arbitraires, les dates calendaires, les dépendances entre tâches, les machines
multiples et les profits dépendant de l'heure ne sont pas inclus dans le modèle principal.

## 5. Critères d'acceptation
- Les plannings respectent les deadlines.
- Aucun créneau ni identifiant de tâche n'est utilisé deux fois.
- Les méthodes exactes et le glouton retournent le même profit sur les petites instances.
- Les tests automatiques passent.
- L'application peut être lancée à partir des instructions du README.
