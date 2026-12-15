"""nfsz.munka.hu omits its intermediates (2026-12); the bundle must add them
to certifi's roots, not replace them."""
from pathlib import Path

import certifi

import nfsz_jobseekers


def test_bundle_is_certifi_plus_the_chain():
    bundle = Path(nfsz_jobseekers._ca_bundle()).read_text(encoding="utf-8")
    roots = Path(certifi.where()).read_text(encoding="utf-8")
    assert bundle.startswith(roots)
    assert bundle.count("BEGIN CERTIFICATE") == roots.count("BEGIN CERTIFICATE") + 2
    # the old Microsec root the chain hangs from must still be trusted
    assert "Microsec e-Szigno Root CA 2009" in roots
