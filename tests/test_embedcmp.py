import pytest
from builders import B

from tracefault import embedcmp
from tracefault.detect import load_thresholds


def test_purity_known_values():
    assert embedcmp.purity([0, 0, 1, 1], ["a", "a", "b", "b"]) == 1.0
    assert embedcmp.purity([0, 0, 0, 0], ["a", "a", "b", "b"]) == 0.5
    assert embedcmp.purity([0, 1, 2, 3], ["a", "a", "b", "b"]) == 1.0  # singletons are always pure


def test_agglomerate_groups_close_vectors_and_hits_k():
    v = [[1.0, 0.0], [0.99, 0.1], [0.0, 1.0], [0.1, 0.99], [-1.0, 0.0]]
    a = embedcmp.agglomerate(v, 3)
    assert len(set(a)) == 3 and a[0] == a[1] and a[2] == a[3] and a[4] not in (a[0], a[2])
    assert len(set(embedcmp.agglomerate(v, 1))) == 1
    assert len(set(embedcmp.agglomerate(v, 9))) == 5


def test_agglomerate_rejects_bad_k():
    with pytest.raises(ValueError):
        embedcmp.agglomerate([[1.0]], 0)


def test_items_carry_text_without_the_detector_name_and_a_gold_category():
    b = B()
    for _ in range(3):
        b.tool("get_weather", error="ServiceUnavailable: 503")
    t = b.build()
    cases = [{"id": "R1", "trace_id": "x", "source": "record", "labels": ["tool_error_loop"]}]
    items = embedcmp.items({"x": t}, cases, load_thresholds())
    tel = [i for i in items if i["type"] == "tool_error_loop"]
    assert tel and tel[0]["gold"] == "tool_error_loop"
    assert "tool_error_loop" not in tel[0]["text"] and "get_weather" in tel[0]["text"]
    cases[0]["labels"] = []
    assert all(i["gold"] == "false_alarm" for i in embedcmp.items({"x": t}, cases, load_thresholds()))


def test_compare_reports_both_methods_at_the_same_k():
    its = [
        {"type": "t1", "gold": "a", "signature": "s1", "text": "x"},
        {"type": "t1", "gold": "a", "signature": "s1", "text": "y"},
        {"type": "t2", "gold": "false_alarm", "signature": "s2", "text": "z"},
    ]
    r = embedcmp.compare(its, [[1.0, 0.0], [0.9, 0.1], [0.0, 1.0]])
    assert r["k"] == 2 and r["signature"]["purity"]["n"] == 3 and r["embedding"]["purity"]["n"] == 3
    assert r["coarse"]["by_detector_type"]["clusters"] == 2 and r["signature"]["singleton_clusters"] == 1
