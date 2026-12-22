"""Graphiques matplotlib (objets Figure, sans état global pyplot)."""
from matplotlib.figure import Figure

PALETTE = ["#4C78A8", "#F58518", "#54A24B", "#E45756", "#72B7B2",
           "#B279A2", "#EECA3B", "#9D755D", "#FF9DA6", "#79706E"]

def gantt_figure(tasks, result, title=None, max_rows=25):
    """
    Diagramme de Gantt : une ligne par tâche.
    - bande claire = fenêtre autorisée [1, deadline]
    - bloc coloré  = créneau attribué (tâche retenue)
    - bande grise  = tâche rejetée
    """
    D = max(1, min(len(tasks), max(t.deadline for t in tasks)))
    chosen = {t.id: slot for slot, t in result.schedule.items()}
    selected = sorted((t for t in tasks if t.id in chosen), key=lambda t: chosen[t.id])
    rejected = sorted((t for t in tasks if t.id not in chosen), key=lambda t: -t.profit)
    rows = (selected + rejected)[:max_rows]

    fig = Figure(figsize=(9, 0.45 * len(rows) + 1.6))
    ax = fig.subplots()
    for y, task in enumerate(rows):
        window = min(task.deadline, D)
        if task.id in chosen:
            color = PALETTE[y % len(PALETTE)]
            ax.barh(y, window, left=0, height=0.6, color=color, alpha=0.18)
            ax.barh(y, 1, left=chosen[task.id] - 1, height=0.6, color=color,
                    edgecolor="black", linewidth=0.8)
            ax.text(chosen[task.id] - 0.5, y, f"{task.profit:g}", ha="center",
                    va="center", fontsize=8, color="white", fontweight="bold")
        else:
            ax.barh(y, window, left=0, height=0.6, color="#d9d9d9")
            ax.text(0.05, y, "rejetée", va="center", fontsize=8, color="#666666")
    ax.set_yticks(range(len(rows)))
    ax.set_yticklabels([f"{t.id} · {t.name} (p={t.profit:g}, d={t.deadline})" for t in rows],
                       fontsize=8)
    ax.invert_yaxis()
    ax.set_xlim(0, D)
    ax.set_xticks([i - 0.5 for i in range(1, D + 1)] if D <= 30 else [])
    ax.set_xticklabels([str(i) for i in range(1, D + 1)] if D <= 30 else [])
    ax.set_xlabel("Créneau")
    ax.grid(axis="x", alpha=0.25)
    ax.set_title(title or f"{result.algorithm} — profit total = {result.total_profit:g}")
    fig.tight_layout()
    return fig

def duel_figure(rows):
    """Brute Force vs Greedy : temps (échelle log) et nombre de sous-ensembles explorés."""
    ns = [r["n"] for r in rows]
    fig = Figure(figsize=(11, 4.2))
    ax1, ax2 = fig.subplots(1, 2)
    ax1.plot(ns, [r["brute_force_s"] for r in rows], "o-", color="#E45756", label="Brute Force")
    ax1.plot(ns, [r["greedy_s"] for r in rows], "o-", color="#54A24B", label="Greedy + DSU")
    ax1.set_yscale("log")
    ax1.set_xlabel("Nombre de tâches n")
    ax1.set_ylabel("Temps (secondes, échelle log)")
    ax1.set_title("Temps d'exécution")
    ax1.grid(True, which="both", alpha=0.3)
    ax1.legend()
    last = rows[-1]
    ax1.annotate(f"×{last['acceleration']:,.0f}".replace(",", " "),
                 (last["n"], last["greedy_s"]), textcoords="offset points",
                 xytext=(-48, 14), fontsize=9, color="#54A24B")

    ax2.bar(ns, [r["sous_ensembles"] for r in rows], color="#E45756", alpha=0.8,
            label="Brute Force : 2ⁿ − 1")
    ax2.bar(ns, [r["n"] for r in rows], color="#54A24B", label="Greedy : ~n placements")
    ax2.set_yscale("log")
    ax2.set_xlabel("Nombre de tâches n")
    ax2.set_ylabel("Candidats examinés (log)")
    ax2.set_title("Espace de recherche")
    ax2.grid(True, axis="y", which="both", alpha=0.3)
    ax2.legend()
    fig.tight_layout()
    return fig

def benchmark_figure(df, log_scale=True):
    """Temps moyens par algorithme en fonction de n."""
    fig = Figure(figsize=(10, 5))
    ax = fig.subplots()
    for name, group in df.groupby("algorithm"):
        ax.plot(group["n"], group["mean_seconds"], marker="o", label=name)
    if log_scale:
        ax.set_yscale("log")
    ax.set_xlabel("Nombre de tâches n")
    ax.set_ylabel("Temps moyen (secondes)" + (" — échelle log" if log_scale else ""))
    ax.set_title("Comparaison expérimentale des temps")
    ax.legend()
    ax.grid(True, which="both", alpha=0.3)
    fig.tight_layout()
    return fig
