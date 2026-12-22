import pandas as pd
import streamlit as st

from core.task import Task
from algorithms.greedy import solve_greedy
from algorithms.greedy_segment_tree import solve_greedy_segment_tree
from algorithms.brute_force import solve_brute_force, DEFAULT_MAX_TASKS
from algorithms.dynamic_programming import solve_dynamic_programming
from algorithms.graph_matching import solve_graph_matching
from experiments.benchmark import run_benchmark, ALL_METHODS
from experiments.duel import run_duel
from visualization.charts import gantt_figure, duel_figure, benchmark_figure

st.set_page_config(page_title="SMART SCHEDULER", page_icon="📅", layout="wide")

def default_tasks():
    return [
        Task("J1", "Développement", 2, 100),
        Task("J2", "Test", 1, 80),
        Task("J3", "Sécurité", 2, 60),
        Task("J4", "Documentation", 3, 40),
        Task("J5", "Déploiement", 1, 20),
    ]

if "tasks" not in st.session_state:
    st.session_state.tasks = default_tasks()
if "results" not in st.session_state:
    st.session_state.results = []

st.title("📅 SMART SCHEDULER")
st.caption("Optimisation du Job Sequencing with Deadlines and Profits")

pages = ["Dashboard", "Gestion des tâches", "Optimisation",
         "Duel Glouton vs Exhaustif", "Laboratoire de benchmarks", "À propos"]
page = st.sidebar.radio("Navigation", pages)

def tasks_frame(tasks):
    return pd.DataFrame([{
        "ID": t.id, "Nom": t.name, "Deadline": t.deadline, "Profit": t.profit
    } for t in tasks])

if page == "Dashboard":
    st.header("Vue d'ensemble")
    tasks = st.session_state.tasks
    c1, c2, c3 = st.columns(3)
    c1.metric("Nombre de tâches", len(tasks))
    c2.metric("Profit potentiel", f"{sum(t.profit for t in tasks):g}")
    c3.metric("Deadline maximale", max((t.deadline for t in tasks), default=0))
    st.subheader("Tâches disponibles")
    st.dataframe(tasks_frame(tasks), use_container_width=True, hide_index=True)
    st.info("Commencez par vérifier les tâches, puis ouvrez Optimisation.")

elif page == "Gestion des tâches":
    st.header("Gestion des tâches")
    st.dataframe(tasks_frame(st.session_state.tasks), use_container_width=True, hide_index=True)
    with st.form("new_task", clear_on_submit=True):
        a, b, c, d = st.columns(4)
        tid = a.text_input("Identifiant")
        name = b.text_input("Nom")
        deadline = c.number_input("Deadline", min_value=1, value=1, step=1)
        profit = d.number_input("Profit", min_value=0.0, value=10.0, step=5.0)
        if st.form_submit_button("Ajouter la tâche"):
            try:
                task = Task(tid.strip(), name.strip(), int(deadline), float(profit))
                if any(t.id == task.id for t in st.session_state.tasks):
                    st.error("Identifiant déjà utilisé.")
                else:
                    st.session_state.tasks.append(task)
                    st.success("Tâche ajoutée.")
                    st.rerun()
            except ValueError as exc:
                st.error(str(exc))

    uploaded = st.file_uploader("Importer un CSV (id,name,deadline,profit)", type=["csv"])
    if uploaded is not None and st.button("Importer le fichier"):
        try:
            df = pd.read_csv(uploaded)
            required = {"id", "name", "deadline", "profit"}
            if not required.issubset(df.columns):
                raise ValueError("Colonnes requises : id, name, deadline, profit.")
            imported = [Task(str(r.id), str(r.name), int(r.deadline), float(r.profit))
                        for r in df.itertuples(index=False)]
            ids = [t.id for t in st.session_state.tasks] + [t.id for t in imported]
            if len(ids) != len(set(ids)):
                raise ValueError("Des identifiants existent déjà.")
            st.session_state.tasks.extend(imported)
            st.success(f"{len(imported)} tâches importées.")
            st.rerun()
        except Exception as exc:
            st.error(f"Import impossible : {exc}")

    if st.button("Réinitialiser l'exemple"):
        st.session_state.tasks = default_tasks()
        st.session_state.results = []
        st.rerun()

    csv_bytes = tasks_frame(st.session_state.tasks).rename(
        columns={"ID": "id", "Nom": "name", "Deadline": "deadline", "Profit": "profit"}
    ).to_csv(index=False).encode("utf-8")
    st.download_button("Exporter les tâches CSV", csv_bytes, "tasks.csv", "text/csv")

elif page == "Optimisation":
    st.header("Comparaison des algorithmes")
    tasks = st.session_state.tasks
    st.dataframe(tasks_frame(tasks), use_container_width=True, hide_index=True)
    bf_limit = st.slider("Limite du Brute Force (nombre de tâches)", 10, DEFAULT_MAX_TASKS, 20,
                         help="Au-delà de 22 tâches, le Brute Force prend plusieurs secondes à dizaines de secondes.")
    if st.button("Exécuter les algorithmes", type="primary"):
        functions = [solve_greedy, solve_greedy_segment_tree,
                     solve_dynamic_programming, solve_graph_matching]
        results = [fn(tasks) for fn in functions]
        if len(tasks) <= bf_limit:
            with st.spinner("Brute Force en cours..."):
                results.append(solve_brute_force(tasks))
        else:
            st.warning(f"Brute Force désactivé au-delà de {bf_limit} tâches "
                       f"(2^{len(tasks)} sous-ensembles à explorer).")
        st.session_state.results = results

    if st.session_state.results:
        results = st.session_state.results
        summary = pd.DataFrame([{
            "Algorithme": r.algorithm,
            "Profit total": r.total_profit,
            "Temps (secondes)": r.elapsed_seconds,
            "Sous-ensembles explorés": r.explored or "—",
            "Tâches sélectionnées": ", ".join(t.id for t in r.selected_tasks)
        } for r in results])
        st.dataframe(summary, use_container_width=True, hide_index=True)

        profits = {round(r.total_profit, 9) for r in results}
        if len(profits) == 1:
            st.success("✅ Tous les algorithmes trouvent le même profit optimal.")
        else:
            st.error("⚠️ Les algorithmes ne trouvent pas le même profit : vérifier les données.")
        best = max(results, key=lambda r: r.total_profit)
        st.metric("Profit maximal obtenu", f"{best.total_profit:g}")

        st.subheader("Diagramme de Gantt du planning")
        chosen_name = st.selectbox("Algorithme à visualiser", [r.algorithm for r in results])
        chosen = next(r for r in results if r.algorithm == chosen_name)
        st.pyplot(gantt_figure(tasks, chosen))
        schedule_df = pd.DataFrame([{
            "Créneau": slot, "ID": task.id, "Tâche": task.name,
            "Deadline": task.deadline, "Profit": task.profit
        } for slot, task in chosen.schedule.items()])
        st.dataframe(schedule_df, use_container_width=True, hide_index=True)
        st.download_button("Télécharger la comparaison CSV",
                           summary.to_csv(index=False).encode("utf-8"),
                           "comparison.csv", "text/csv")

elif page == "Duel Glouton vs Exhaustif":
    st.header("Duel : algorithme glouton vs recherche exhaustive")
    st.write("Les deux méthodes trouvent **le même profit optimal**. La différence : "
             "le glouton place les tâches une par une (~n opérations après tri), "
             "l'exhaustif examine **2ⁿ − 1** sous-ensembles.")
    n_max = st.slider("Taille maximale n", 8, DEFAULT_MAX_TASKS - 2, 18,
                      help="n = 22 : environ 6 s pour une seule exécution du Brute Force.")
    reps = st.slider("Répétitions", 1, 3, 1)
    if st.button("Lancer le duel", type="primary"):
        with st.spinner("Brute Force en cours — le temps double presque à chaque tâche ajoutée..."):
            st.session_state.duel_df = pd.DataFrame(run_duel(list(range(4, n_max + 1)), repetitions=reps))
    if "duel_df" in st.session_state:
        df = st.session_state.duel_df
        last = df.iloc[-1]
        c1, c2, c3 = st.columns(3)
        c1.metric(f"Sous-ensembles à n = {int(last['n'])}", f"{int(last['sous_ensembles']):,}".replace(",", " "))
        c2.metric("Temps Brute Force", f"{last['brute_force_s']:.3f} s")
        c3.metric("Glouton plus rapide de", f"× {last['acceleration']:,.0f}".replace(",", " "))
        if df["meme_profit"].all():
            st.success("✅ Profits identiques sur toutes les instances : le glouton est optimal.")
        else:
            st.error("⚠️ Profits différents détectés.")
        st.pyplot(duel_figure(df.to_dict("records")))
        st.dataframe(df, use_container_width=True, hide_index=True)
        st.download_button("Exporter le duel CSV", df.to_csv(index=False).encode("utf-8"),
                           "duel.csv", "text/csv")

elif page == "Laboratoire de benchmarks":
    st.header("Laboratoire expérimental")
    st.write("Mesurez les temps d'exécution sur des instances générées automatiquement.")
    sizes = st.multiselect("Tailles des instances", [5, 8, 10, 15, 20, 30, 50, 100, 200],
                           default=[5, 10, 20, 50, 100])
    algos = st.multiselect("Algorithmes", list(ALL_METHODS),
                           default=["Greedy + DSU", "Greedy + Segment Tree", "Dynamic Programming"],
                           help="Graph Matching est beaucoup plus lent : l'activer écrase les autres courbes en échelle linéaire.")
    repetitions = st.slider("Répétitions par algorithme", 1, 10, 3)
    log_scale = st.checkbox("Échelle logarithmique", value=True)
    st.caption("Brute Force n'est mesuré que pour n ≤ 18.")
    if st.button("Lancer les benchmarks", type="primary"):
        if not sizes or not algos:
            st.warning("Choisissez au moins une taille et un algorithme.")
        else:
            with st.spinner("Calcul en cours..."):
                rows = run_benchmark(tuple(sizes), repetitions=repetitions, algorithms=algos)
                st.session_state.benchmark_df = pd.DataFrame(rows)
    if "benchmark_df" in st.session_state:
        df = st.session_state.benchmark_df
        st.dataframe(df, use_container_width=True, hide_index=True)
        st.pyplot(benchmark_figure(df, log_scale))
        st.download_button("Exporter les benchmarks CSV",
                           df.to_csv(index=False).encode("utf-8"),
                           "benchmarks.csv", "text/csv")

else:
    st.header("À propos du projet")
    st.markdown("""
    **SMART SCHEDULER** étudie le problème classique *Job Sequencing with Deadlines and Profits*.

    Hypothèses : chaque tâche occupe exactement un créneau, les deadlines sont des entiers
    positifs, un créneau accueille au plus une tâche et le profit est gagné uniquement
    si la tâche est sélectionnée.

    Les garanties d'optimalité du glouton s'appliquent à ce modèle précis.
    Les tâches de durées arbitraires constituent un autre problème.
    """)
