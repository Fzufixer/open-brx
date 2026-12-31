"""Offline sound catalogue queries. Never connect to a tagger."""
from contextlib import redirect_stderr, redirect_stdout
from io import StringIO

from brx_mcp.__main__ import _sounds


def query(ids):
    out, err = StringIO(), StringIO()
    with redirect_stdout(out), redirect_stderr(err):
        _sounds("ids:" + ids, None)
    return out.getvalue(), err.getvalue()


def test_mixed_ids_keep_the_matches_and_report_unknowns():
    expected, err = query("VA7H")
    assert "VA7H" in expected and "Unknown sound IDs" not in err
    out, err = query("nope, va7h, BAD_ID, NOPE")
    assert out == expected
    assert "Unknown sound IDs: NOPE, BAD_ID\n" in err


def test_all_unknown_ids_leave_stdout_empty():
    out, err = query("nope")
    assert not out
    assert "Unknown sound IDs: NOPE" in err
