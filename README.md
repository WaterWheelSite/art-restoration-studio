# Art Restoration Studio — The Paintings That Remember

> *"Every painting holds a memory. Every colour hides a secret. And some memories are waiting to be painted back into existence."*

A story-driven **2.5D art-restoration mystery adventure** in which **Elio**, a young apprentice painter, inherits his grandmother's abandoned atelier, restores damaged paintings through a tactile loop of cleaning, mending, scraping, pigment mixing and painting, and then steps through each finished canvas into the living memory world hidden inside it.

This public repository under the **WaterWheelSite** organization holds the complete **Standard-preset game design and implementation-plan package** under [`.docs/gameplan/`](.docs/gameplan/) plus reproducible host tooling under [`tools/`](tools/). It is a **design package and Unity implementation plan, not a Unity project or playable build**: no Unity code, generated art/audio files, build, runtime test or playtest exists yet. Gate 4 and Gate 6 are honestly recorded as `HOLD`.

## Start here

- **[GAME-DESIGN.md](.docs/gameplan/GAME-DESIGN.md)** — complete master document with sections, register snapshots, traceability summary and final self-check
- [PROGRESS.md](.docs/gameplan/PROGRESS.md) — gate/batch status, host evidence, open counts and next actions
- [deliverable-manifest.md](.docs/gameplan/deliverable-manifest.md) — 32 deliverables (27 Written, 5 N/A — reason)
- [asset-engine.md](.docs/gameplan/asset-engine.md) — mandatory asset prompt pack: **293 generated prompts** (200 visual, 78 SFX variants, 15 music outputs) + **100 source-only rows**; coverage PASS, 0 missing

## Design package map

| Area | File |
|---|---|
| Game Profile, classification, needs, Experience Hypothesis, risks, smallest prototype | [`profile.md`](.docs/gameplan/profile.md) |
| Module activation (18 ACTIVE, 5 NOT APPLICABLE, 0 BLOCKED) | [`module-activation.md`](.docs/gameplan/module-activation.md) |
| Reuse audit (24 candidates: 7 REUSE, 4 CONFIGURE, 13 NEW) | [`reuse-register.csv`](.docs/gameplan/reuse-register.csv) |
| Core loop, 18 controls, pigment grammar, state model, 20 objects, tutorial, hints/assist, 13 mechanics | [`mechanics.md`](.docs/gameplan/mechanics.md) |
| Six-step colour combo and 24 reward rows (`COL-01..06`, `DM-001..024`) | [`reward-map.md`](.docs/gameplan/reward-map.md) |
| 4 chapters × 6 story paintings + 4 Marginalia, 8 fully specified samples, data schema, pipeline | [`levels.md`](.docs/gameplan/levels.md), [`data/paintings.json`](.docs/gameplan/data/paintings.json) |
| Premise, world rules, 5 cast members, 61 skippable beats, 4 Mystery Boxes, 3 endings | [`narrative.md`](.docs/gameplan/narrative.md) |
| Chroma economy, 12 studio restorations, 10 cosmetic finishes, unlocks, 30,000-run simulator | [`economy.md`](.docs/gameplan/economy.md) |
| 24 screens, navigation/back rules, measured tokens, typography, components, Unity UI plan | [`screens-and-ui.md`](.docs/gameplan/screens-and-ui.md) |
| Art direction, hybrid 2.5D representation, soft-depth look for 2D, asset contract, budgets | [`art-assets.md`](.docs/gameplan/art-assets.md), [`data/asset-register.csv`](.docs/gameplan/data/asset-register.csv) |
| 88 animations, 40 SFX bases / 78 variants, 8 music families / 15 outputs, 8 haptics | [`animation-audio.md`](.docs/gameplan/animation-audio.md) |
| Unity 6000.3.30f1 LTS / URP architecture, 18 systems, atomic save, budgets, CI, debug strip | [`technical-plan.md`](.docs/gameplan/technical-plan.md) |
| Measurable accessibility `A11Y-01..16`, reduced motion, sound-off, English launch, key workflow | [`accessibility-localization.md`](.docs/gameplan/accessibility-localization.md) |
| 107 test cases, Gate 4 prototype protocol, Round 2 plan, smoke list, honest HOLD status | [`test-notes.md`](.docs/gameplan/test-notes.md) |
| MVP/launch scope, cut list, roles, milestones, budget, store copy/assets, privacy, licences, IP checklist, 90-day plan | [`release-legal.md`](.docs/gameplan/release-legal.md) |
| Full Standard ethics audit (76 rows, `EQ-01..EQ-21`, 0 open FIX) | [`ethics-audit.md`](.docs/gameplan/ethics-audit.md) |
| Registers: requirements (40), ID registry, assumptions (30), decisions (21), open questions (13), risks (14), policy (9), traceability (689 rows) | [`registers/`](.docs/gameplan/registers/) |

## At a glance

- **Genre / view:** 2.5D story-driven art-restoration mystery adventure; hybrid presentation — expressive 3D characters and hero props on a side-view X–Y plane against four-layer painted 2D backdrops, with 2D soft-depth UI.
- **Core verbs:** clean grime with the Soft Fan → mend tears with matching weave → scrape overpaint → read the Memory Echo clue → mix 2 or 3 pigment vials → paint the bay → awaken the painting → step into its memory world → restore two anchors, optional Echo, claim the Memory Thread → story beat → Chroma and seals.
- **Rules:** deterministic; **no fail state, no timer, no move limit**; free unlimited hints, Undo and Reset Bay; 7 memory hues from 6 base pigments; Pale/Deep tones; double-wash; ordered rift chains; 3 seals (Restored, Attuned, Unaided).
- **Scope:** 4 chapters × 6 = 24 story paintings + 4 optional Marginalia = **28 paintings**, **172 bays** (148 story + 24 Marginalia), **61 story beats**, **4 Mystery Boxes**, **3 complete endings** (Ending C earned by all 4 Keepsake Threads + all 4 Marginalia), **12** visible studio restorations, **10** cosmetic tool finishes.
- **Platform / model (assumptions, not confirmed):** Windows 10/11 PC via Steam, Steam Deck Verified target; keyboard/mouse + XInput gamepad; English at launch; premium one-time purchase (USD 19.99 planning tier); **no ads, IAP, live ops, daily loops, notifications, telemetry, cloud save or external links inside the game**.
- **Accessibility:** 27/27 measured contrast pairs PASS (host); icon + name + pattern for every hue; reduced motion; full sound-off play; 150% text; high contrast; keyboard/gamepad + remap; hold-free mode; ≤3 flashes/s; captions; 48 px targets.
- **Assets:** 200 visual outputs, 78 SFX variants, 15 music outputs = **293 generated prompts** + **100 source-only rows** (2 fonts, 11 authored 3D meshes, 21 skeletal clips, 59 procedural animations, 7 real captures HOLD); 165 asset-register contract rows; **0 missing prompts**.
- **Host checks (design data only):** canonical replay **8/8 PASS**; economy simulator **10,000 runs × 3 cohorts PASS** (0 blocked story, 0 negative balances); contrast **27/27 PASS**; package validator **PASS** (see `tools/validation_result.txt`).

## Status

- **Design package:** complete at Standard design depth (Gates 1, 2, 3, 5 pass at design level; host validator passes).
- **Gate 4 — Prototype:** `HOLD — awaiting prototype test results` (`OQ-009`). No Unity greybox build or 5-player playtest has been run.
- **Gate 6 — Release readiness:** `HOLD — verification pending` (`OQ-010`). No Unity build, runtime test, Deck/PC performance/soak, full accessibility pass, store capture, IP/trademark search, privacy notice, rating questionnaire or legal sign-off exists yet.
- **Next steps:** confirm `ASM-001..030` and `OQ-001..012`; bootstrap the Unity 6 LTS project; build the 3-unit greybox prototype (`LVL-01-01`, `LVL-01-02`, compressed `LVL-02-01`) with the 12 `TEMP-ASSET` placeholders described in `test-notes.md` §4; run the 5-player Gate 4 playtest; then begin the M2 vertical slice per `release-legal.md` §2.4.

## Validate the package

Requires Python 3.10+ (standard library only). Run from the repository root:

```powershell
python tools/validate_package.py
```

```powershell
python tools/replay_paintings.py
```

```powershell
python tools/simulate_economy.py
```

```powershell
python tools/check_contrast.py
```

`validate_package.py` checks required deliverables, forbidden placeholders, content counts, prompt coverage, register counts, cross-document ID references, manifest statuses, ethics coverage and gate language. `replay_paintings.py` validates the 8 canonical sample paintings against the pigment/layer/rift rules. `simulate_economy.py` runs 10,000 full-ledger sessions per cohort for three cohorts. `check_contrast.py` measures all 27 UI colour pairs with the WCAG 2.2 formula. All exit `0` on success; `tools/validation_result.txt` records the latest run.

Deterministic generators (run before validation when editing the canonical specs in `tools/spec_paintings.py`, `tools/spec_assets.py` or `tools/spec_audio.py`):

```powershell
python tools/build_generated.py
python tools/build_levels_md.py
python tools/build_economy_md.py
python tools/build_ui_md.py
python tools/build_test_notes_md.py
python tools/build_ethics_md.py
python tools/build_traceability.py
```

## Repository layout

```text
.docs/gameplan/          Design and implementation package (master doc, section files, registers, data, asset-engine)
  data/                  paintings.json, asset-register.csv, economy-sim-results.json, contrast-results.json
  registers/             requirements, id-registry, assumptions, decision-log, open-questions, risk-register, policy-register, traceability
tools/                   Canonical specs, document generators, replay, economy simulator, contrast checker, package validator, result files
README.md                This file
```

## Assumptions and open items

All assumptions are listed in `.docs/gameplan/registers/assumptions.md` (30), decisions in `decision-log.md` (21), risks in `risk-register.md` (14) and open questions in `open-questions.md` (13). Key assumptions to confirm first: Standard preset (`OQ-001`), PC/Steam + Steam Deck target and premium model (`OQ-002`), age band 10+ (`OQ-003`), scope 24 + 4 paintings (`OQ-004`), title/IP clearance (`OQ-005`, `OQ-008`), team/roles (`OQ-007`), hybrid 3D/2D pipeline (`OQ-011`) and economy/Ending C balance after playtest (`OQ-012`).

## Licences

Code and original package text in this repository are project-owned by WaterWheelSite. Fonts referenced for production (Fraunces, Atkinson Hyperlegible) are SIL Open Font License 1.1; third-party tools and Unity package terms are listed in `release-legal.md` §6.4. No third-party art, music or sound assets are included in this repository; all generated asset prompts are original to this project.
