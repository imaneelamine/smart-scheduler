from structures.union_find import DisjointSet
from structures.segment_tree import SegmentTree

def test_dsu_successor():
    dsu = DisjointSet(5)
    assert dsu.find(5) == 5
    dsu.occupy(5)
    assert dsu.find(5) == 4
    dsu.occupy(4)
    assert dsu.find(5) == 3

def test_segment_tree_rightmost_free():
    tree = SegmentTree(5)
    assert tree.find_rightmost_free(4) == 4
    tree.occupy(4)
    assert tree.find_rightmost_free(4) == 3
    tree.occupy(3)
    assert tree.find_rightmost_free(4) == 2

def test_dsu_deep_chain_no_recursion_error():
    n = 20000
    dsu = DisjointSet(n)
    for slot in range(n, 0, -1):
        dsu.occupy(slot)
    assert dsu.find(n) == 0          # tous occupés -> sentinelle 0

def test_segment_tree_all_occupied_returns_zero():
    tree = SegmentTree(3)
    for slot in (3, 2, 1):
        tree.occupy(slot)
    assert tree.find_rightmost_free(3) == 0
