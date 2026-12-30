"""Host-side package validator for the design package (not a Unity runtime test)."""
import csv
import json
import re
import subprocess
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / ".docs" / "gameplan"
REG = DOCS / "registers"

from spec_paintings import (PAINTINGS, CANONICAL_SITES, PIGMENTS, HUES, TONES, WEAVES, TOOLS, KEEPSAKES,
                            STUDIO_RESTORATIONS, TOOL_FINISHES, ENDINGS)
from spec_assets import ASSETS, SOURCE_ONLY_BASE, MESHES, all_visual_outputs
from spec_audio import ANIMATIONS, SFX, MUSIC, HAPTICS, sfx_outputs, music_outputs
from build_ui_md import S
from build_test_notes_md import TC

errors = []
checks = []


def check(name, cond, detail=""):
    checks.append((name, bool(cond), detail))
    if not cond:
        errors.append(f"{name}: {detail}")


def read(path):
    p = Path(path)
    return p.read_text(encoding="utf-8") if p.exists() else ""


# 1. required files
REQUIRED = ["GAME-DESIGN.md", "PROGRESS.md", "profile.md", "module-activation.md", "reuse-register.csv",
            "mechanics.md", "reward-map.md", "ethics-audit.md", "test-notes.md", "screens-and-ui.md", "levels.md",
            "narrative.md", "economy.md", "art-assets.md", "animation-audio.md", "technical-plan.md",
            "accessibility-localization.md", "release-legal.md", "asset-engine.md", "deliverable-manifest.md",
            "registers/requirements.md", "registers/id-registry.md", "registers/assumptions.md",
            "registers/decision-log.md", "registers/open-questions.md", "registers/risk-register.md",
            "registers/policy-register.md", "registers/traceability.csv", "data/paintings.json",
            "data/asset-register.csv", "data/economy-sim-results.json", "data/contrast-results.json"]
for f in REQUIRED:
    p = DOCS / f
    check(f"required file {f}", p.exists() and p.stat().st_size > 100, f"{'missing' if not p.exists() else p.stat().st_size} bytes")
for f in ["simulation.md", "ai-procedural.md", "monetization.md", "retention.md", "analytics-privacy.md"]:
    check(f"inactive module has no empty file: {f}", not (DOCS / f).exists(), "should be N/A and absent")

# 2. forbidden placeholders / draft words
FORBIDDEN = re.compile(r"\bTBD\b|\bTODO\b|\bFIXME\b|Lorem ipsum|\betc\.|\band so on\b", re.I)
bad_hits = []
for p in list(DOCS.rglob("*.md")) + list(DOCS.rglob("*.csv")):
    if p.name == "id-registry.md":
        continue
    for i, line in enumerate(p.read_text(encoding="utf-8", errors="ignore").splitlines(), 1):
        if FORBIDDEN.search(line):
            bad_hits.append(f"{p.relative_to(DOCS)}:{i}: {line[:120]}")
check("no TBD/TODO/FIXME/etc./and so on placeholders in docs", not bad_hits, "; ".join(bad_hits[:5]))

# 3. paintings / data
check("28 paintings total", len(PAINTINGS) == 28, str(len(PAINTINGS)))
check("24 story paintings", len([p for p in PAINTINGS if p["chapter"] <= 4]) == 24)
check("4 Marginalia", len([p for p in PAINTINGS if p["chapter"] == 5]) == 4)
check("148 story bays", sum(p["bays"] for p in PAINTINGS if p["chapter"] <= 4) == 148)
check("24 Marginalia bays", sum(p["bays"] for p in PAINTINGS if p["chapter"] == 5) == 24)
samples = [p for p in PAINTINGS if p["sample"]]
check("8 fully specified samples", len(samples) == 8 and len(CANONICAL_SITES) == 8, f"{len(samples)}/{len(CANONICAL_SITES)}")
for p in samples:
    sites = CANONICAL_SITES.get(p["id"], [])
    check(f"sample {p['id']} site count", len(sites) == p["bays"], f"{len(sites)} vs {p['bays']}")
data_json = json.loads(read(DOCS / "data" / "paintings.json"))
check("paintings.json schema_version 1", data_json["meta"]["schema_version"] == 1)
check("paintings.json 28 paintings", len(data_json["paintings"]) == 28)
check("paintings.json 7 hues / 6 pigments / 3 tones", len(data_json["hues"]) == 7 and len(data_json["pigments"]) == 6 and len(data_json["tones"]) == 3)

# 4. replay
r = subprocess.run([sys.executable, str(ROOT / "tools" / "replay_paintings.py")], capture_output=True, text=True)
check("canonical replay 8/8 PASS", r.returncode == 0 and "8/8" in r.stdout, (r.stdout + r.stderr)[-200:])

# 5. asset engine + register
ae = read(DOCS / "asset-engine.md")
p1 = ae.split("## 1. ")[1].split("## 2. ")[0] if "## 1. " in ae and "## 2. " in ae else ""
p2 = ae.split("## 2. ")[1].split("## 3. ")[0] if "## 2. " in ae and "## 3. " in ae else ""
p3 = ae.split("## 3. ")[1].split("## 4. ")[0] if "## 3. " in ae and "## 4. " in ae else ""
p4 = ae.split("## 4. ")[1].split("## 5. ")[0] if "## 4. " in ae and "## 5. " in ae else ""
rows1 = re.findall(r"^\| `([A-Za-z0-9-]+)` \|", p1, flags=re.M)
rows2 = re.findall(r"^\| `([A-Za-z0-9-]+)` \|", p2, flags=re.M)
rows3 = re.findall(r"^\| `([A-Za-z0-9-]+)` \|", p3, flags=re.M)
rows4 = re.findall(r"^\| `([A-Za-z0-9-]+)` \|", p4, flags=re.M)
check("visual prompt rows 200", len(rows1) == 200, str(len(rows1)))
check("SFX variant prompt rows 78", len(rows2) == 78, str(len(rows2)))
check("music prompt rows 15", len(rows3) == 15, str(len(rows3)))
check("source-only rows 100", len(rows4) == 100, str(len(rows4)))
allout = rows1 + rows2 + rows3
check("293 generated prompts total", len(allout) == 293, str(len(allout)))
dups = [k for k, v in Counter(allout).items() if v > 1]
check("unique generated output IDs", not dups, str(dups[:10]))
check("prompt summary total 293", "| Total generated outputs | 293 |" in ae)
check("coverage PASS zero missing", "Coverage result: PASS — zero missing prompts." in ae)
check("no TEMP-ASSET placeholder IDs in asset-engine", not re.search(r"TEMP-ASSET-\d", ae))
check("no TEMP-ASSET in asset register", "TEMP-ASSET" not in read(DOCS / "data" / "asset-register.csv"))
reg_rows = list(csv.DictReader(read(DOCS / "data" / "asset-register.csv").splitlines()))
check("asset register 165 rows", len(reg_rows) == 165, str(len(reg_rows)))
check("asset register unique IDs", len({x["asset_id"] for x in reg_rows}) == len(reg_rows))
check("spec visual outputs 200", len(all_visual_outputs()) == 200, str(len(all_visual_outputs())))
check("spec base AST 152", len(ASSETS) == 152, str(len(ASSETS)))
check("spec animations 88", len(ANIMATIONS) == 88, str(len(ANIMATIONS)))
check("spec SFX 40 bases / 78 outputs", len(SFX) == 40 and len(sfx_outputs()) == 78)
check("spec music 8 families / 15 outputs", len(MUSIC) == 8 and len(music_outputs()) == 15)
check("spec haptics 8", len(HAPTICS) == 8)
check("asset-engine music summary mentions 15", "| Music tracks and stems | 15 |" in ae)

# 6. registers counts
req_text = read(REG / "requirements.md")
reqs = re.findall(r"^\| `(REQ-\d{3})` \|", req_text, flags=re.M)
check("40 requirements", len(reqs) == 40 and len(set(reqs)) == 40, str(len(reqs)))
check("test cases 107", len(TC) == 107, str(len(TC)))
check("unique test IDs", len({c["tc"] for c in TC}) == len(TC))
narr = read(DOCS / "narrative.md")
beat_rows = re.findall(r"^\| `(STB-\d{3})` \| ([^|]+) \| ([^|]+) \| ([^|]+) \| ([^|]+) \|", narr, flags=re.M)
check("61 story beats", len(beat_rows) == 61 and len({b[0] for b in beat_rows}) == 61, str(len(beat_rows)))
bad_beats = []
for bid, loc, speaker, text, skip in beat_rows:
    parts = [x.strip() for x in text.split(" / ") if x.strip()]
    if len(parts) > 2 or len(parts) == 0 or skip.strip() != "Yes":
        bad_beats.append(bid)
check("every story beat max 2 lines, skippable", not bad_beats, str(bad_beats))
for fname, prefix, expected in [("assumptions.md", "ASM", 30), ("decision-log.md", "DEC", 21),
                                ("open-questions.md", "OQ", 13), ("risk-register.md", "RSK", 14),
                                ("policy-register.md", "POL", 9)]:
    txt = read(REG / fname)
    ids = re.findall(rf"^\| `({prefix}-\d{{3}})` \|", txt, flags=re.M)
    check(f"{expected} {prefix} rows", len(ids) == expected and len(set(ids)) == expected, str(len(ids)))
check("24 reuse register rows", len(list(csv.DictReader(read(DOCS / "reuse-register.csv").splitlines()))) == 24)
reuse = list(csv.DictReader(read(DOCS / "reuse-register.csv").splitlines()))
check("reuse statuses valid", all(r["status"] in {"REUSE", "CONFIGURE", "COMPOSE", "EXTEND", "NEW", "REBUILD"} for r in reuse))
check("every NEW reuse row gives rationale", all(len(r["rationale"]) > 20 for r in reuse if r["status"] == "NEW"))

# 7. traceability
trace = list(csv.DictReader(read(REG / "traceability.csv").splitlines()))
check("traceability >= 650 rows", len(trace) >= 650, str(len(trace)))
check("traceability rows complete", all(all(r.get(k, "").strip() for k in ("entity_type", "entity_id", "requirement_id", "system_id", "asset_or_data_id", "test_id", "status", "evidence")) for r in trace))
trace_req_entities = {r["entity_id"] for r in trace if r["entity_type"] == "Requirement"}
check("every requirement has traceability row", set(reqs) <= trace_req_entities, str(sorted(set(reqs) - trace_req_entities)[:5]))
for r in trace:
    for rid in re.findall(r"REQ-\d{3}", r["requirement_id"]):
        if rid not in set(reqs):
            check(f"traceability REQ resolve {r['entity_id']}", False, rid)
    for sid in re.findall(r"SYS-\d{3}", r["system_id"]):
        if sid not in {f"SYS-{i:03d}" for i in range(1, 19)}:
            check(f"traceability SYS resolve {r['entity_id']}", False, sid)
    for tid in re.findall(r"TC-[A-Z0-9]+-\d{3}", r["test_id"]):
        if tid not in {c["tc"] for c in TC}:
            check(f"traceability TC resolve {r['entity_id']}", False, tid)
# no errors if all resolved; add one summary check
check("traceability REQ/SYS/TC references resolve", not any(e.startswith("traceability ") for e in errors), "")

# 8. document reference resolution
TC_IDS = {c["tc"] for c in TC}
REQ_IDS = set(reqs)
SCR_IDS = {s["id"] for s in S}
LVL_IDS = {p["id"] for p in PAINTINGS}
ANM_IDS = {a["id"] for a in ANIMATIONS}
SFX_IDS = {s[0] for s in SFX} | {f"{s[0]}-v{v}" for s in SFX for v in range(1, s[2] + 1)}
MUS_IDS = {f["family"] for f in MUSIC} | {m[0] for f in MUSIC for m in f["outputs"]}
HAP_IDS = {h[0] for h in HAPTICS}
AST_IDS = {a["asset_id"] for a in ASSETS} | {v["asset_id"] + o["suffix"] for a in ASSETS for o in a["outputs"] for v in [a]}
AST_IDS |= {m["asset_id"] for m in MESHES} | {s["asset_id"] for s in SOURCE_ONLY_BASE}
AST_IDS |= {f"AST-CAPTURE-{i:03d}" for i in range(1, 8)}

doc_files = [p for p in DOCS.glob("*.md") if p.name not in ("GAME-DESIGN.md",)]
unresolved = {"REQ": set(), "SCR": set(), "TC": set(), "LVL": set(), "ANM": set(), "SFX": set(), "MUS": set(), "HAP": set(), "AST": set()}
for p in doc_files:
    txt = p.read_text(encoding="utf-8", errors="ignore")
    for x in re.findall(r"(?<![A-Za-z0-9-])(REQ-\d{3})(?![A-Za-z0-9-])", txt):
        if x not in REQ_IDS: unresolved["REQ"].add(x)
    for x in re.findall(r"(?<![A-Za-z0-9-])(SCR-[A-Z]+-\d{2})(?![A-Za-z0-9-])", txt):
        if x not in SCR_IDS: unresolved["SCR"].add(x)
    for x in re.findall(r"(?<![A-Za-z0-9-])(TC-[A-Z0-9]+-\d{3})(?![A-Za-z0-9-])", txt):
        if x not in TC_IDS: unresolved["TC"].add(x)
    for x in re.findall(r"(?<![A-Za-z0-9-])(LVL-(?:\d{2}|X)-\d{2})(?![A-Za-z0-9-])", txt):
        if x not in LVL_IDS: unresolved["LVL"].add(x)
    for x in re.findall(r"(?<![A-Za-z0-9-])(ANM-[A-Z]+-\d{3})(?![A-Za-z0-9-])", txt):
        if x not in ANM_IDS: unresolved["ANM"].add(x)
    for x in re.findall(r"(?<![A-Za-z0-9-])(SFX-[A-Z]+-\d{3}(?:-v\d+)?)(?![A-Za-z0-9-])", txt):
        if x not in SFX_IDS: unresolved["SFX"].add(x)
    for x in re.findall(r"(?<![A-Za-z0-9-])(MUS-\d{3}(?:-[AB])?)(?![A-Za-z0-9-])", txt):
        if x not in MUS_IDS: unresolved["MUS"].add(x)
    for x in re.findall(r"(?<![A-Za-z0-9-])(HAP-\d{3})(?![A-Za-z0-9-])", txt):
        if x not in HAP_IDS: unresolved["HAP"].add(x)
    for x in re.findall(r"(?<![A-Za-z0-9-])(AST-(?:ART|ENV|CHAR|OBJ|UI|VFX|STORE|MESH|CAPTURE|FONT)-\d{3}(?:-[A-Za-z0-9]+)?)(?![A-Za-z0-9-])", txt):
        if x not in AST_IDS: unresolved["AST"].add(x)
for fam, vals in unresolved.items():
    check(f"document references resolve for {fam}", not vals, "; ".join(sorted(vals)[:8]))

# 9. evidence files
contrast = json.loads(read(DOCS / "data" / "contrast-results.json"))
check("contrast 27 pairs / 0 fails", contrast["checked_pairs"] == 27 and contrast["fails"] == 0, f"{contrast['checked_pairs']}/{contrast['fails']}")
econ = json.loads(read(DOCS / "data" / "economy-sim-results.json"))
check("economy meta PASS", econ["meta"]["result"] == "PASS")
check("economy 3 cohorts x 10000", len(econ["cohorts"]) == 3 and all(c["runs"] == 10000 for c in econ["cohorts"]))
check("economy 0 blocked / 0 negative", all(c["blocked_story_runs"] == 0 and c["negative_balance_events"] == 0 and c["story_complete_runs"] == 10000 for c in econ["cohorts"]))
check("economy ledger max 1810 / sinks 1680", econ["ledger"]["max_income"] == 1810 and econ["ledger"]["total_sinks"] == 1680)
check("completionist surplus 130", [c for c in econ["cohorts"] if c["cohort"] == "Completionist"][0]["final_balance"]["median"] == 130)

# 10. ethics / manifest / gate status
eth = read(DOCS / "ethics-audit.md")
eth_rows = re.findall(r"^\| `(ETH-\d{3})` \| [^|]+ \| [^|]+ \| PASS \|", eth, flags=re.M)
check("ethics rows 76 all PASS", len(eth_rows) == 76 and "FIX:** 0" in eth, str(len(eth_rows)))
for q in range(1, 22):
    check(f"EQ-{q:02d} covered", f"`EQ-{q:02d}`" in eth)
manifest = read(DOCS / "deliverable-manifest.md")
mrows = re.findall(r"^\| `DEL-\d{3}` \| ([^|]+) \| [^|]+ \| [^|]+ \| ([^|]+) \|", manifest, flags=re.M)
check("manifest rows >= 30", len(mrows) >= 30, str(len(mrows)))
check("manifest statuses Written or N/A", all(s.strip().startswith("Written") or s.strip().startswith("N/A —") for _, s in mrows), str([(f, s) for f, s in mrows if not (s.strip().startswith("Written") or s.strip().startswith("N/A —"))][:3]))
check("manifest no Planned", "| Planned |" not in manifest)
for f in ["test-notes.md", "GAME-DESIGN.md", "PROGRESS.md"]:
    t = read(DOCS / f)
    check(f"{f} records Gate 4 HOLD", "HOLD — awaiting prototype test results" in t)
    check(f"{f} records Gate 6 HOLD", "HOLD — verification pending" in t)
check("narrative 61 beats referenced in GAME-DESIGN", "61 story beats" in read(DOCS / "GAME-DESIGN.md"))

# write validation result
passed = sum(1 for _, ok, _ in checks if ok)
lines = ["Art Restoration Studio — host package validation", "Date: 2026-12-30", "Scope: design-data, docs, prompt coverage, register consistency, canonical replay, economy simulation, contrast. NOT a Unity runtime/build/playtest test.", ""]
for name, ok, detail in checks:
    lines.append(f"{'PASS' if ok else 'FAIL'} {name}" + (f" — {detail}" if detail and not ok else ""))
lines.append("")
lines.append(f"CHECKS: {len(checks)}; PASSED: {passed}; FAILED: {len(checks) - passed}")
lines.append("RESULT: " + ("PASS" if not errors else "FAIL"))
lines.append(f"Traceability rows: {len(trace)}; test cases: {len(TC)}; requirements: {len(reqs)}; generated prompts: {len(allout)}; source-only rows: {len(rows4)}")
if errors:
    lines.append("")
    lines.append("ERRORS:")
    lines.extend(errors)
result = "\n".join(lines) + "\n"
(ROOT / "tools" / "validation_result.txt").write_text(result, encoding="utf-8")
print(result)
sys.exit(0 if not errors else 1)
