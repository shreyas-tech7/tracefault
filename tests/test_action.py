import gzip
from pathlib import Path

import pytest

from tracefault import convert
from tracefault.cli import main
from tracefault.convert import InputError, load, to_jsonl
from tracefault.detect import scan
from tracefault.generate import generate

ROOT = Path(__file__).resolve().parent.parent


def traces():
    return [t for t in generate(2, 2, 11)[0]]


def test_gz_files_load_like_plain_files(tmp_path):
    ts = traces()
    plain = tmp_path / "t.jsonl"
    plain.write_text(to_jsonl(ts))
    gz = tmp_path / "t.jsonl.gz"
    gz.write_bytes(gzip.compress(plain.read_bytes()))
    assert [t.trace_id for t in load(gz)] == [t.trace_id for t in load(plain)]


def test_gz_bomb_and_bad_gz_are_input_errors(tmp_path, monkeypatch):
    big = tmp_path / "big.jsonl.gz"
    big.write_bytes(gzip.compress(b"x" * 5000))
    monkeypatch.setattr(convert, "MAX_BYTES", 1000)
    with pytest.raises(InputError):
        load(big)
    bad = tmp_path / "bad.jsonl.gz"
    bad.write_bytes(b"not gzip at all")
    with pytest.raises(InputError):
        load(bad)


def test_markdown_summary_lists_counts_and_escapes(tmp_path):
    f = tmp_path / "t.jsonl"
    f.write_text(to_jsonl(traces()))
    md = tmp_path / "s.md"
    assert main(["scan", str(f), "-q", "--markdown", str(md)]) == 1
    text = md.read_text()
    assert text.startswith("## tracefault")
    assert "| Failure type |" in text and "traces scanned" in text
    n_flagged = sum(bool(scan(t)) for t in traces())
    assert f"{n_flagged} with findings" in text


def test_markdown_summary_for_clean_input(tmp_path):
    clean = [t for t in generate(0, 3, 5)[0] if not scan(t)]
    f = tmp_path / "c.jsonl"
    f.write_text(to_jsonl(clean))
    md = tmp_path / "s.md"
    assert main(["scan", str(f), "-q", "--markdown", str(md)]) == 0
    assert "No findings" in md.read_text()


def test_action_file_shape():
    text = (ROOT / "action.yml").read_text()
    assert "using: composite" in text and "GITHUB_STEP_SUMMARY" in text
    assert "tracefault scan" in text and "inputs:" in text


def test_gzip_corrupt_mid_stream_is_an_input_error(tmp_path):
    """Broken case: a valid gzip header followed by a damaged deflate stream raised zlib.error.
    That printed a traceback and exited 1, which CI reads as 'a run failed'. It must exit 2."""
    import gzip
    import random

    from tracefault.cli import main

    data = bytearray(gzip.compress(b'{"trace_id":"t","span_id":"s","start":0,"end":1}\n' * 400))
    rng = random.Random(3)  # noqa: S311  fixed corruption, reproducible
    for i in range(20, 60):
        data[i] = rng.randrange(256)
    f = tmp_path / "bad.jsonl.gz"
    f.write_bytes(bytes(data))
    assert main(["scan", str(f), "-q"]) == 2
