"""Pipeline entrypoint: fetch -> parse -> geocode -> validate -> build.

Usage: python etl/run.py --month 2026-08 [--kind dental|gp|all] [--skip-geocode]
"""
from __future__ import annotations

import argparse
import json
import os
import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import address
import parse_dental
import parse_gp
import parse_okfo
import parse_registry
from build import attach_geocodes, build_history, build_snapshot, write_outputs
from fetch_neak import fetch_month
from geocode import geocode_site, load_cache
from pipeline import Step, run_steps
from validate import (
    previous_month_count,
    validate_records,
    validate_snapshot,
    validate_statement_month,
)

ROOT = Path(__file__).resolve().parent.parent
RAW_DIR = ROOT / "data" / "raw"
# how old an archived EESZT register may be before a failed download stops
# being an inconvenience and starts being stale data
EESZT_MAX_AGE_DAYS = 45
# EESZT, NFSZ and the NEAK waiting list do not answer GitHub's runners (EESZT
# with 404 since 2026-10-18, the other two with connect timeouts). With
# HU_SOURCES_LOCAL=1 (set in the monthly workflow) the run asks none of them
# and builds from the registers etl/fetch_local.py archived from a Hungarian
# connection, as long as the newest is within these limits.
HU_SOURCES_LOCAL = os.environ.get("HU_SOURCES_LOCAL") == "1"
WAITLIST_MAX_AGE_DAYS = 45
NFSZ_MAX_AGE_MONTHS = 3  # NFSZ publishes a month or two behind


def _tidy_addresses(parsed: dict[str, tuple[list, list, list]],
                    cache: dict) -> int:
    """One spelling per surgery, across everything this month parsed.

    The registry is typed by hand and the same clinic reaches us under four
    spellings; etl/address.py decides which one to show, and the decisions are
    pinned in its cache so that a later month cannot relabel a surgery behind
    the reader's back.

    Both branches and both kinds of list are tidied in one pass, on purpose.
    A dental row typed "Fő u. 179." and a GP row typed "Fő út 179." are the
    same door, and a vacant district's site is the same kind of address as a
    filled one's — resolved apart, a settlement keeps both spellings and the
    geocoder is asked the same question twice.
    """
    entries: list = []
    for vacant, dissolved, registry in parsed.values():
        entries.extend(registry)
        entries.extend(site for praxis in [*vacant, *dissolved]
                       for site in praxis.get("sites", []))
    return address.normalize_entries(entries, cache=cache)


def _parse_kind(kind: str, raw: Path, month: str) -> tuple[list, list, list]:
    """Returns (vacant, dissolved, registry) for one kind.

    Only the PDFs carry a statement month, and only they are checked against
    the requested one. The registry XLS files have no date anywhere in them
    (the first row is the list's title, then the header), so there is nothing
    to assert; what stands in for it is the ±15 % row-count guard in
    validate.py and the fact that both are fetched in the same run as the
    PDFs.
    """
    if kind == "dental":
        for pdf in ("dental_vacant.pdf", "dental_vacant_dissolved.pdf"):
            validate_statement_month(
                parse_dental.extract_statement_month(raw / pdf), month
            )
        return (
            parse_dental.parse_vacant(raw / "dental_vacant.pdf"),
            parse_dental.parse_dissolved(raw / "dental_vacant_dissolved.pdf"),
            parse_registry.parse(raw / "dental_registry.xls"),
        )
    validate_statement_month(
        parse_dental.extract_statement_month(raw / "gp_vacant.pdf"), month
    )
    # NEAK publishes no dissolved (megszűnt) list for GP services
    return (
        parse_gp.parse_vacant(raw / "gp_vacant.pdf"),
        [],
        parse_gp.parse_registry(raw / "gp_registry.xls"),
    )


def nfsz_age_problem(raw: Path, today: date | None = None) -> str | None:
    """None if the newest archived NFSZ workbook is recent enough."""
    today = today or date.today()
    months = sorted(p.stem for p in raw.glob("????-??.xlsx"))
    if not months:
        return "no workbook archived"
    y, m = map(int, months[-1].split("-"))
    behind = (today.year - y) * 12 + today.month - m
    if behind > NFSZ_MAX_AGE_MONTHS:
        return f"newest workbook is {months[-1]}, {behind} months behind"
    return None


def waitlist_age_problem(raw: Path, today: date | None = None) -> str | None:
    """None if the newest archived waiting-list fetch is recent enough."""
    today = today or date.today()
    dates = sorted(p.parent.name for p in raw.glob("????-??-??/tables.json"))
    if not dates:
        return "nothing archived"
    age = (today - date.fromisoformat(dates[-1])).days
    if age > WAITLIST_MAX_AGE_DAYS:
        return f"newest fetch is {dates[-1]}, {age} days old"
    return None


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--month", default=date.today().strftime("%Y-%m"))
    parser.add_argument("--kind", choices=("dental", "gp", "all"), default="all")
    parser.add_argument(
        "--skip-geocode", action="store_true",
        help="use only cached coordinates (no Nominatim requests)",
    )
    parser.add_argument(
        "--rebuild-roads", action="store_true",
        help="rebuild the OSM road graph even if one is already present",
    )
    args = parser.parse_args()
    month = args.month
    kinds = ("dental", "gp") if args.kind == "all" else (args.kind,)

    print(f"[1/5] fetch {month}")
    fetch_month(month, only_kind=None)
    raw = RAW_DIR / month

    snapshots: dict[str, dict] = {}
    cache = load_cache()
    addr_cache = address.load_cache()
    parsed: dict[str, tuple[list, list, list]] = {}
    for kind in kinds:
        print(f"[2/5] parse {kind}")
        parsed[kind] = _parse_kind(kind, raw, month)
        vacant, dissolved, registry = parsed[kind]
        print(f"      vacant={len(vacant)} dissolved={len(dissolved)} "
              f"registry={len(registry)}")
    tidied = _tidy_addresses(parsed, addr_cache)
    address.save_cache(addr_cache)
    print(f"      addresses given one spelling: {tidied}")

    for kind in kinds:
        vacant, dissolved, registry = parsed[kind]

        print(f"[3/5] geocode {kind}")
        if not args.skip_geocode:
            for r in vacant + dissolved:
                for s in r["sites"]:
                    geocode_site(s["postalCode"], s["settlement"], s["address"], cache)
        attach_geocodes(vacant + dissolved, cache)

        # OKFŐ long-term flags (supplementary: a failure must not block the
        # NEAK pipeline — it is reported and the month builds without flags)
        long_term_as_of = None
        try:
            okfo_path = parse_okfo.fetch(month, kind)
            as_of, rows = parse_okfo.parse(okfo_path, kind)
            drift = abs((int(month[:4]) * 12 + int(month[5:7]))
                        - (int(as_of[:4]) * 12 + int(as_of[5:7])))
            if drift > 2:
                print(f"      WARNING: OKFŐ list as-of {as_of} too far from "
                      f"{month}; skipping long-term flags")
            else:
                matched, unmatched = parse_okfo.apply_longterm(vacant + dissolved, rows)
                long_term_as_of = as_of
                print(f"      okfő: {len(rows)} rows, {matched} matched"
                      + (f", {unmatched} UNMATCHED" if unmatched else ""))
        except Exception as exc:
            print(f"      WARNING: OKFŐ long-term list unavailable: {exc}")

        print(f"[4/5] validate {kind}")
        validate_records(vacant + dissolved, previous_month_count(month, kind),
                         vacant_count=len(vacant))
        snapshot = build_snapshot(month, kind, vacant, dissolved, registry,
                                  long_term_as_of=long_term_as_of)
        validate_snapshot(snapshot)
        snapshots[kind] = snapshot

    print("[5/5] build")
    for path in write_outputs(snapshots, month):
        print(f"      wrote {path}")
    print(f"      wrote {build_history()}")

    # Everything below is a supplement or an analysis: it may fail without
    # stopping the release, but it may not fail quietly. Steps declare what
    # they need, the runner skips those whose input did not rebuild, and the
    # outcome lands in data/pipeline.json for the workflow to check.
    print("[+] supplements and analyses")
    eeszt_date = None

    def write(module, result) -> str:
        module.OUT.write_text(
            json.dumps(result, ensure_ascii=False, separators=(",", ":")) + "\n",
            encoding="utf-8")
        return module.OUT.name

    def outcomes_step() -> str:
        """outcomes.json, and the landing's two headline findings beside it."""
        import outcomes
        result = outcomes.build()
        name = write(outcomes, result)
        outcomes.HIGHLIGHTS.write_text(
            json.dumps(outcomes.highlights(result), ensure_ascii=False) + "\n",
            encoding="utf-8")
        return (f"{name} + {outcomes.HIGHLIGHTS.name}, {len(result['districts'])} járás, "
                f"{len(result['correlations']['pairs'])} pairs")

    def step_eeszt() -> str:
        nonlocal eeszt_date
        import build_eeszt
        import fetch_eeszt
        today = date.today()
        stale = []
        for name, entity in fetch_eeszt.ENTITIES.items():
            try:
                if HU_SOURCES_LOCAL:
                    raise RuntimeError("not asked from this runner (HU_SOURCES_LOCAL)")
                fetch_eeszt.download(name, entity, size=500, sleep=1.0)
            except Exception as exc:  # the portal has bad days
                # October 2026 is what this is for: the portal answered 404 for
                # one register and took every analysis built on EESZT down with
                # it. An archived register is still a published fact, so the
                # run continues with it — and says how old it is, rather than
                # letting it pass for today's.
                archived = build_eeszt.latest_date(name)
                age = (today - date.fromisoformat(archived)).days
                if age > EESZT_MAX_AGE_DAYS:
                    raise RuntimeError(
                        f"{name}: the download failed ({exc}) and the newest "
                        f"archived register is {archived}, {age} days old") from exc
                print(f"      WARNING: {name} did not refresh ({exc}); "
                      f"keeping the register of {archived}, {age} days old")
                stale.append(f"{name} {archived} ({age} d)")
        eeszt_date = build_eeszt.latest_date()
        out = build_eeszt.build(eeszt_date)
        build_eeszt.OUT.write_text(
            json.dumps(out, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
        note = f"{build_eeszt.OUT.name}, registers of {eeszt_date}"
        return note + (f" — NOT refreshed today: {', '.join(stale)}" if stale else "")

    def archived_hu(module_name, describe, newest_age):
        """A Hungarian source the runner cannot reach: build from its archive."""
        def run() -> str:
            if not HU_SOURCES_LOCAL:
                return simple(module_name, describe)()
            module = __import__(module_name)
            problem = newest_age(module.RAW)
            if problem:
                raise RuntimeError(f"{module_name}: {problem} — run etl/fetch_local.py")
            result = module.build(offline=True)
            return f"{write(module, result)}{describe(result)} (archived copy)"
        return run

    def simple(module_name, describe=None, args=()):
        """A step that builds from its own inputs and writes its own file."""
        def run() -> str:
            module = __import__(module_name)
            result = module.build(*args() if callable(args) else args)
            if module_name == "centroids":
                result.pop("missing", None)
            name = write(module, result)
            return f"{name}{describe(result) if describe else ''}"
        return run

    def europe_step() -> str:
        import eu_compare
        out, geometry = eu_compare.build()
        eu_compare.write(out, geometry)
        return (f"europe.json + geo/europe.json, {len(out['indicators'])} indicators, "
                f"{len(out['regional']['values'])} regions")

    def history_step() -> str:
        import eeszt_history
        # fetch=True downloads only the snapshots that are not archived yet,
        # which is how the timeline picks up each new half year on its own
        result = eeszt_history.build(fetch=not HU_SOURCES_LOCAL)
        st = write(eeszt_history, result)
        return (f"{st}, {result['stats']['snapshots']} snapshots, "
                f"{result['stats']['unitsNewerThanWindow']} services under a "
                "unit newer than the window")

    def roads_step() -> str:
        import numpy as np
        import roads
        if roads.OUT.exists() and not args.rebuild_roads:
            return f"{roads.OUT.name} already built"
        graph = roads.build(roads.fetch())
        roads.OUT.parent.mkdir(parents=True, exist_ok=True)
        np.savez_compressed(roads.OUT, **graph)
        return f"{roads.OUT.name} from {graph['source'][0]}"

    def transit_step() -> str:
        import transit
        result = transit.build(transit.fetch())
        return f"{write(transit, result)}, feed {result['feedVersion']}"

    steps = [
        Step("eeszt", "EESZT master registers", step_eeszt,
             output=ROOT / "data" / "eeszt.json"),
        Step("dental_extra", "dental services outside the districts",
             simple("build_dental_extra", args=lambda: (month, eeszt_date)),
             needs=("eeszt",), output=ROOT / "data" / "dental_extra.json"),
        Step("crosscheck", "cross-check of the unpaired records",
             simple("crosscheck", args=lambda: (eeszt_date,)),
             needs=("eeszt",), output=ROOT / "data" / "crosscheck.json"),
        Step("providers", "provider register",
             simple("providers", args=lambda: (eeszt_date,),
                    describe=lambda r: f", {r['stats']['providers']} providers"),
             needs=("eeszt",), output=ROOT / "data" / "providers.json"),
        Step("gyse", "medical-aid retailers",
             simple("gyse", describe=lambda r: f", {r['stats']['premises']} premises"),
             needs=("eeszt",), output=ROOT / "data" / "gyse.json"),
        Step("operating", "operating level",
             simple("operating", args=lambda: (eeszt_date,),
                    describe=lambda r: f", {r['stats']['noLicence']} without a licence"),
             needs=("eeszt", "crosscheck", "providers"),
             output=ROOT / "data" / "operating.json"),
        Step("officialmap", "NEAK's own provider link",
             simple("officialmap",
                    describe=lambda r: f", {r['stats']['differ']} differences"),
             needs=("operating",), output=ROOT / "data" / "officialmap.json"),
        # NEAK's monthly referral master list: the FIN -> institution
        # crosswalk, and the entry/exit log that stands in for the dissolved
        # list NEAK does not publish for GP
        Step("referral", "referral master list",
             simple("referral", args=lambda: (month,),
                    describe=lambda r: f", {r['stats']['exited']} codes left, "
                                       f"{r['stats']['entered']} entered"),
             output=ROOT / "data" / "referral.json"),
        Step("pharmacy", "contracted pharmacies",
             simple("pharmacy", args=lambda: (month,),
                    describe=lambda r: f", {r['stats']['pharmacies']} pharmacies"),
             output=ROOT / "data" / "pharmacy.json"),
        # how old the organisational unit behind a district is, from the
        # licence register's dated snapshots — the one register that answers
        # for the past
        Step("licence_history", "unit age from the licence snapshots",
             history_step, needs=("eeszt", "providers"),
             output=ROOT / "data" / "licence_history.json"),
        Step("specialist", "specialist institutions",
             simple("specialist", args=lambda: (month,)),
             output=ROOT / "data" / "specialist.json"),
        Step("vedono", "health-visitor branch",
             simple("vedono", describe=lambda r: f", {r['stats']['services']} services"),
             needs=("eeszt",), output=ROOT / "data" / "vedono.json"),
        Step("access", "distance to the nearest surgery", simple("access"),
             output=ROOT / "data" / "access.json"),
        Step("risk", "vacancy risk", simple("risk"),
             output=ROOT / "data" / "risk.json"),
        Step("ksh_age", "age composition", simple("ksh_age"),
             output=ROOT / "data" / "age.json"),
        # the rest of the census: education, work, digital skills, housing,
        # households of only the old
        Step("census", "census living conditions",
             simple("ksh_census",
                    describe=lambda r: f", {len(r['settlements'])} settlements"),
             output=ROOT / "data" / "census.json"),
        Step("centroids", "settlement coordinates", simple("centroids"),
             output=ROOT / "data" / "geo" / "settlements.geojson"),
        Step("emergency", "on-call and emergency points", simple("emergency"),
             needs=("eeszt", "centroids"), output=ROOT / "data" / "emergency.json"),
        Step("roads", "road graph", roads_step,
             output=ROOT / "data" / "geo" / "road_graph.npz"),
        Step("traveltime", "driving times", simple("traveltime"),
             needs=("roads", "centroids", "emergency", "specialist", "gyse",
                    "pharmacy"),
             output=ROOT / "data" / "traveltime.json"),
        Step("survival", "survival analysis", simple("survival"),
             output=ROOT / "data" / "survival.json"),
        # risk and survival together: how many districts will be vacant in a year
        Step("forecast", "twelve-month vacancy forecast", simple("forecast"),
             needs=("risk", "survival"), output=ROOT / "data" / "forecast.json"),
        Step("coverage", "settlement coverage", simple("coverage"),
             needs=("ksh_age",), output=ROOT / "data" / "coverage.json"),
        Step("transit", "public-transport reach", transit_step,
             needs=("traveltime",), output=ROOT / "data" / "transit.json"),
        Step("composite", "composite index", simple("composite"),
             needs=("coverage", "traveltime", "transit", "risk", "ksh_age",
                    "specialist"),
             output=ROOT / "data" / "composite.json"),
        Step("clusters", "care deserts", simple("clusters"),
             needs=("composite",), output=ROOT / "data" / "clusters.json"),
        # how long the physician now holding a district has held it, read out
        # of our own archive of monthly snapshots
        Step("tenure", "how long districts have been filled",
             simple("tenure",
                    describe=lambda r: f", {r['stats']['dental']['snapshots']} dental "
                                       f"and {r['stats']['gp']['snapshots']} GP snapshots"),
             output=ROOT / "data" / "tenure.json"),
        # how often a district changes physician — the archive's own answer
        Step("fluctuation", "physician turnover from the archive",
             simple("fluctuation",
                    describe=lambda r: f", {r['kinds']['gp']['recentChanges']} GP and "
                                       f"{r['kinds']['dental']['recentChanges']} dental "
                                       "changes in the last year"),
             needs=("tenure",), output=ROOT / "data" / "fluctuation.json"),
        # what changed between the archived months: month by month this
        # year, year by year before it (elemzo.html, "Mi változott?")
        Step("changes", "month-to-month and year-to-year changes",
             simple("changes",
                    describe=lambda r: f", {len(r['kinds']['gp']['monthly'])} GP and "
                                       f"{len(r['kinds']['dental']['monthly'])} dental month pairs"),
             needs=("fluctuation",), output=ROOT / "data" / "changes.json"),
        # the GP practices without a district obligation (TN), which the
        # district denominator leaves out, counted in every archived registry
        Step("nonterritorial", "GP practices without a district obligation",
             simple("nonterritorial",
                    describe=lambda r: f", TN {r['span']['start']} -> {r['span']['end']} "
                                       f"({r['span']['from']} -> {r['span']['to']})"),
             output=ROOT / "data" / "nonterritorial.json"),
        # outcomes and circumstances, from outside the health registers:
        # what a vacancy costs (deaths), and where it is hardest to fill
        # (income, work, people leaving)
        Step("mortality", "avoidable mortality by járás (NNGYK)",
             simple("nngyk_mortality",
                    describe=lambda r: f", {r['year']}, {r['counts']['districts']} járás"),
             output=ROOT / "data" / "mortality.json"),
        # where Hungary stands in Europe — the country, never the járás
        Step("eurostat", "avoidable mortality, Hungary and the EU (Eurostat)",
             simple("eurostat_avoidable",
                    describe=lambda r: f", {r['years'][0]}–{r['years'][-1]}"),
             output=ROOT / "data" / "eurostat.json"),
        # the same questions asked of the EU and the UK (Eurostat, OECD),
        # and of the NUTS 2 regions on either side of Hungary's borders
        Step("europe", "primary care across Europe (Eurostat, OECD)", europe_step,
             output=ROOT / "data" / "europe.json"),
        Step("territorial", "income, births, migration (KSH TIMEA)",
             simple("ksh_timea",
                    describe=lambda r: f", {r['counts']['settlements']} settlements, "
                                       f"{r['years'][0]}–{r['years'][-1]}"),
             output=ROOT / "data" / "territorial.json"),
        Step("jobseekers", "registered jobseekers (NFSZ)",
             archived_hu("nfsz_jobseekers",
                         lambda r: f", {r['counts']['settlements']} settlements, "
                                   f"latest {r['latest']}",
                         nfsz_age_problem),
             output=ROOT / "data" / "jobseekers.json"),
        # NEAK's settlement and practice-right grants, followed through the
        # monthly archive to what became of each district
        Step("grants", "settlement grants and their outcome (NEAK)",
             simple("neak_grants",
                    describe=lambda r: ", " + ", ".join(
                        f"{k} {len(v['winners'])}" for k, v in r["kinds"].items())),
             output=ROOT / "data" / "grants.json"),
        # the analyses turned inside out: one record per settlement, which
        # the build then bakes into a static page for each of them
        # four from outside the NEAK registers (sources S-V); the two foreign
        # ones build from their archive, refreshed by hand on a new release
        Step("waitlist", "surgical waiting lists (NEAK)",
             archived_hu("waitlist",
                         lambda r: f", {r['stats']['lists']} lists of "
                                   f"{r['stats']['procedures']} procedures",
                         waitlist_age_problem),
             output=ROOT / "data" / "waitlist.json"),
        Step("hospital_access", "hospital access in Europe (Eurostat GISCO)",
             simple("hospital_access",
                    describe=lambda r: f", {r['version']}, {r['year']}"),
             needs=("traveltime",), output=ROOT / "data" / "hospital_access.json"),
        Step("neighbours", "missing primary care next door (ÚDZS)",
             simple("neighbours",
                    describe=lambda r: f", Slovakia {r['slovakia']['asOf']}"),
             output=ROOT / "data" / "neighbours.json"),
        Step("settlements", "settlement profiles", simple("settlements"),
             needs=("coverage", "composite", "traveltime", "transit", "ksh_age",
                    "clusters", "gyse", "vedono", "pharmacy", "tenure", "census",
                    "grants", "mortality", "territorial", "jobseekers"),
             output=ROOT / "data" / "settlements.json"),
        # the same profiles sliced by county and cut to what a county page
        # shows: the middle level the site jumped over
        Step("county_profiles", "county profiles",
             simple("county_profiles",
                    describe=lambda r: f", {len(r['counties'])} counties"),
             needs=("settlements", "fluctuation", "emergency", "ksh_age"),
             output=ROOT / "data" / "counties.json"),
        # how developed each járás is, by the state's own standing measure
        Step("district_development", "járás development",
             simple("district_development",
                    describe=lambda r: f", {r['counts']['districts']} districts"),
             output=ROOT / "data" / "district_development.json"),
        # and one level further down: the járás, which is where the district
        # seat and the on-call point actually are
        Step("district_profiles", "járás profiles",
             simple("district_profiles",
                    describe=lambda r: f", {len(r['districts'])} districts"),
             needs=("settlements", "emergency", "district_development"),
             output=ROOT / "data" / "districts.json"),
        Step("communities", "collegial praxis communities (OKFŐ)",
             simple("communities",
                    describe=lambda r: f", {r['stats']['communities']} communities"),
             needs=("district_profiles",), output=ROOT / "data" / "communities.json"),
        # what a vacancy goes with: deaths, money, work, people leaving —
        # and the four cross-readings of the existing data
        Step("outcomes", "outcomes against vacancy", outcomes_step,
             needs=("mortality", "territorial", "jobseekers", "district_profiles",
                    "county_profiles", "settlements", "clusters", "census", "grants",
                    "forecast", "traveltime", "eurostat"),
             output=ROOT / "data" / "outcomes.json"),
    ]
    run_steps(steps, month)
    print("done")


if __name__ == "__main__":
    main()
