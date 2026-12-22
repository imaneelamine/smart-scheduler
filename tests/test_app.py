"""Test headless de l'interface Streamlit (streamlit.testing)."""
import pytest
import os
st_testing = pytest.importorskip("streamlit.testing.v1")
APP = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "app.py")

def run_page(page, *clicks, timeout=60):
    at = st_testing.AppTest.from_file(APP, default_timeout=timeout).run()
    at.sidebar.radio[0].set_value(page).run()
    for label in clicks:
        next(b for b in at.button if b.label == label).click().run()
    return at

def test_all_pages_render_without_exception():
    for page in ["Dashboard", "Gestion des tâches", "Optimisation",
                 "Duel Glouton vs Exhaustif", "Laboratoire de benchmarks", "À propos"]:
        assert not run_page(page).exception, page

def test_optimisation_runs_and_agrees():
    at = run_page("Optimisation", "Exécuter les algorithmes")
    assert not at.exception
    assert any("même profit optimal" in s.value for s in at.success)

def test_duel_runs():
    at = run_page("Duel Glouton vs Exhaustif", "Lancer le duel")
    assert not at.exception
    assert any("optimal" in s.value for s in at.success)

def test_benchmark_runs():
    at = run_page("Laboratoire de benchmarks", "Lancer les benchmarks")
    assert not at.exception
