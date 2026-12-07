import json

from tracefault import baseline
from tracefault.cli import main
from tracefault.cluster import signature
from tracefault.convert import to_jsonl
from tracefault.detect import scan
from tracefault.generate import generate


def traces_with_findings(n=8):
    ts, truth = generate(2, 2, 11)
    return [t for t in ts if scan(t)][:n]


def test_fingerprint_ignores_ids():
    t = traces_with_findings(1)[0]
    f = scan(t)[0]
    assert baseline.fingerprint(t, f) == signature(t, f)
    assert t.trace_id not in baseline.fingerprint(t, f)


def test_write_load_roundtrip(tmp_path):
    ts = traces_with_findings()
    pairs = [(t, f) for t in ts for f in scan(t)]
    p = tmp_path / "accepted.json"
    baseline.write(p, pairs)
    accepted = baseline.load(p)
    assert accepted == {baseline.fingerprint(t, f) for t, f in pairs}
    kept, ignored = baseline.apply(pairs, accepted)
    assert kept == [] and len(ignored) == len(pairs)


def test_bad_baseline_file_is_an_input_error(tmp_path):
    p = tmp_path / "b.json"
    p.write_text("{not json")
    try:
        baseline.load(p)
    except baseline.InputError:
        return
    raise AssertionError("expected InputError")


def test_cli_baseline_flow(tmp_path, capsys):
    ts = traces_with_findings()
    f = tmp_path / "t.jsonl"
    f.write_text(to_jsonl(ts))
    acc = tmp_path / "acc.json"
    assert main(["scan", str(f), "-q", "--write-baseline", str(acc)]) == 1
    assert json.loads(acc.read_text())["accepted"]
    assert main(["scan", str(f), "-q", "--baseline", str(acc)]) == 0
    assert "ignored by baseline" in capsys.readouterr().out
    # A trace type that is not in the baseline still fails.
    other = [t for t in generate(2, 2, 12)[0] if scan(t)]
    g = tmp_path / "o.jsonl"
    g.write_text(to_jsonl(other))
    assert main(["scan", str(g), "-q", "--baseline", str(acc)]) == 1
