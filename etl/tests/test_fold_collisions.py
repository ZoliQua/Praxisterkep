"""Komló and Kömlő, Komoró and Kömörő fold onto one key.

A folded dictionary key once gave Kömlő Komló's coordinate, surgeries,
pharmacies and bus stops, and Kömörő Komoró's. These tests pin the key, the
settlement coordinates and the guard that keeps the collision list current.
"""
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import centroids  # noqa: E402
from parse_dental import ParseError  # noqa: E402
from parse_ksh import FOLD_COLLISIONS, KshRef, fold_settlement, load_reference, normalize_settlement  # noqa: E402


def entry(name, ksh, county="Heves"):
    return {"name": name, "kshId": ksh, "county": county, "district": "", "districtSeat": False,
            "population": 1, "isDistrictOfCapital": False}


def test_a_colliding_pair_keeps_two_keys():
    assert normalize_settlement("Komló") != normalize_settlement("Kömlő")
    assert normalize_settlement("Komoró") != normalize_settlement("Kömörő")
    # spelling variants of one place still meet
    assert normalize_settlement(" KÖMLŐ ") == normalize_settlement("Kömlő")
    # a name without its accents matches neither of the pair
    assert normalize_settlement("Komlo") not in {normalize_settlement("Komló"), normalize_settlement("Kömlő")}


def test_other_names_still_fold():
    assert normalize_settlement("Győr") == normalize_settlement("Gyor") == "gyor"
    assert normalize_settlement("Budapest XIV. kerület") == normalize_settlement("Budapest 14. ker.")
    assert fold_settlement("Kömlő") == fold_settlement("Komló") == "komlo"


def test_lookup_still_reads_the_accents_the_source_kept():
    ref = KshRef([entry("Komló", "1", "Baranya"), entry("Kömlő", "2")])
    assert ref.lookup("Kömlo")["kshId"] == "2"  # the dental list drops ő, not ö
    assert ref.lookup("Komló")["kshId"] == "1"
    assert ref.lookup("Komlo") is None


def test_an_unknown_collision_fails_the_load():
    with pytest.raises(ParseError, match="FOLD_COLLISIONS"):
        KshRef([entry("Sárd", "1"), entry("Sard", "2")])


def test_the_collision_list_matches_the_gazetteer():
    ref = load_reference()
    if ref is None:
        pytest.skip("no archived gazetteer")
    assert set(ref.collided) == FOLD_COLLISIONS


def test_centroids_prefer_the_ksh_code_then_the_exact_name():
    places = centroids.Places([
        {"lat": 46.19, "lon": 18.26, "tags": {"name": "Komló", "ksh_ref": "26408"}},
        {"lat": 47.60, "lon": 20.44, "tags": {"name": "Kömlő"}},
        {"lat": 48.30, "lon": 22.12, "tags": {"name": "Komoró"}},
        {"lat": 48.03, "lon": 22.59, "tags": {"name": "Kömörő"}},
        {"lat": 47.0, "lon": 19.0, "tags": {"name": "Gyor"}},
    ])
    assert places.find("26408", "Komló") == (46.19, 18.26)
    assert places.find("14535", "Kömlő") == (47.60, 20.44)
    assert places.find("27146", "Komoró") == (48.30, 22.12)
    assert places.find("23612", "Kömörő") == (48.03, 22.59)
    assert places.find("x", "Győr") == (47.0, 19.0)  # folded, and unique
    assert places.find("x", "Komlo") is None  # folded onto two places: no guess
