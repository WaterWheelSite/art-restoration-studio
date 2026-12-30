# Progress — Art Restoration Studio: The Paintings That Remember

- **Output root (absolute):** `C:\Work\Game-dev\art-restoration-studio\.docs\gameplan\`
- **Repository:** `https://github.com/WaterWheelSite/art-restoration-studio` (public, created 2026-12-30)
- **Preset / mode:** Standard (ASM-001, DEC-001) · one-go mode, Checkpoints 1–3 completed without `"continue"` waits
- **Last rebuilt:** 2026-12-30
- **Next action:** confirm `ASM-001..030` and `OQ-001..012`; bootstrap the Unity 6 LTS project; build the 3-unit greybox prototype with 12 `TEMP-ASSET` placeholders; run the 5-player Gate 4 playtest; then start M2 vertical slice per `release-legal.md` §2.4.

## Gate and batch checklist

| Gate / batch | Status | Evidence / notes |
|---|---|---|
| **Gate 1 — Understand (Checkpoint 1)** | **PASS at design level** | `profile.md` complete (needs, promise, hypothesis, axes, risks, smallest prototype); `module-activation.md` covers all 23 catalog rows (18 ACTIVE, 5 N/A, 0 BLOCKED); registers initialized; master document created. |
| **Gate 2 — Reuse audit** | **PASS at design level** | `reuse-register.csv` 24 candidates (7 REUSE, 4 CONFIGURE, 13 NEW, 0 COMPOSE/EXTEND/REBUILD); evidence from local workspace, sibling tools, `WaterWheelSite/unity-publishing-pipeline`, `WaterWheelSite/game-dev-unity-skills`. No runtime component claimed without evidence. Unity integration HOLD (no Unity project). |
| **Gate 3 — Design, Batch A (core play/content)** | **COMPLETE at design level** | `mechanics.md` (13 mechanics, 18 controls, 20 objects, states, tutorial, hints/assist, no-fail recovery); `reward-map.md` (COL-01..06, DM-001..024); `levels.md` (28 paintings, 8 full samples); `narrative.md` (5 cast, 61 beats, 4 Mystery Boxes, 3 endings); `economy.md` (Chroma ledger, 12 UP, 10 TU, 30,000-run simulator). |
| **Gate 3 — Design, Batch B (presentation)** | **COMPLETE at design level** | `screens-and-ui.md` (24 screens, tokens, measured contrast, components, Unity UI plan); `art-assets.md` (hybrid 2.5D direction, contract, budgets, pipeline); `animation-audio.md` (88 ANM, 40 SFX bases/78 variants, 15 music outputs, 8 haptics). |
| **Gate 3 — Design, Batch C (engagement/operations)** | **N/A — reasons recorded** | Monetization/live ops, retention, analytics/privacy are NOT APPLICABLE (premium offline single-player; no ads/IAP/live ops/daily/telemetry — DEC-004). Reasons in `module-activation.md`, `deliverable-manifest.md`, `GAME-DESIGN.md` §3. |
| **Gate 3 — Design, Batch D (technical/quality/release)** | **COMPLETE at design level** | `technical-plan.md` (18 systems, save/migration, budgets, CI, debug strip); `accessibility-localization.md` (A11Y-01..16, English launch, key workflow); `test-notes.md` (107 cases, prototype protocol, Round 2, smoke list, evidence log); `release-legal.md` (scope, cut list, milestones, budget, store, privacy/data, licences, IP checklist, 90-day plan). |
| **Gate 5 — Production plan and traceability (Checkpoint 2)** | **PASS at design level** | `registers/traceability.csv` 689 rows; 40 requirements all covered; all ID families resolve; `deliverable-manifest.md` 32 items (27 Written, 5 N/A — reason); `asset-engine.md` coverage PASS (293 generated prompts + 100 source-only rows, 0 missing). |
| **Gate 4 — Prototype (Checkpoint 3)** | **`HOLD — awaiting prototype test results`** (`OQ-009`) | No Unity greybox build or 5-player playtest has been run. Scope, 12 `TEMP-ASSET` placeholders, protocol, tasks, measures and pass thresholds are complete in `test-notes.md` §4–§5. |
| **Gate 6 — Release readiness and handoff (Checkpoint 3)** | **`HOLD — verification pending`** (`OQ-010`) | No Unity project/build, Unity test run, device/Deck profiling, 30-minute soak, full accessibility pass, real store capture, IP/trademark search, privacy notice URL, rating questionnaire or legal sign-off exists. All required verification items listed with owners in `release-legal.md` and `test-notes.md` §6. |

## Host-side validation actually run (2026-12-30)

These are **design-package checks**, not Unity runtime, feel, performance or playtest evidence.

| Check | Command | Result | Evidence file |
|---|---|---|---|
| Package consistency validator | `python tools/validate_package.py` | **PASS — 139/139 checks, 0 failures** (host design-data checks only; not Unity runtime) | `tools/validation_result.txt` |
| Canonical sample replay | `python tools/replay_paintings.py` | **PASS — 8/8 sample paintings COMPLETE**; 20 non-sample high-level paintings await production bay authoring | `tools/replay_result.txt` |
| Economy simulator | `python tools/simulate_economy.py` | **PASS — 10,000 runs × 3 cohorts**; 0 blocked story runs, 0 negative balances; Completionist final balance 130 | `data/economy-sim-results.json`, `tools/economy_sim_results.json` |
| Contrast measurement | `python tools/check_contrast.py` | **PASS — 27 pairs, 0 FAIL** (lowest text 4.65:1, focus ring 3.59:1) | `data/contrast-results.json` |
| Asset prompt coverage | inside validator | **PASS — 293 generated prompts (200 visual + 78 SFX + 15 music) + 100 source-only rows, 0 missing** | `asset-engine.md` |
| Unity tests / build / soak / playtest / legal | — | **HOLD — not executed; no Unity project/build exists** | — |

## Open counts (from registers)

| Register | Count | Notes |
|---|---|---|
| Requirements (`REQ-*`) | 40 | P0 23, P1 15, P2 2, P3 0; all Specified — runtime HOLD |
| Test cases (`TC-*`) | 107 | 14 UI, 25 core, 10 content, 6 economy, 4 character, 6 animation, 6 audio, 15 accessibility, 6 save, 4 performance, 4 narrative, 3 playtest, 4 release |
| Assumptions (`ASM-*`) | 30 | Open — none confirmed by user yet |
| Decisions (`DEC-*`) | 21 | Recorded 2026-12-30 |
| Open questions (`OQ-*`) | 13 | `OQ-009` Gate 4 HOLD; `OQ-010` Gate 6 HOLD |
| Risks (`RSK-*`) | 14 | All Open |
| Policy items (`POL-*`) | 9 | Checked 2026-12-30; next review 2027-01-30 and before M5/M6 |
| Reuse candidates (`RW-*`) | 24 | 7 REUSE, 4 CONFIGURE, 13 NEW |
| Traceability rows | 689 | All REQ IDs covered; unresolved references 0 under validator |
| Deliverable manifest items (`DEL-*`) | 32 | 27 Written; 5 N/A — reason |
| Unique IDs discovered | 1,174 | Exact family counts in `registers/id-registry.md` (regenerated at final rebuild) |

## Deliverable manifest status summary

- **Written (27):** `GAME-DESIGN.md`, `PROGRESS.md`, `profile.md`, `module-activation.md`, `reuse-register.csv`, `mechanics.md`, `reward-map.md`, `ethics-audit.md`, `test-notes.md`, `screens-and-ui.md`, `levels.md`, `narrative.md`, `economy.md`, `art-assets.md`, `animation-audio.md`, `technical-plan.md`, `accessibility-localization.md`, `release-legal.md`, `asset-engine.md`, `deliverable-manifest.md`, `registers/*`, `data/paintings.json`, `data/asset-register.csv`, `data/economy-sim-results.json`, `data/contrast-results.json`, `tools/*`, `README.md`.
- **N/A — reason (5):** `simulation.md`, `ai-procedural.md`, `monetization.md`, `retention.md`, `analytics-privacy.md`.
- **Planned:** 0.

## Checkpoint summary for handoff

- **Checkpoint 1 (Profile):** passed at design level — Standard preset, 18 active modules, 5 N/A; key assumptions ASM-001..030; open questions OQ-001..013.
- **Checkpoint 2 (Design):** complete at design level — 27 written docs/data/tooling deliverables; 689 traceability rows; 293 generated prompts, 0 missing; host validation PASS; no Checkpoint-2 blocking defect known.
- **Checkpoint 3 (Prototype result and handoff):** Gate 4 **HOLD — awaiting prototype test results**; Gate 6 **HOLD — verification pending**; release not claimed. Exact next actions with owners are in `release-legal.md` §2.4 and `registers/open-questions.md`.
