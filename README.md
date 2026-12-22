# SMART SCHEDULER — Projet complet

**Intelligent Job Scheduling & Algorithm Performance Analyzer**

Application pédagogique Python pour le problème *Job Sequencing with Deadlines and Profits*.

## Hypothèses du modèle
- Chaque tâche dure exactement une unité de temps.
- Chaque créneau accueille au plus une tâche.
- Une tâche placée au créneau `t` respecte `t <= deadline`.
- Le profit est gagné uniquement si la tâche est sélectionnée.
- Les profits sont non négatifs.

> L'optimalité du glouton est garantie pour ce modèle classique. Les durées arbitraires constituent un autre problème.

## Fonctionnalités
- Interface Streamlit : dashboard, gestion des tâches, import/export CSV.
- **Diagramme de Gantt** du planning (tâches retenues colorées, tâches rejetées en gris).
- **Duel Glouton vs Exhaustif** : temps en échelle logarithmique, nombre de sous-ensembles explorés (2ⁿ − 1), accélération et vérification que les profits sont identiques.
- Greedy + DSU.
- Greedy + arbre de segments.
- Brute Force pour petites instances.
- Programmation dynamique exacte.
- Appariement biparti pondéré par flot de coût minimum.
- Comparaison des profits et des temps.
- Génération de benchmarks et graphiques.
- Tests automatiques.
- Documentation, rapport et plan de soutenance.

## Installation (Windows)
```powershell
py -m venv .venv
.venv\\Scripts\\Activate.ps1
pip install -r requirements.txt
```

Si PowerShell bloque l'activation, utilisez directement :
```powershell
.venv\\Scripts\\python -m pip install -r requirements.txt
.venv\\Scripts\\python -m pytest -q
.venv\\Scripts\\streamlit run app.py
```

## Installation (macOS/Linux)
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python -m pytest -q
streamlit run app.py
```

## Résultat attendu sur l'exemple
Le profit optimal est 220 :
- Créneau 1 : J2, profit 80.
- Créneau 2 : J1, profit 100.
- Créneau 3 : J4, profit 40.

## Tests
```bash
python -m pytest -q
```
54 tests : cas limites (tâche unique, deadlines égales, profits nuls, deadline gigantesque), comparaison des 5 algorithmes sur 300 instances aléatoires, DSU sur chaîne profonde, graphiques, duel et test headless des pages Streamlit.

## Lancement
```bash
streamlit run app.py
```

## Benchmarks
L'onglet « Laboratoire de benchmarks » génère des instances reproductibles.
Dans le benchmark, Brute Force est mesuré jusqu'à n = 18 ; dans l'onglet « Optimisation » sa limite se règle jusqu'à 24 tâches (n = 22 ≈ 6 s, n = 24 ≈ 25 s environ selon la machine).
Les algorithmes à comparer se choisissent : Graph Matching, beaucoup plus lent, écrase les autres courbes en échelle linéaire (échelle logarithmique recommandée).
Les temps dépendent du matériel et ne doivent pas être présentés comme universels.

## Organisation GitHub
Lire `docs/PLAN_EQUIPE.md`.

## Structure
```
core/           Task, ScheduleResult, validation
algorithms/     greedy, greedy_segment_tree, brute_force, dynamic_programming, graph_matching
structures/     DisjointSet (itératif), SegmentTree
experiments/    benchmark, duel (glouton vs exhaustif), générateur, complexités
visualization/  Gantt, graphique du duel, graphique de benchmark
tests/          pytest
app.py          interface Streamlit
```

## Documentation
- `docs/CAHIER_DES_CHARGES.md`
- `docs/ETUDE_ALGORITHMIQUE.md`
- `docs/PLAN_EQUIPE.md`
- `docs/RAPPORT_PROJET.md`
- `docs/PLAN_SOUTENANCE.md`
