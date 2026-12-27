"""The archive guards for the sources GitHub's runners cannot reach."""
from datetime import date

import run


def test_nfsz_age(tmp_path):
    assert run.nfsz_age_problem(tmp_path) == "no workbook archived"
    (tmp_path / "2026-09.xlsx").write_bytes(b"")
    assert run.nfsz_age_problem(tmp_path, date(2026, 12, 27)) is None
    assert "4 months behind" in run.nfsz_age_problem(tmp_path, date(2027, 1, 2))


def test_waitlist_age(tmp_path):
    assert run.waitlist_age_problem(tmp_path) == "nothing archived"
    (tmp_path / "2026-11-22").mkdir()
    (tmp_path / "2026-11-22" / "tables.json").write_text("{}")
    assert run.waitlist_age_problem(tmp_path, date(2027, 1, 6)) is None
    assert "46 days old" in run.waitlist_age_problem(tmp_path, date(2027, 1, 7))
