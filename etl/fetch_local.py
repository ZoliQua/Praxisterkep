"""Archive the Hungarian sources that GitHub's runners cannot reach.

Usage (from a Hungarian connection, before the monthly run):
  python etl/fetch_local.py [--only eeszt|history|nfsz|waitlist]

EESZT (source H) answers the runners with 404 since 2026-10-18; NFSZ
(source O) and the NEAK waiting list (source S) time out from them. This
script downloads the same files the pipeline used to, into the same archive
folders, at the same pace (one request a second for EESZT). Commit
data/raw/ afterwards; the monthly workflow runs with HU_SOURCES_LOCAL=1 and
builds from what is archived, failing loudly once the newest copy is too old
(etl/run.py: EESZT_MAX_AGE_DAYS, NFSZ_MAX_AGE_MONTHS, WAITLIST_MAX_AGE_DAYS).
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

PARTS = ("eeszt", "history", "nfsz", "waitlist")


def eeszt() -> str:
    import fetch_eeszt
    for name, entity in fetch_eeszt.ENTITIES.items():
        fetch_eeszt.download(name, entity, size=500, sleep=1.0)
    return f"{len(fetch_eeszt.ENTITIES)} registers"


def history() -> str:
    import eeszt_history
    # downloads only the half-yearly snapshots not archived yet
    result = eeszt_history.build(fetch=True)
    return f"{result['stats']['snapshots']} snapshots"


def nfsz() -> str:
    import nfsz_jobseekers
    paths = nfsz_jobseekers.fetch(nfsz_jobseekers.documents())
    return f"{len(paths)} workbooks, newest {max(p.stem for p in paths)}"


def waitlist() -> str:
    import waitlist as wl
    result = wl.build(offline=False)  # archives data/raw/waitlist/<date>/
    return f"fetched {result['fetched']}"


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--only", choices=PARTS)
    args = ap.parse_args()
    failed = []
    for part in PARTS:
        if args.only and part != args.only:
            continue
        print(f"== {part}", flush=True)
        try:
            print(f"   OK: {globals()[part]()}")
        except Exception as exc:  # noqa: BLE001 — report every part
            print(f"   FAILED: {exc}")
            failed.append(part)
    if failed:
        sys.exit(f"failed: {', '.join(failed)}")
    print("Now commit data/raw/ (git add data/raw && git commit).")


if __name__ == "__main__":
    main()
