"""Build traceability.csv and the full id-registry.md from canonical specs and docs."""
import csv
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / ".docs" / "gameplan"
REG = DOCS / "registers"

from spec_paintings import (PAINTINGS, HUES, PIGMENTS, TONES, WEAVES, TOOLS, KEEPSAKES,
                            STUDIO_RESTORATIONS, TOOL_FINISHES, ENDINGS, CANONICAL_SITES)
from spec_assets import ASSETS, SOURCE_ONLY_BASE, MESHES, all_visual_outputs
from spec_audio import ANIMATIONS, SFX, MUSIC, HAPTICS, sfx_outputs, music_outputs
from build_ui_md import S
from build_test_notes_md import TC

TRACE_COLS = ["entity_type", "entity_id", "requirement_id", "design_id", "system_id", "component_id",
              "asset_or_data_id", "test_id", "status", "evidence"]
trace = []

def add(etype, eid, req, design, system, comp, asset, test, status, evidence):
    trace.append({"entity_type": etype, "entity_id": eid, "requirement_id": req, "design_id": design,
                  "system_id": system, "component_id": comp, "asset_or_data_id": asset,
                  "test_id": test, "status": status, "evidence": evidence})

# ---- Requirements: parse requirements.md rows for statement/area/test mapping
req_text = (REG / "requirements.md").read_text(encoding="utf-8")
reqs = {}
for line in req_text.splitlines():
    m = re.match(r"^\| `(REQ-\d{3})` \| ([^|]+) \| ([^|]+) \| (P\d) \| ([^|]+) \| ([^|]+) \| ([^|]+) \| ([^|]+) \| ([^|]+) \|$", line)
    if m:
        reqs[m.group(1)] = {"statement": m.group(2).strip(), "area": m.group(3).strip(), "priority": m.group(4),
                            "accept": m.group(6).strip(), "tests": m.group(8).strip()}

def tests_for(req_id):
    r = reqs[req_id]
    found = re.findall(r"TC-[A-Z0-9]+-\d{3}", r["tests"])
    seen = []
    for x in found:
        if x not in seen:
            seen.append(x)
    return "; ".join(seen) if seen else "TC-RELEASE-004"

def systems_for(area):
    a = area.lower()
    if "core" in a:
        return "SYS-004; SYS-005; SYS-006; SYS-007; SYS-010"
    if "narrative" in a:
        return "SYS-015; SYS-001"
    if "content" in a:
        return "SYS-003; SYS-017; SYS-018"
    if "economy" in a or "progression" in a:
        return "SYS-009; SYS-008"
    if "collection" in a:
        return "SYS-011; SYS-008"
    if "presentation" in a or "art" in a:
        return "SYS-006; SYS-013; SYS-012"
    if "ui" in a or "ux" in a:
        return "SYS-013; SYS-002; SYS-001"
    if "accessibility" in a or "audio" in a or "localization" in a:
        return "SYS-014; SYS-012; SYS-016"
    if "privacy" in a or "release" in a or "business" in a:
        return "SYS-001; SYS-017; SYS-008"
    return "SYS-001"

for rid, r in reqs.items():
    add("Requirement", rid, rid, "GAME-DESIGN.md", systems_for(r["area"]), "Game feature", "registers/requirements.md",
        tests_for(rid), f"Specified — {r['priority']}", f"registers/requirements.md::{rid}; {r['area']}")

# ---- Systems
SYS_ROWS = [
    ("SYS-001", "REQ-022; REQ-023", "SCR-* navigation map", "TC-UI-001; TC-UI-004", "technical-plan.md §2"),
    ("SYS-002", "REQ-016", "CTRL-01..CTRL-18", "TC-UI-012; TC-A11Y-009; TC-A11Y-010", "technical-plan.md §2"),
    ("SYS-003", "REQ-035", "data/paintings.json", "TC-CONT-001", "technical-plan.md §2"),
    ("SYS-004", "REQ-001; REQ-002; REQ-003; REQ-004; REQ-007; REQ-008", "MECH-001..MECH-013", "TC-CORE-022", "technical-plan.md §2; mechanics.md §3.5"),
    ("SYS-005", "REQ-005; REQ-006; REQ-007", "HUE-01..HUE-07; TONE-01..TONE-03", "TC-CORE-008; TC-CORE-010; TC-CORE-012", "technical-plan.md §2"),
    ("SYS-006", "REQ-002; REQ-006; REQ-020", "OBJ-001; OBJ-004", "TC-CORE-006; TC-PERF-004", "technical-plan.md §2"),
    ("SYS-007", "REQ-009", "OBJ-012; OBJ-013; OBJ-014; OBJ-015", "TC-CORE-019; TC-CORE-020; TC-CORE-021", "technical-plan.md §2"),
    ("SYS-008", "REQ-023", "Save schema v1", "TC-SAVE-001; TC-SAVE-002; TC-SAVE-003; TC-SAVE-004", "technical-plan.md §3"),
    ("SYS-009", "REQ-017; REQ-018; REQ-013", "CUR-01; UP-01..UP-12; TU-01..TU-10", "TC-ECO-001; TC-ECO-003; TC-CONT-006", "technical-plan.md §2; economy.md"),
    ("SYS-010", "REQ-010; REQ-011", "SCR-HINT-01", "TC-CORE-016; TC-CORE-017", "technical-plan.md §2"),
    ("SYS-011", "REQ-019", "SCR-JOURNAL-01; SCR-THREAD-01", "TC-CONT-007", "technical-plan.md §2"),
    ("SYS-012", "REQ-032; REQ-033", "ANM-*; SFX-*; MUS-*; HAP-*", "TC-AUD-001; TC-AUD-003; TC-AUD-004", "technical-plan.md §2"),
    ("SYS-013", "REQ-022; REQ-021", "SCR-*", "TC-UI-003; TC-UI-008", "technical-plan.md §2"),
    ("SYS-014", "REQ-024; REQ-027; REQ-029", "SCR-SETTINGS-01", "TC-UI-009; TC-A11Y-007", "technical-plan.md §2"),
    ("SYS-015", "REQ-012; REQ-013; REQ-034", "STB-001..STB-061; END-A..END-C", "TC-NAR-001; TC-NAR-003", "technical-plan.md §2"),
    ("SYS-016", "REQ-040", "Localization key schema", "TC-A11Y-015", "technical-plan.md §2"),
    ("SYS-017", "REQ-035; REQ-038", "BuildValidator.RunAll", "TC-CONT-009; TC-CONT-010", "technical-plan.md §2"),
    ("SYS-018", "REQ-035", "ContentTool", "TC-CONT-001; TC-CONT-009", "technical-plan.md §2"),
]
for sid, req, data, tests, ev in SYS_ROWS:
    add("System", sid, req, "technical-plan.md", sid, "Unity assembly/service", data, tests, "Specified — runtime HOLD", ev)

# ---- Screens
SCREEN_SYS = {
    "SCR-SPLASH-01": "SYS-001", "SCR-MENU-01": "SYS-013", "SCR-STUDIO-01": "SYS-001", "SCR-WALL-01": "SYS-013",
    "SCR-PREVIEW-01": "SYS-013", "SCR-RESTORE-01": "SYS-004", "SCR-MIX-01": "SYS-005", "SCR-CLUE-01": "SYS-010",
    "SCR-HINT-01": "SYS-010", "SCR-PAUSE-01": "SYS-013", "SCR-SETTINGS-01": "SYS-014", "SCR-JOURNAL-01": "SYS-011",
    "SCR-THREAD-01": "SYS-011", "SCR-TRAVEL-01": "SYS-007", "SCR-WORLD-01": "SYS-007", "SCR-ANCHOR-01": "SYS-007",
    "SCR-COMPLETE-01": "SYS-004", "SCR-STORY-01": "SYS-015", "SCR-CHOICE-01": "SYS-015", "SCR-ENDING-01": "SYS-015",
    "SCR-CREDITS-01": "SYS-013", "SCR-CONFIRM-01": "SYS-013", "SCR-ERROR-01": "SYS-008", "SCR-LOAD-01": "SYS-001",
}
SCREEN_TESTS = {
    "SCR-SPLASH-01": "TC-UI-001", "SCR-MENU-01": "TC-UI-011", "SCR-STUDIO-01": "TC-UI-002", "SCR-WALL-01": "TC-UI-014",
    "SCR-PREVIEW-01": "TC-UI-002", "SCR-RESTORE-01": "TC-CORE-001; TC-UI-005", "SCR-MIX-01": "TC-CORE-008; TC-UI-008",
    "SCR-CLUE-01": "TC-UI-010", "SCR-HINT-01": "TC-CORE-016", "SCR-PAUSE-01": "TC-UI-003; TC-UI-004",
    "SCR-SETTINGS-01": "TC-UI-009", "SCR-JOURNAL-01": "TC-CONT-007", "SCR-THREAD-01": "TC-CONT-007",
    "SCR-TRAVEL-01": "TC-CORE-019", "SCR-WORLD-01": "TC-CORE-019; TC-CORE-020", "SCR-ANCHOR-01": "TC-CORE-020",
    "SCR-COMPLETE-01": "TC-CORE-001; TC-UI-004", "SCR-STORY-01": "TC-NAR-001", "SCR-CHOICE-01": "TC-CORE-025",
    "SCR-ENDING-01": "TC-NAR-003", "SCR-CREDITS-01": "TC-UI-001", "SCR-CONFIRM-01": "TC-UI-004",
    "SCR-ERROR-01": "TC-SAVE-003; TC-SAVE-006", "SCR-LOAD-01": "TC-UI-001",
}
for i, s in enumerate(S, start=1):
    add("Screen", s["id"], s["reqs"], f"screens-and-ui.md §2.{i}", SCREEN_SYS[s["id"]],
        f"UI presenter for {s['name']}", "AST-UI-001..AST-UI-037; AST-ART-*", SCREEN_TESTS[s["id"]],
        "Specified — runtime HOLD", f"screens-and-ui.md §2.{i}")

# ---- Paintings
for p in PAINTINGS:
    samples = p["id"] in CANONICAL_SITES
    status = "Specified — sample replay PASS (host); runtime HOLD" if samples else "Specified — high-level; bay authoring HOLD before build"
    add("Painting", p["id"], "REQ-014; REQ-035; REQ-009", f"levels.md; {p['type']}/{p['tier']}", "SYS-003; SYS-004; SYS-007",
        "Painting content asset", f"data/paintings.json#{p['id']}; {p['asset_id']}-B/-R",
        "TC-CONT-001; TC-CONT-002" if samples else "TC-CONT-001; TC-CONT-003", status,
        f"levels.md §1/§4; {p['title']}")

# ---- Story beats
narr = (DOCS / "narrative.md").read_text(encoding="utf-8")
beats = re.findall(r"^\| `(STB-\d{3})` \| ([^|]+) \|", narr, flags=re.M)
for bid, loc in beats:
    add("StoryBeat", bid, "REQ-012; REQ-034", "narrative.md §4", "SYS-015", "StoryService beat",
        "narrative.md#" + bid, "TC-NAR-001; TC-NAR-002", "Specified — runtime HOLD", f"narrative.md §4; {loc.strip()}")

# ---- Pigments/hues/tones/weaves/tools
for p in PIGMENTS:
    add("Pigment", p["id"], "REQ-005", "mechanics.md §3.4", "SYS-005", "Pigment rack", f"AST-OBJ-{int(p['id'][-2:]):03d}", "TC-CORE-008", "Specified — runtime HOLD", "data/paintings.json pigments")
for h in HUES:
    add("Hue", h["id"], "REQ-005", "mechanics.md §3.4", "SYS-005", "Hue card/recipe", f"AST-OBJ-{6 + int(h['id'][-2:]):03d}", "TC-CORE-008; TC-A11Y-002", "Specified — runtime HOLD", "data/paintings.json hues")
for tn in TONES:
    add("Tone", tn["id"], "REQ-006", "mechanics.md §3.4", "SYS-005", "Tone badge", f"AST-OBJ-{13 + int(tn['id'][-2:]):03d}", "TC-CORE-010", "Specified — runtime HOLD", "data/paintings.json tones")
for w in WEAVES:
    add("Weave", w["id"], "REQ-003", "mechanics.md §3.3", "SYS-004", "Linen Needle patch", f"AST-OBJ-{21 + int(w['id'][-2:]):03d}", "TC-CORE-004", "Specified — runtime HOLD", "data/paintings.json weaves")
for tl in TOOLS:
    add("Tool", tl["id"], "REQ-016; REQ-001", "mechanics.md §2", "SYS-002; SYS-004", "Tool tray", f"AST-OBJ-{16 + int(tl['id'][-2:]):03d}", "TC-UI-012; TC-CORE-001", "Specified — runtime HOLD", tl["name"])

# ---- Mechanics
MECH_TRACE = {
    "MECH-001": ("REQ-001; REQ-002", "SYS-004; SYS-006; SYS-010", "TC-CORE-002; TC-CORE-016"),
    "MECH-002": ("REQ-003", "SYS-004", "TC-CORE-003; TC-CORE-004"),
    "MECH-003": ("REQ-004", "SYS-004; SYS-006", "TC-CORE-005"),
    "MECH-004": ("REQ-005; REQ-010", "SYS-005", "TC-CORE-008; TC-CORE-009"),
    "MECH-005": ("REQ-006", "SYS-005", "TC-CORE-010"),
    "MECH-006": ("REQ-001; REQ-005; REQ-020", "SYS-004; SYS-006", "TC-CORE-006"),
    "MECH-007": ("REQ-007", "SYS-004; SYS-005", "TC-CORE-012; TC-CORE-013"),
    "MECH-008": ("REQ-008", "SYS-004", "TC-CORE-014; TC-CORE-015"),
    "MECH-009": ("REQ-009", "SYS-007; SYS-001", "TC-CORE-019"),
    "MECH-010": ("REQ-009; REQ-010", "SYS-007; SYS-009", "TC-CORE-020; TC-CORE-021"),
    "MECH-011": ("REQ-010; REQ-011", "SYS-010; SYS-008", "TC-CORE-016; TC-CORE-017; TC-CORE-023"),
    "MECH-012": ("REQ-017; REQ-018", "SYS-009", "TC-ECO-003; TC-ECO-004"),
    "MECH-013": ("REQ-013", "SYS-015; SYS-009", "TC-CORE-025"),
}
for mid, (req, sys, tests) in MECH_TRACE.items():
    add("Mechanic", mid, req, "mechanics.md §9", sys, "Gameplay feature", "mechanics.md#" + mid, tests, "Specified — runtime HOLD", "mechanics.md §9")

# ---- Controls
control_actions = ["Move", "Interact/confirm", "Back/cancel", "Pause", "Select tool", "Use active tool", "Inspect Loupe",
                   "Mend tear", "Scrape overpaint", "Select vials", "Mix/stir", "Paint bay", "Undo", "Reset bay", "Hint",
                   "Journal", "Enter painting", "Choose dialogue/ending"]
for i, act in enumerate(control_actions, start=1):
    add("Control", f"CTRL-{i:02d}", "REQ-016", f"mechanics.md §2 {act}", "SYS-002", "InputRouter", "mechanics.md#CTRL", "TC-UI-012", "Specified — runtime HOLD", f"mechanics.md §2; {act}")

# ---- Rewards
rew = (DOCS / "reward-map.md").read_text(encoding="utf-8")
for dm, moment in re.findall(r"^\| `(DM-\d{3})` \| ([^|]+) \|", rew, flags=re.M):
    add("Reward", dm, "REQ-032; REQ-010; REQ-026", f"reward-map.md {moment.strip()}", "SYS-004; SYS-012; SYS-013", "Reward presenter",
        f"reward-map.md#{dm}", "TC-ANM-006", "Specified — runtime HOLD", f"reward-map.md row {dm}")

# ---- Upgrades / finishes / keepsakes / resources / endings
for u in STUDIO_RESTORATIONS:
    add("StudioRestoration", u["id"], "REQ-017; REQ-018", "economy.md §5", "SYS-009; SYS-013", "Studio restoration panel",
        f"AST-ENV-{21 + int(u['id'][-2:]) - 1:03d}", "TC-ECO-003", "Specified — runtime HOLD", u["name"])
for tfin in TOOL_FINISHES:
    add("ToolFinish", tfin["id"], "REQ-017; REQ-018", "economy.md §5", "SYS-009; SYS-012", "Cosmetic finish",
        "asset-engine.md tool finish", "TC-ECO-004", "Specified — runtime HOLD", tfin["name"])
for kt in KEEPSAKES:
    add("Keepsake", kt["id"], "REQ-009; REQ-013", "narrative.md §4/§8", "SYS-007; SYS-009; SYS-011", "Echo anchor reward",
        f"{kt['level']} echo; STB reflection", "TC-CORE-021; TC-CONT-006", "Specified — runtime HOLD", kt["name"])
for res, req, tests in [("CUR-01", "REQ-017", "TC-ECO-001; TC-ECO-005"), ("ITEM-01", "REQ-019", "TC-CONT-007"), ("ITEM-02", "REQ-009; REQ-013", "TC-CORE-021; TC-CONT-006")]:
    add("Resource", res, req, "economy.md §2", "SYS-009; SYS-011", "Ledger/collection", "data/paintings.json economy", tests, "Specified — runtime HOLD", "economy.md §2")
for e in ENDINGS:
    add("Ending", e["id"], "REQ-013; REQ-034", f"narrative.md §8 {e['name']}", "SYS-015; SYS-009", "Ending presenter", "STB-053..STB-057", "TC-CORE-025; TC-NAR-003", "Specified — runtime HOLD", e["condition"])

# ---- Animations
for a in ANIMATIONS:
    kind = a["kind"]
    if kind == "skeletal":
        sys = "SYS-012; SYS-004"
        tests = "TC-CHAR-001; TC-CHAR-002; TC-CHAR-004" if a["target"] in ("Elio", "Maren", "Wren", "Nia", "Mosskin") else "TC-ANM-001"
        asset = "source-only authored 3D clip"
    elif kind == "vfx_sheet":
        sys = "SYS-004; SYS-006; SYS-012"
        tests = "TC-ANM-003; TC-ANM-004"
        asset = a["asset_ref"]
    else:
        sys = "SYS-012; SYS-013" if a["id"].startswith("ANM-UI") else ("SYS-014; SYS-013" if a["id"].startswith("ANM-ENV") else "SYS-004; SYS-006")
        tests = "TC-ANM-002; TC-ANM-004" if a["id"].startswith("ANM-UI") else ("TC-ANM-005; TC-A11Y-007" if a["id"].startswith("ANM-ENV") else "TC-ANM-004; TC-CORE-001")
        asset = "procedural runtime animation"
    add("Animation", a["id"], "REQ-032; REQ-027", a["trigger"], sys, "Animation", asset, tests, "Specified — runtime HOLD", a["desc"][:120])

# ---- SFX
SFX_TESTS = {"SFX-GP": "TC-AUD-001; TC-AUD-002", "SFX-CH": "TC-CHAR-002; TC-AUD-001", "SFX-UI": "TC-AUD-001; TC-UI-002"}
for sfx in SFX:
    sid = sfx[0]
    add("SFX", sid, "REQ-032", sfx[4] if len(sfx) > 4 else sfx[4], "SYS-012", "AudioManager", f"{sid}-v1..v{sfx[2]}",
        SFX_TESTS.get("-".join(sid.split("-")[:2]), "TC-AUD-001"), "Specified — runtime HOLD", sfx[1])

# ---- Music
for fam in MUSIC:
    for mid, name, desc in fam["outputs"]:
        add("Music", mid, "REQ-033", fam["when"], "SYS-012", "AudioManager music layers", f"{mid} WAV/OGG", "TC-AUD-003", "Specified — runtime HOLD", name)

# ---- Assets (base AST incl. UI states expanded? base 152 plus outputs? use base + output coverage)
ASSET_REQ = {"ART": "REQ-014; REQ-020", "ENV": "REQ-020", "CHAR": "REQ-020", "OBJ": "REQ-005; REQ-011; REQ-026",
             "UI": "REQ-021; REQ-022; REQ-029", "VFX": "REQ-032", "STORE": "REQ-038"}
ASSET_TESTS = {"ART": "TC-CONT-001; TC-CONT-010", "ENV": "TC-UI-006; TC-CONT-010", "CHAR": "TC-CHAR-001; TC-CHAR-003",
               "OBJ": "TC-A11Y-002; TC-CONT-010", "UI": "TC-UI-006; TC-A11Y-001", "VFX": "TC-ANM-003; TC-A11Y-013",
               "STORE": "TC-RELEASE-001; TC-CONT-010"}
for a in ASSETS:
    area = a["area"]
    add("Asset", a["asset_id"], ASSET_REQ.get(area, "REQ-020"), a["purpose"][:80], "SYS-013; SYS-006; SYS-012",
        "Asset pipeline", a["asset_id"] + " outputs in asset-engine.md", ASSET_TESTS.get(area, "TC-CONT-010"),
        "Prompted — coverage PASS (host); production HOLD", f"data/asset-register.csv#{a['asset_id']}")
for m in MESHES:
    add("Asset", m["asset_id"], "REQ-020", m["name"], "SYS-012; SYS-013", "3D authored asset", "asset-engine.md source-only", "TC-CHAR-001; TC-CONT-010", "Source-only — production HOLD", m["source"])

# ---- Accessibility
A11Y_TESTS = {
    "A11Y-01": "TC-A11Y-001", "A11Y-02": "TC-A11Y-002; TC-A11Y-003", "A11Y-03": "TC-A11Y-004; TC-AUD-005",
    "A11Y-04": "TC-A11Y-007; TC-ANM-004", "A11Y-05": "TC-A11Y-005; TC-A11Y-006", "A11Y-06": "TC-A11Y-008",
    "A11Y-07": "TC-A11Y-009", "A11Y-08": "TC-A11Y-010; TC-UI-012", "A11Y-09": "TC-A11Y-011",
    "A11Y-10": "TC-A11Y-012", "A11Y-11": "TC-A11Y-013", "A11Y-12": "TC-AUD-005; TC-NAR-004",
    "A11Y-13": "TC-A11Y-014; TC-CORE-018", "A11Y-14": "TC-UI-003; TC-UI-004; TC-SAVE-005", "A11Y-15": "TC-UI-007",
    "A11Y-16": "TC-A11Y-015; TC-UI-013",
}
A11Y_REQ = "REQ-026; REQ-027; REQ-028; REQ-029; REQ-030; REQ-031; REQ-040"
for aid, tests in A11Y_TESTS.items():
    add("Accessibility", aid, A11Y_REQ, "accessibility-localization.md §1", "SYS-014; SYS-013", "SettingsAccessibility", "AST-UI-014..AST-UI-023", tests, "Specified — runtime HOLD", f"accessibility-localization.md::{aid}")

# ---- Policy
pol = (REG / "policy-register.md").read_text(encoding="utf-8")
for pid in re.findall(r"^\| `(POL-\d{3})` \|", pol, flags=re.M):
    add("Policy", pid, "REQ-038", "release-legal.md §1", "SYS-017", "Release/compliance gate", "registers/policy-register.md", "TC-RELEASE-001", "Open — verify before M5/M6", "registers/policy-register.md")

# ---- Ethics
eth = (DOCS / "ethics-audit.md").read_text(encoding="utf-8")
for eid in re.findall(r"^\| `(ETH-\d{3})` \|", eth, flags=re.M):
    add("Ethics", eid, "REQ-039", "ethics-audit.md §2", "SYS-001", "Ethics audit row", "ethics-audit.md", "TC-RELEASE-003", "PASS — design audit", "ethics-audit.md")

# write traceability
with (REG / "traceability.csv").open("w", encoding="utf-8", newline="") as f:
    w = csv.DictWriter(f, fieldnames=TRACE_COLS)
    w.writeheader()
    w.writerows(trace)

# ------------------------------------------------------------------ ID registry
# Collect every ID that appears in package documents.
FAMILY_ORDER = ["REQ", "SCR", "STB", "ARC", "CH", "LVL", "END", "MECH", "CTRL", "OBJ", "PIG", "HUE", "TONE", "WEAVE", "TOOL",
                "DM", "COL", "UP", "TU", "KT", "CUR", "ITEM", "ANM", "SFX", "MUS", "HAP", "AST", "TC", "A11Y", "SYS",
                "POL", "RSK", "ASM", "OQ", "DEC", "DEL", "RW", "U", "ETH"]
PATTERNS = [
    ("REQ", r"REQ-\d{3}"), ("SCR", r"SCR-[A-Z]+-\d{2}"), ("STB", r"STB-\d{3}"), ("ARC", r"ARC-\d{2}"), ("CH", r"CH-\d{2}"),
    ("LVL", r"LVL-(?:\d{2}|X)-\d{2}"), ("END", r"END-[ABC]"), ("MECH", r"MECH-\d{3}"), ("CTRL", r"CTRL-\d{2}"),
    ("OBJ", r"OBJ-\d{3}"), ("PIG", r"PIG-\d{2}"), ("HUE", r"HUE-\d{2}"), ("TONE", r"TONE-\d{2}"), ("WEAVE", r"WEAVE-\d{2}"),
    ("TOOL", r"TOOL-\d{2}"), ("DM", r"DM-\d{3}"), ("COL", r"COL-\d{2}"), ("UP", r"UP-\d{2}"), ("TU", r"TU-\d{2}"),
    ("KT", r"KT-\d{2}"), ("CUR", r"CUR-\d{2}"), ("ITEM", r"ITEM-\d{2}"), ("ANM", r"ANM-[A-Z]+-\d{3}"),
    ("SFX", r"SFX-[A-Z]+-\d{3}(?:-v\d+)?"), ("MUS", r"MUS-\d{3}(?:-[AB])?"), ("HAP", r"HAP-\d{3}"),
    ("AST", r"AST-(?:ART|ENV|CHAR|OBJ|UI|VFX|STORE|MESH|CAPTURE|FONT)-\d{3}(?:-[A-Za-z0-9]+)?"),
    ("TC", r"TC-[A-Z0-9]+-\d{3}"), ("A11Y", r"A11Y-\d{2}"), ("SYS", r"SYS-\d{3}"), ("POL", r"POL-\d{3}"),
    ("RSK", r"RSK-\d{3}"), ("ASM", r"ASM-\d{3}"), ("OQ", r"OQ-\d{3}"), ("DEC", r"DEC-\d{3}"), ("DEL", r"DEL-\d{3}"),
    ("RW", r"RW-\d{3}"), ("U", r"U-\d{2}"), ("ETH", r"ETH-\d{3}"),
]

def owner_for(fam, eid):
    if fam == "REQ": return "registers/requirements.md", "Specified"
    if fam == "SCR": return "screens-and-ui.md", "Specified"
    if fam in ("STB", "ARC", "CH", "END"): return "narrative.md", "Specified"
    if fam == "LVL": return "levels.md", "Specified"
    if fam in ("MECH", "CTRL", "OBJ", "TOOL"): return "mechanics.md", "Specified"
    if fam in ("PIG", "HUE", "TONE", "WEAVE", "CUR", "ITEM"): return "data/paintings.json", "Specified"
    if fam in ("UP", "TU", "KT"): return "economy.md", "Specified"
    if fam in ("DM", "COL"): return "reward-map.md", "Specified"
    if fam == "ETH": return "ethics-audit.md", "PASS"
    if fam == "AST":
        base = re.sub(r"-(?:B|R|default|pressed|disabled|focused|hover|v\d+)$", "", eid)
        if eid in ("AST-MESH-001","AST-MESH-002","AST-MESH-003","AST-MESH-004","AST-MESH-005","AST-MESH-006","AST-MESH-007","AST-MESH-008","AST-MESH-009","AST-MESH-010","AST-MESH-011","AST-FONT-001","AST-FONT-002") or eid.startswith("AST-CAPTURE"):
            return "asset-engine.md", "Source-only / HOLD"
        return ("asset-engine.md" if eid != base else "data/asset-register.csv"), "Prompted / Specified"
    if fam in ("ANM", "HAP"): return "animation-audio.md", "Specified"
    if fam in ("SFX", "MUS"):
        return ("animation-audio.md" if "-v" not in eid else "asset-engine.md"), "Specified"
    if fam == "TC": return "test-notes.md", "Specified"
    if fam == "A11Y": return "accessibility-localization.md", "Specified"
    if fam == "SYS": return "technical-plan.md", "Specified"
    if fam == "POL": return "registers/policy-register.md", "Open — review before launch"
    if fam == "RSK": return "registers/risk-register.md", "Open"
    if fam == "ASM": return "registers/assumptions.md", "Open"
    if fam == "OQ": return "registers/open-questions.md", "Open"
    if fam == "DEC": return "registers/decision-log.md", "Recorded"
    if fam == "DEL": return "deliverable-manifest.md", "Written"
    if fam == "RW": return "reuse-register.csv", "Recorded"
    if fam == "U": return "economy.md", "Specified"
    return "GAME-DESIGN.md", "Specified"

scan_files = [p for p in sorted(DOCS.rglob("*")) if p.is_file() and p.suffix in (".md", ".csv") and p.name not in ("id-registry.md",)]
# Exclude GAME-DESIGN from discovery? include; IDs appear there too but owner mapping handles it.
found = {}
for p in scan_files:
    text = p.read_text(encoding="utf-8", errors="ignore")
    for fam, pat in PATTERNS:
        bounded = r"(?<![A-Za-z0-9-])(" + pat + r")(?![A-Za-z0-9-])"
        for m in re.findall(bounded, text):
            found.setdefault((fam, m), set()).add(p.relative_to(DOCS).as_posix())

def sort_key(item):
    fam, eid = item
    order = FAMILY_ORDER.index(fam) if fam in FAMILY_ORDER else 99
    nums = re.findall(r"\d+", eid)
    tail = eid.split("-")[-1]
    suffix_order = {"B": 0, "R": 1, "default": 2, "pressed": 3, "disabled": 4, "focused": 5, "hover": 6, "A": 7, "B ": 8}.get(tail, 9)
    return (order, eid)

by_fam = {}
for (fam, eid) in sorted(found.keys(), key=sort_key):
    by_fam.setdefault(fam, []).append(eid)

idlines = ["# ID Registry", "",
           "Every ID family used in the package, generated by scanning the delivered `.md` and `.csv` files plus canonical specs (`tools/build_traceability.py`). Owning file is the authoritative definition; status is design-level (`Specified`, `Recorded`, `Open`, `PASS`, `Prompted`, `Source-only / HOLD`). Runtime verification remains HOLD where `test-notes.md` §6 says so. If an ID changes, update every occurrence and re-run `tools/validate_package.py`.",
           "",
           "| Family | Count | Owning file | Status |",
           "|---|---|---|---|"]
for fam in FAMILY_ORDER:
    ids = by_fam.get(fam, [])
    if not ids:
        continue
    owners = sorted({owner_for(fam, x)[0] for x in ids})
    owner_txt = ", ".join(f"`{o}`" for o in owners) if len(owners) <= 2 else f"`{owners[0]}` + {len(owners)-1} more"
    status = owner_for(fam, ids[0])[1]
    idlines.append(f"| `{fam}` | {len(ids)} | {owner_txt} | {status} |")
idlines.append("")
total_ids = sum(len(v) for v in by_fam.values())
idlines.append(f"**Total unique IDs discovered:** {total_ids}. Traceability rows: {len(trace)}.")
idlines.append("")
for fam in FAMILY_ORDER:
    ids = by_fam.get(fam, [])
    if not ids:
        continue
    idlines.append(f"## {fam} ({len(ids)})")
    idlines.append("")
    idlines.append("| ID | Owning file | Status | Seen in (files) |")
    idlines.append("|---|---|---|---|")
    for eid in ids:
        owner, status = owner_for(fam, eid)
        if owner not in found[(fam, eid)] and owner != "data/paintings.json":
            # fall back to the first file where it was seen
            owner = sorted(found[(fam, eid)])[0]
        seen = sorted(found[(fam, eid)])
        seen_txt = ", ".join(f"`{s}`" for s in seen[:4]) + (" (+%d)" % (len(seen) - 4) if len(seen) > 4 else "")
        idlines.append(f"| `{eid}` | `{owner}` | {status} | {seen_txt} |")
    idlines.append("")
(REG / "id-registry.md").write_text("\n".join(idlines) + "\n", encoding="utf-8")
print("traceability rows:", len(trace))
print("unique IDs:", total_ids)
for fam in FAMILY_ORDER:
    if fam in by_fam:
        print(f"  {fam}: {len(by_fam[fam])}")
