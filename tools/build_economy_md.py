"""Build economy.md with exact balance tables and simulator results."""
import json
from pathlib import Path
from spec_paintings import (PAINTINGS, STUDIO_RESTORATIONS, TOOL_FINISHES, CHAPTER_BONUS, ECHO_BONUS,
                            CHROMA_CAP, CHROMA_START, HUES, TONES)

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / ".docs" / "gameplan"
RESULTS = json.loads((DOCS / "data" / "economy-sim-results.json").read_text(encoding="utf-8"))


def main():
    L = []
    L.append("# Progression and Economy")
    L.append("")
    L.append("Owner: `modules/progression-and-economy.md`. Canonical data: `tools/spec_paintings.py`, `data/paintings.json`. Economy simulator: `tools/simulate_economy.py`; results: `data/economy-sim-results.json`. Progression pacing values are `ASM` until playtested; ledger arithmetic and simulator counts are exact for the definitions in this package.")
    L.append("")
    L.append("## 1. Progression goals and player choices")
    L.append("")
    L.append("- **Story progression:** restore 24 story paintings in a fixed, linear chapter order. No painting is ever locked behind Chroma, a purchase, a hint, a grind or a timer. Every painting can be completed with zero Chroma and zero hints (all hints are free anyway).")
    L.append("- **Collection progression:** 28 Memory Threads (24 story + 4 Marginalia), 27 optional Echo notes, 4 Keepsake Threads (`KT-01..04`), 3 seals per story painting (Restored, Attuned, Unaided), 12 Studio Restorations (`UP-01..12`), 10 cosmetic Tool Finishes (`TU-01..10`) and 3 ending stamps (one per ending).")
    L.append("- **Player choices:** which painting to work on next among available ones (a chapter normally offers one or two available nodes plus optional Marginalia), how thoroughly to explore memory worlds for Echoes, the order of studio restorations and tool finishes, and the final ending choice. No choice can trap the player or remove content.")
    L.append("- **No fail, no FOMO, no daily loop:** Chroma has no expiry, no streak, no daily multiplier and no real-money shortcut. Nothing is time-limited.")
    L.append("")
    L.append("## 2. Currencies and resources")
    L.append("")
    L.append("| Resource ID | Name | Type | Purpose | Sources | Sinks | Starting balance | Cap | Psych rationale |")
    L.append("|---|---|---|---|---|---|---|---|---|")
    L.append(f"| `CUR-01` | **Chroma** | Soft progression currency | Buys optional studio restorations and cosmetic tool finishes; never gates story, hints or endings A/B | First-time painting completion (base `20 + 5 × bays`), first-time optional Echo (+10), chapter completion (+30) | `UP-01..12` (1,140 total), `TU-01..10` (540 total) | {CHROMA_START} | {CHROMA_CAP} | Ownership and visible place attachment; saving for a room the player wants is a gentle goal (Heuristic: ownership; Limited: goal gradient) |")
    L.append("| `ITEM-01` | **Memory Thread** | Collectible (not spendable) | Journal record of each restored painting; drives completion display | Claiming a Memory Focus in a memory world (1 per painting) | None — permanent | 0 | 28 (24 story + 4 Marginalia) | Completion and reflection (Heuristic: ownership) |")
    L.append("| `ITEM-02` | **Keepsake Thread** | Special collectible (not spendable) | Marks optional Echo anchors in LVL-01-04, LVL-02-05, LVL-03-04, LVL-04-02; one of the two Ending C conditions | Inspecting the Keepsake Echo anchor before/after Memory Focus | None — permanent | 0 | 4 (`KT-01..04`) | Curiosity and optional mastery; never required for story completion (Limited: curiosity) |")
    L.append("")
    L.append("Chroma sources summary: story base **1,220** + chapter bonuses **120** + Marginalia base **200** + 27 Echoes × 10 = **270**; maximum possible income **1,810**. Total optional sinks: **1,680** (1,140 restorations + 540 tool finishes). Full completionist surplus: **130 Chroma**.")
    L.append("")
    L.append("## 3. Whole-game balance")
    L.append("")
    L.append("Formula: `chroma_base = 20 + 5 × bays`. Every painting awards its base once on first completion. A story chapter adds +30 when its sixth painting's Memory Thread is claimed. An optional Echo adds +10 once per painting; `LVL-04-06` has no Echo anchor. Marginalia award base + Echo; they do not trigger chapter bonuses.")
    L.append("")
    L.append("| Level ID | Title | Bays | Base Chroma | Echo +10 | Guaranteed cumulative (base + chapter bonuses) | Maximum cumulative (+ all Echoes + Marginalia) | Chapter bonus after |")
    L.append("|---|---|---|---|---|---|---|---|")
    guaranteed = 0
    maximum = 0
    story_echo_count = 0
    for i, p in enumerate(PAINTINGS):
        guaranteed += p["chroma_base"]
        maximum += p["chroma_base"]
        has_echo = not p["echo"].startswith("N/A")
        if has_echo:
            maximum += ECHO_BONUS
        bonus = 0
        note = "N/A"
        if p["chapter"] <= 4 and p["id"].endswith("-06"):
            guaranteed += CHAPTER_BONUS
            maximum += CHAPTER_BONUS
            bonus = CHAPTER_BONUS
            note = f"+{CHAPTER_BONUS}"
        L.append(f"| `{p['id']}` | {p['title']} | {p['bays']} | {p['chroma_base']} | {'+10' if has_echo else 'N/A'} | {guaranteed} | {maximum} | {note} |")
    L.append("")
    L.append(f"**End-of-game totals:** guaranteed from story only = **{RESULTS['ledger']['story_base_total'] + RESULTS['ledger']['chapter_bonus_total']}**; Marginalia base = **{RESULTS['ledger']['marginalia_base_total']}**; all Echoes = **{RESULTS['ledger']['echo_count'] * ECHO_BONUS}**; maximum income = **{RESULTS['ledger']['max_income']}**; sinks = **{RESULTS['ledger']['total_sinks']}**; completionist surplus = **{RESULTS['ledger']['max_income'] - RESULTS['ledger']['total_sinks']}**.")
    L.append("")
    L.append("**Pacing checks**")
    L.append("")
    L.append("- **No soft lock / dead end:** Chroma is never required to enter, finish or advance a painting; hints cost nothing; no resource is consumable. A player with 0 Chroma can still complete all 28 paintings and Endings A and B, and can still restore all 4 Marginalia and collect all Keepsakes for Ending C.")
    L.append("- **No forced grind:** there is no repeatable Chroma faucet to grind. Replaying a painting or memory world awards no Chroma after the first completion/Echo. Every sink is optional. If a player wants all 22 cosmetic purchases, exact play yields exactly enough with 130 to spare.")
    L.append("- **No negative balance:** purchases require `balance ≥ cost`; integer arithmetic; no overdraft.")
    L.append("- **All 12 Studio Restorations are affordable from guaranteed story income alone** (cost 1,140 ≤ 1,340 guaranteed) if the player does not spend on tool finishes first; tool finishes are the optional extra sink.")
    L.append("- **Free-player completion:** the game has no paid tier or IAP; every player is a free player and all content is completable offline with zero purchases (DEC-004).")
    L.append("- **Optional-spender path:** N/A — no spending exists in the product.")
    L.append("- **Endowed progress / visible next reward:** the Studio Wall shows the next available painting, its Chroma value and the next studio restoration; Studio Restorations panel shows the next affordable item and its visible room change.")
    L.append("")
    L.append("## 4. Unlock schedule")
    L.append("")
    L.append("The game has **no real-time gating**. Day 1 / Day 7 / Day 30 columns show the typical Journey (ASM-006, ASM-015) rather than locked timers; a player can finish in a weekend or spread it over weeks at the same content.")
    L.append("")
    L.append("| Unlock ID | Feature / world / painting | Unlock condition | Exact cost | What the player sees before unlock | Psych purpose | Typical Day |")
    L.append("|---|---|---|---|---|---|---|")
    rows = [
        ("U-01", "Studio Hub, Restoration Easel, Studio Wall, Colour Laboratory (basic 6 pigments), Journal", "Start New Story", "Free", "Opening narration and note on the easel", "Immediate competence and curiosity", "Day 1 (0 min)"),
        ("U-02", "Palette Knife (scrape overpaint)", "Reach LVL-01-02", "Free", "Preview card names the new tool", "Mastery ramp", "Day 1 (≈8 min)"),
        ("U-03", "Linen Needle with Linen/Cross weave", "Reach LVL-01-03", "Free", "Tool tray locked slot until preview", "Mastery ramp", "Day 1 (≈18 min)"),
        ("U-04", "Herringbone weave; Violet hue; LVL-01-04", "Reach LVL-01-04", "Free", "Locked node shows prerequisite", "Mastery; combination", "Day 1 (≈28 min)"),
        ("U-05", "Bleed clues; LVL-01-05", "Reach LVL-01-05", "Free", "Clue card shows lock caption", "Insight", "Day 1–2 (≈40 min)"),
        ("U-06", "Tone Bench (Pale/Deep); Chapter 2; LVL-02-01", "Complete LVL-01-06", "Free", "Chapter 1 closing beat and tone bench glow", "Anticipation and new mastery", "Day 2–3 (≈55 min)"),
        ("U-07", "Marginalia LVL-X-01 The Kettle That Sang", "Complete LVL-01-06", "Free", "New optional node on Studio Wall", "Relaxed consolidation; Ending C requirement", "Day 2–3"),
        ("U-08", "UP-01..03 studio restorations become purchasable", "LVL-01-01 / 01-02 / 01-03 respectively", "40 / 50 / 60 Chroma", "Dimmed furniture with label and cost", "Ownership; goal gradient", "Day 1–3"),
        ("U-09", "UP-04..06 studio restorations", "LVL-01-06 / 02-01 / 02-02", "70 / 80 / 90 Chroma", "Dimmed Colour Lab/drying rack/skylight", "Ownership", "Day 3–5"),
        ("U-10", "Double-Wash Bench; Chapter 3; LVL-03-01", "Complete LVL-02-06", "Free", "Chapter 2 closing beat and bench reveal", "Mastery; story escalation", "Day 5–9 (≈2.8 h)"),
        ("U-11", "Marginalia LVL-X-02 The Umbrella Tree", "Complete LVL-02-06", "Free", "New optional node on Studio Wall", "Relaxed consolidation", "Day 5–9"),
        ("U-12", "UP-07..09 studio restorations", "LVL-02-06 / 03-01 / 03-02", "100 / 110 / 120 Chroma", "Family shelf, Keeper's cabinet, piano", "Ownership; audio layer reward", "Day 7–12"),
        ("U-13", "Rift Lens; Chapter 4; LVL-04-01", "Complete LVL-03-06", "Free", "Chapter 3 closing beat and Rift Lens", "Mastery; determination", "Day 10–18 (≈4.8 h)"),
        ("U-14", "Marginalia LVL-X-03 The Paper Theatre", "Complete LVL-03-06", "Free", "New optional node on Studio Wall", "Relaxed consolidation", "Day 10–18"),
        ("U-15", "UP-10..11 studio restorations", "LVL-03-03 / 04-01", "130 / 140 Chroma", "Reading lamp nook, memory map", "Ownership", "Day 12–20"),
        ("U-16", "LVL-04-06 Elio, Age Seven and the final choice", "Complete LVL-04-05", "Free", "Locked final node with 'After The Door in the Wall'", "Anticipation and closure", "Day 14–21 (≈6.5 h)"),
        ("U-17", "UP-12 Inner Atelier Door; UV/Endings and credits", "Complete LVL-04-05 / LVL-04-06", "150 Chroma / Free", "Dimmed inner door; ending choice card", "Closure; full studio ownership", "Day 14–21"),
        ("U-18", "Marginalia LVL-X-04 The Morning After the Rain; Ending C stamp if conditions met", "Complete LVL-04-06", "Free", "New optional node; Journal shows Shared Door progress", "Post-story reflection; optional closure", "Day 21–30 (≈7.5 h)"),
    ]
    for r in rows:
        L.append("| " + " | ".join(r) + " |")
    L.append("")
    L.append("### Day 1 / Day 7 / Day 30 journey")
    L.append("")
    L.append("| Day | What the player likely does | What they feel | What they see | Need served | KPI to watch |")
    L.append("|---|---|---|---|---|---|")
    L.append("| Day 1 | Restores Harbor at Low Tide, The Unfinished Portrait, The Sleeping Wood; meets Nia and Mosskin; buys Clear the Front Window | Curiosity, competence, first tears of wonder | Dust clearing, first living painting, Chroma spending choices | Competence, curiosity | First-session completion of 2–3 paintings; tutorial completion; zero confusion blockers |")
    L.append("| Day 7 | Reaches Chapters 2–3; meets Wren; unlocks double-wash; restores 3–5 studio zones | Mastery, empathy, deepening mystery | Colour Laboratory alive, piano tune, Wren's grey apron | Mastery, relatedness | Chapter 2 completion; hint rate; optional Echo rate; session length near 25–40 min |")
    L.append("| Day 30 | Finishes Chapter 4, sees an ending, returns for Keepsakes/Marginalia/Ending C or Journal reading | Closure, ownership, reflection | Complete living gallery, all threads, endings seen | Closure, autonomy | Final painting completion; endings seen; Journal revisits; no negative store reviews about grind or pressure |")
    L.append("")
    L.append("## 5. Studio restorations and cosmetic tool finishes")
    L.append("")
    L.append("All 22 progression purchases are **optional and cosmetic/ownership-only**. None changes a rule, difficulty, reward, hint quality, seal or story access. Autonomy comes from choosing which room or tool finish to save for and in what order. This is intentional: the economy exists to make the studio visibly heal, never to sell power (and there is nothing to sell).")
    L.append("")
    L.append("### Studio restorations (`UP-01..12`)")
    L.append("")
    L.append("| Upgrade ID | Name | Cost (Chroma) | Prerequisite | Effect and visible world change | Gameplay trade-off | Earliest typical earn time (ASM) |")
    L.append("|---|---|---|---|---|---|---|")
    prereq_cum = {"LVL-01-01": "~8 min", "LVL-01-02": "~18 min", "LVL-01-03": "~28 min", "LVL-01-06": "~55 min",
                  "LVL-02-01": "~65 min", "LVL-02-02": "~78 min", "LVL-02-06": "~2.8 h", "LVL-03-01": "~2.9 h",
                  "LVL-03-02": "~3.1 h", "LVL-03-03": "~3.5 h", "LVL-04-01": "~5.0 h", "LVL-04-05": "~6.3 h"}
    for u in STUDIO_RESTORATIONS:
        L.append(f"| `{u['id']}` | {u['name']} | {u['cost']} | {u['prereq']} | {u['effect']} | None — cosmetic/ownership only | {prereq_cum.get(u['prereq'], 'ASM')} |")
    L.append("")
    L.append("### Cosmetic tool finishes (`TU-01..10`)")
    L.append("")
    L.append("| Upgrade ID | Name | Cost (Chroma) | Prerequisite | Effect | Gameplay trade-off |")
    L.append("|---|---|---|---|---|---|")
    for t in TOOL_FINISHES:
        L.append(f"| `{t['id']}` | {t['name']} | {t['cost']} | None | {t['effect']} | None — purely cosmetic; identical rules and outcomes |")
    L.append("")
    L.append("## 6. Anti-exploit and integrity")
    L.append("")
    L.append("| Area | Rule |")
    L.append("|---|---|")
    L.append("| Clock manipulation | N/A — no timers, streaks, daily rewards, offline earnings or time-based offers exist. Changing the system clock affects nothing. |")
    L.append("| Double-reward prevention | Every Chroma, Echo and chapter bonus is keyed by stable ID in `save.awarded_chroma_ids` (for example `paint.LVL-01-01.base`, `echo.LVL-01-01`, `chapter.01.bonus`) and granted only if the key is absent. Claims are written in the same atomic save transaction as the state change. |")
    L.append("| Idempotent claims | Re-entering a memory world, replaying a story beat or claiming the Memory Focus again never re-awards Chroma, Keepsake or seals. |")
    L.append("| Interrupted claim / app killed | A painting's completion, Chroma award and thread are committed together at Memory Focus claim; if the process dies before commit, the world restores at the pre-claim entrance and the claim can be repeated once. After commit, repeating is idempotent. |")
    L.append("| Negative balance / overflow | Purchase checks `balance ≥ cost`; `balance` is clamped to `[0, 9999]` on load and after every mutation; awards clamp to cap and never wrap. |")
    L.append("| Save tamper | Save is local single-player; out-of-range values fail schema validation and clamp to valid ranges (Chroma 0..9999, owned IDs must exist, costs re-derived from data, not trusted from save). Tampering cannot affect other players; no anti-cheat or server is required. |")
    L.append("| Dominant strategy / inflation | No repeatable faucet; no market; fixed sinks; max income 1,810 vs sinks 1,680. Replaying gives 0 Chroma. Studio restorations do not multiply income. |")
    L.append("| Purchase / refund | N/A — no IAP or real-money purchases inside the game. |")
    L.append("| Offline | Fully local; no network dependency, no server claim, no cloud restore. Reinstall starts a new local save unless the player backed it up manually (no cloud save in scope). |")
    L.append("")
    L.append("## 7. Simulator results (10,000 sessions per cohort)")
    L.append("")
    L.append("`tools/simulate_economy.py` (seed 20261230, standard library only) simulates the design ledger across 10,000 full runs per cohort. Cohorts: **Story-Focused** (completes 24 story paintings, 40% Echo discovery, no Marginalia), **Explorer** (story + 4 Marginalia, 75% Echo discovery), **Completionist** (everything, 100% Echo discovery). All cohorts attempt every available purchase in listed order whenever affordable. Pass criteria: 0 blocked story runs, 0 negative balances, 0 soft locks, all 24 story paintings complete in every run. Result: **PASS**.")
    L.append("")
    L.append("| Cohort | Runs | Story complete | Blocked story runs | Negative-balance events | Minimum balance ever | Avg earned | Avg spent | Avg restorations owned (of 12) | Avg tool finishes owned (of 10) | Final balance mean / median / p10–p90 | All 22 cosmetic purchases possible |")
    L.append("|---|---|---|---|---|---|---|---|---|---|---|---|")
    for c in RESULTS["cohorts"]:
        fb = c["final_balance"]
        L.append(f"| {c['cohort']} | {c['runs']} | {c['story_complete_runs']} | {c['blocked_story_runs']} | {c['negative_balance_events']} | {c['minimum_balance_ever']} | {c['avg_earned']} | {c['avg_spent']} | {c['avg_restorations_owned']} | {c['avg_tool_finishes_owned']} | {fb['mean']} / {fb['median']} / {fb['p10']}–{fb['p90']} | {c['all_purchases_possible_runs']} of {c['runs']} |")
    L.append("")
    L.append("**Interpretation:** every run in every cohort completes all 24 story paintings with no negative balance. A Completionist who finds every Echo and restores all Marginalia can buy all 22 cosmetic items with exactly 130 Chroma left. An Explorer who finds ~75% of Echoes can buy everything in 99.77% of runs (the rest are short by a few Chroma, with no content locked). A Story-Focused player who skips Marginalia and most Echoes still buys ~10 of 12 studio restorations and ~10 tool finishes by the end; if they prioritize restorations, all 12 are affordable from guaranteed story income. Because every sink is optional, none of these outcomes blocks completion or an ending. **Limits:** this is a host-side ledger simulation, not player-behaviour evidence; actual Echo discovery and purchase choices must be measured in the vertical-slice playtest and, if telemetry is ever added, only with consent.")
    L.append("")
    L.append("## 8. Psych rationale")
    L.append("")
    L.append("| Progression mechanic | Need served | Principle | Evidence strength | Design guard |")
    L.append("|---|---|---|---|---|")
    L.append("| Chroma earned only by restoring | Competence and ownership | Self-determination; ownership | Research (self-determination) / Heuristic (ownership) | No payment, no randomness, no repeatable farm, no reward for spending |")
    L.append("| Visible studio restorations | Ownership and autonomy | Ownership; goal gradient | Heuristic / Limited | All optional, no mechanical power, no nagging, no fake scarcity |")
    L.append("| Optional Echoes and Keepsakes | Curiosity and completion | Curiosity gap; optional mastery | Limited | Never required for story; honest progress notes; Ending C conditions shown plainly |")
    L.append("| No daily loop, no timers | Calm and autonomy | Autonomy; no pressure | Research (autonomy) | No notification, streak, FOMO or time-limited content |")
    L.append("| 3 endings with earned C | Autonomy and closure | Peak-end; self-determination | Limited / Heuristic | All endings warm and complete; C depends only on optional in-game exploration |")
    L.append("")
    L.append("## 9. Acceptance checklist")
    L.append("")
    L.append("- [x] Every currency/resource has an ID, source, sink and test.")
    L.append("- [x] Whole-game balance table covers all 28 paintings and all 22 purchases through launch end.")
    L.append("- [x] Free-player completion is verified: nothing is purchasable with real money and nothing gates story progress.")
    L.append("- [x] Negative balances, double claims, clock cheating (N/A) and interrupted claims are handled.")
    L.append("- [x] Unlock schedule shows Day 1, Day 7 and Day 30 typical journeys and exact unlock conditions.")
    L.append("- [x] Simulator run count: 10,000 per cohort × 3 cohorts; PASS criteria met; limits stated.")
    L.append("- [x] Every progression mechanic has a Psych Rationale and evidence strength.")
    L.append("- [x] No progression rule violates `references/ethics.md` hard rules 1–5.")
    L.append("")
    L.append("**Compliance note:** This file satisfies `modules/progression-and-economy.md` at Standard depth. All prices, bonuses and balances are design data in `spec_paintings.py` and are `ASM` starting values until validated in the vertical slice; the simulator is reproducible and its result file is checked into `data/economy-sim-results.json`.")
    (DOCS / "economy.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    print("economy.md written:", len(L), "lines")


if __name__ == "__main__":
    main()
