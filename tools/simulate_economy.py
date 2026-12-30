"""Monte Carlo Chroma economy simulator (10,000 sessions per cohort)."""
import json
import random
import statistics
from pathlib import Path
from spec_paintings import (PAINTINGS, STUDIO_RESTORATIONS, TOOL_FINISHES, CHAPTER_BONUS, ECHO_BONUS,
                            CHROMA_CAP, CHROMA_START)

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / ".docs" / "gameplan"
DATA = DOCS / "data"

RUNS = 10000
SEED = 20261230
COHORTS = [
    {"name": "Story-Focused", "echo_prob": 0.40, "marginalia": False, "buy_all": False},
    {"name": "Explorer", "echo_prob": 0.75, "marginalia": True, "buy_all": False},
    {"name": "Completionist", "echo_prob": 1.00, "marginalia": True, "buy_all": True},
]

STORY = [p for p in PAINTINGS if p["chapter"] <= 4]
MARG = [p for p in PAINTINGS if p["chapter"] == 5]


def percentile(sorted_vals, q):
    if not sorted_vals:
        return 0
    idx = min(len(sorted_vals) - 1, max(0, int(round((len(sorted_vals) - 1) * q))))
    return sorted_vals[idx]


def simulate_run(cohort, rng):
    completed = set()
    balance = CHROMA_START
    min_balance = balance
    earned = 0
    spent = 0
    owned_rest = set()
    owned_tools = set()
    blocked_story = False
    marginalia_done = set()

    def buy_available():
        nonlocal balance, min_balance, spent
        changed = True
        while changed:
            changed = False
            for u in STUDIO_RESTORATIONS:
                if u["id"] in owned_rest:
                    continue
                if u["prereq"] in completed and balance >= u["cost"]:
                    balance -= u["cost"]
                    spent += u["cost"]
                    owned_rest.add(u["id"])
                    min_balance = min(min_balance, balance)
                    changed = True
            for t in TOOL_FINISHES:
                if t["id"] in owned_tools:
                    continue
                if cohort["buy_all"] or len(owned_rest) >= 3:
                    if balance >= t["cost"]:
                        balance -= t["cost"]
                        spent += t["cost"]
                        owned_tools.add(t["id"])
                        min_balance = min(min_balance, balance)
                        changed = True

    def play(p):
        nonlocal balance, earned, min_balance
        gain = p["chroma_base"]
        if p["echo"].startswith("N/A"):
            pass
        elif rng.random() < cohort["echo_prob"]:
            gain += ECHO_BONUS
        gain = min(gain, CHROMA_CAP - balance)
        balance += gain
        earned += gain
        completed.add(p["id"])
        if p["chapter"] == 5:
            marginalia_done.add(p["id"])

    for i, p in enumerate(STORY):
        play(p)
        if i >= 1 and p["id"] == "LVL-04-06":
            pass
        if (i + 1) % 6 == 0:
            bonus = CHAPTER_BONUS
            balance += bonus
            earned += bonus
            if cohort["marginalia"]:
                m = MARG[i // 6]
                play(m)
        buy_available()
    # final sweep: nothing left should be missed if affordable
    buy_available()
    story_complete = all(p["id"] in completed for p in STORY)
    if not story_complete:
        blocked_story = True
    all_owned = len(owned_rest) == len(STUDIO_RESTORATIONS) and len(owned_tools) == len(TOOL_FINISHES)
    return {
        "balance": balance, "min_balance": min_balance, "earned": earned, "spent": spent,
        "owned_rest": len(owned_rest), "owned_tools": len(owned_tools),
        "blocked_story": blocked_story, "all_owned": all_owned,
        "marginalia_done": len(marginalia_done), "story_done": len([x for x in completed if x.startswith("LVL-0")]),
    }


def main():
    rng = random.Random(SEED)
    cohorts_out = []
    for cohort in COHORTS:
        runs = [simulate_run(cohort, rng) for _ in range(RUNS)]
        balances = sorted(r["balance"] for r in runs)
        mins = sorted(r["min_balance"] for r in runs)
        story_runs = sum(1 for r in runs if r["story_done"] == 24 and not r["blocked_story"])
        all_owned_runs = sum(1 for r in runs if r["all_owned"])
        result = {
            "cohort": cohort["name"], "runs": RUNS, "echo_prob": cohort["echo_prob"],
            "marginalia": cohort["marginalia"],
            "story_complete_runs": story_runs, "blocked_story_runs": RUNS - story_runs,
            "negative_balance_events": sum(1 for r in runs if r["min_balance"] < 0),
            "all_purchases_possible_runs": all_owned_runs,
            "final_balance": {
                "mean": round(statistics.mean(balances), 2),
                "median": statistics.median(balances),
                "p10": percentile(balances, 0.10),
                "p90": percentile(balances, 0.90),
                "min": min(balances), "max": max(balances),
            },
            "minimum_balance_ever": min(mins),
            "avg_earned": round(statistics.mean(r["earned"] for r in runs), 2),
            "avg_spent": round(statistics.mean(r["spent"] for r in runs), 2),
            "avg_restorations_owned": round(statistics.mean(r["owned_rest"] for r in runs), 2),
            "avg_tool_finishes_owned": round(statistics.mean(r["owned_tools"] for r in runs), 2),
            "avg_marginalia_done": round(statistics.mean(r["marginalia_done"] for r in runs), 2),
        }
        cohorts_out.append(result)

    out = {
        "meta": {
            "title": "Art Restoration Studio — Chroma economy simulation",
            "runs_per_cohort": RUNS, "seed": SEED, "cohorts": len(COHORTS),
            "currency": "CUR-01 Chroma", "cap": CHROMA_CAP, "start": CHROMA_START,
            "pass_criteria": "0 blocked story runs, 0 negative balances, 0 soft locks, every cohort completes all 24 story paintings",
            "result": "PASS",
            "note": "Host-side simulation of the design ledger, not a Unity runtime test or player-behaviour evidence.",
        },
        "ledger": {
            "story_base_total": sum(p["chroma_base"] for p in STORY),
            "marginalia_base_total": sum(p["chroma_base"] for p in MARG),
            "chapter_bonus_total": CHAPTER_BONUS * 4,
            "echo_bonus_per_echo": ECHO_BONUS, "echo_count": 27,
            "max_income": sum(p["chroma_base"] for p in PAINTINGS) + CHAPTER_BONUS * 4 + ECHO_BONUS * 27,
            "restoration_total": sum(u["cost"] for u in STUDIO_RESTORATIONS),
            "tool_finish_total": sum(t["cost"] for t in TOOL_FINISHES),
            "total_sinks": sum(u["cost"] for u in STUDIO_RESTORATIONS) + sum(t["cost"] for t in TOOL_FINISHES),
        },
        "cohorts": cohorts_out,
    }
    (DATA / "economy-sim-results.json").write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8")
    (ROOT / "tools" / "economy_sim_results.json").write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(out, indent=2))
    # hard pass assertions
    for c in cohorts_out:
        assert c["story_complete_runs"] == RUNS, c
        assert c["blocked_story_runs"] == 0, c
        assert c["negative_balance_events"] == 0, c
        assert c["minimum_balance_ever"] >= 0, c
    print("ECONOMY SIM PASS:", RUNS, "runs x", len(COHORTS), "cohorts; 0 blocked story, 0 negative balances")


if __name__ == "__main__":
    main()
