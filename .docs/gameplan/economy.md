# Progression and Economy

Owner: `modules/progression-and-economy.md`. Canonical data: `tools/spec_paintings.py`, `data/paintings.json`. Economy simulator: `tools/simulate_economy.py`; results: `data/economy-sim-results.json`. Progression pacing values are `ASM` until playtested; ledger arithmetic and simulator counts are exact for the definitions in this package.

## 1. Progression goals and player choices

- **Story progression:** restore 24 story paintings in a fixed, linear chapter order. No painting is ever locked behind Chroma, a purchase, a hint, a grind or a timer. Every painting can be completed with zero Chroma and zero hints (all hints are free anyway).
- **Collection progression:** 28 Memory Threads (24 story + 4 Marginalia), 27 optional Echo notes, 4 Keepsake Threads (`KT-01..04`), 3 seals per story painting (Restored, Attuned, Unaided), 12 Studio Restorations (`UP-01..12`), 10 cosmetic Tool Finishes (`TU-01..10`) and 3 ending stamps (one per ending).
- **Player choices:** which painting to work on next among available ones (a chapter normally offers one or two available nodes plus optional Marginalia), how thoroughly to explore memory worlds for Echoes, the order of studio restorations and tool finishes, and the final ending choice. No choice can trap the player or remove content.
- **No fail, no FOMO, no daily loop:** Chroma has no expiry, no streak, no daily multiplier and no real-money shortcut. Nothing is time-limited.

## 2. Currencies and resources

| Resource ID | Name | Type | Purpose | Sources | Sinks | Starting balance | Cap | Psych rationale |
|---|---|---|---|---|---|---|---|---|
| `CUR-01` | **Chroma** | Soft progression currency | Buys optional studio restorations and cosmetic tool finishes; never gates story, hints or endings A/B | First-time painting completion (base `20 + 5 × bays`), first-time optional Echo (+10), chapter completion (+30) | `UP-01..12` (1,140 total), `TU-01..10` (540 total) | 0 | 9999 | Ownership and visible place attachment; saving for a room the player wants is a gentle goal (Heuristic: ownership; Limited: goal gradient) |
| `ITEM-01` | **Memory Thread** | Collectible (not spendable) | Journal record of each restored painting; drives completion display | Claiming a Memory Focus in a memory world (1 per painting) | None — permanent | 0 | 28 (24 story + 4 Marginalia) | Completion and reflection (Heuristic: ownership) |
| `ITEM-02` | **Keepsake Thread** | Special collectible (not spendable) | Marks optional Echo anchors in LVL-01-04, LVL-02-05, LVL-03-04, LVL-04-02; one of the two Ending C conditions | Inspecting the Keepsake Echo anchor before/after Memory Focus | None — permanent | 0 | 4 (`KT-01..04`) | Curiosity and optional mastery; never required for story completion (Limited: curiosity) |

Chroma sources summary: story base **1,220** + chapter bonuses **120** + Marginalia base **200** + 27 Echoes × 10 = **270**; maximum possible income **1,810**. Total optional sinks: **1,680** (1,140 restorations + 540 tool finishes). Full completionist surplus: **130 Chroma**.

## 3. Whole-game balance

Formula: `chroma_base = 20 + 5 × bays`. Every painting awards its base once on first completion. A story chapter adds +30 when its sixth painting's Memory Thread is claimed. An optional Echo adds +10 once per painting; `LVL-04-06` has no Echo anchor. Marginalia award base + Echo; they do not trigger chapter bonuses.

| Level ID | Title | Bays | Base Chroma | Echo +10 | Guaranteed cumulative (base + chapter bonuses) | Maximum cumulative (+ all Echoes + Marginalia) | Chapter bonus after |
|---|---|---|---|---|---|---|---|
| `LVL-01-01` | Harbor at Low Tide | 3 | 35 | +10 | 35 | 45 | N/A |
| `LVL-01-02` | The Unfinished Portrait | 4 | 40 | +10 | 75 | 95 | N/A |
| `LVL-01-03` | The Sleeping Wood | 4 | 40 | +10 | 115 | 145 | N/A |
| `LVL-01-04` | The City That Went Quiet | 5 | 45 | +10 | 160 | 200 | N/A |
| `LVL-01-05` | The Lighthouse Keeper's Daughter | 5 | 45 | +10 | 205 | 255 | N/A |
| `LVL-01-06` | The Keeper's First Door | 5 | 45 | +10 | 280 | 340 | +30 |
| `LVL-02-01` | Orchard in First Frost | 5 | 45 | +10 | 325 | 395 | N/A |
| `LVL-02-02` | The Rain-Written Letters | 5 | 45 | +10 | 370 | 450 | N/A |
| `LVL-02-03` | The Dancer in the Blue Hour | 6 | 50 | +10 | 420 | 510 | N/A |
| `LVL-02-04` | The Glasshouse at Noon | 6 | 50 | +10 | 470 | 570 | N/A |
| `LVL-02-05` | The Cartographer's Last Map | 6 | 50 | +10 | 520 | 630 | N/A |
| `LVL-02-06` | The Colourless at the Window | 6 | 50 | +10 | 600 | 720 | +30 |
| `LVL-03-01` | The Wedding That Was Never Painted | 6 | 50 | +10 | 650 | 780 | N/A |
| `LVL-03-02` | The Boy Who Painted Birds | 6 | 50 | +10 | 700 | 840 | N/A |
| `LVL-03-03` | The Winter Market | 7 | 55 | +10 | 755 | 905 | N/A |
| `LVL-03-04` | The Keeper's Apprentice | 7 | 55 | +10 | 810 | 970 | N/A |
| `LVL-03-05` | The House with Two Doors | 7 | 55 | +10 | 865 | 1035 | N/A |
| `LVL-03-06` | The Colourless Remembers | 7 | 55 | +10 | 950 | 1130 | +30 |
| `LVL-04-01` | The Unpainted Sea | 7 | 55 | +10 | 1005 | 1195 | N/A |
| `LVL-04-02` | The Library of Closed Eyes | 8 | 60 | +10 | 1065 | 1265 | N/A |
| `LVL-04-03` | The Woman Who Waited | 8 | 60 | +10 | 1125 | 1335 | N/A |
| `LVL-04-04` | The Garden Beneath the Snow | 8 | 60 | +10 | 1185 | 1405 | N/A |
| `LVL-04-05` | The Door in the Wall | 8 | 60 | +10 | 1245 | 1475 | N/A |
| `LVL-04-06` | Elio, Age Seven | 9 | 65 | N/A | 1340 | 1570 | +30 |
| `LVL-X-01` | The Kettle That Sang | 5 | 45 | +10 | 1385 | 1625 | N/A |
| `LVL-X-02` | The Umbrella Tree | 6 | 50 | +10 | 1435 | 1685 | N/A |
| `LVL-X-03` | The Paper Theatre | 6 | 50 | +10 | 1485 | 1745 | N/A |
| `LVL-X-04` | The Morning After the Rain | 7 | 55 | +10 | 1540 | 1810 | N/A |

**End-of-game totals:** guaranteed from story only = **1340**; Marginalia base = **200**; all Echoes = **270**; maximum income = **1810**; sinks = **1680**; completionist surplus = **130**.

**Pacing checks**

- **No soft lock / dead end:** Chroma is never required to enter, finish or advance a painting; hints cost nothing; no resource is consumable. A player with 0 Chroma can still complete all 28 paintings and Endings A and B, and can still restore all 4 Marginalia and collect all Keepsakes for Ending C.
- **No forced grind:** there is no repeatable Chroma faucet to grind. Replaying a painting or memory world awards no Chroma after the first completion/Echo. Every sink is optional. If a player wants all 22 cosmetic purchases, exact play yields exactly enough with 130 to spare.
- **No negative balance:** purchases require `balance ≥ cost`; integer arithmetic; no overdraft.
- **All 12 Studio Restorations are affordable from guaranteed story income alone** (cost 1,140 ≤ 1,340 guaranteed) if the player does not spend on tool finishes first; tool finishes are the optional extra sink.
- **Free-player completion:** the game has no paid tier or IAP; every player is a free player and all content is completable offline with zero purchases (DEC-004).
- **Optional-spender path:** N/A — no spending exists in the product.
- **Endowed progress / visible next reward:** the Studio Wall shows the next available painting, its Chroma value and the next studio restoration; Studio Restorations panel shows the next affordable item and its visible room change.

## 4. Unlock schedule

The game has **no real-time gating**. Day 1 / Day 7 / Day 30 columns show the typical Journey (ASM-006, ASM-015) rather than locked timers; a player can finish in a weekend or spread it over weeks at the same content.

| Unlock ID | Feature / world / painting | Unlock condition | Exact cost | What the player sees before unlock | Psych purpose | Typical Day |
|---|---|---|---|---|---|---|
| U-01 | Studio Hub, Restoration Easel, Studio Wall, Colour Laboratory (basic 6 pigments), Journal | Start New Story | Free | Opening narration and note on the easel | Immediate competence and curiosity | Day 1 (0 min) |
| U-02 | Palette Knife (scrape overpaint) | Reach LVL-01-02 | Free | Preview card names the new tool | Mastery ramp | Day 1 (≈8 min) |
| U-03 | Linen Needle with Linen/Cross weave | Reach LVL-01-03 | Free | Tool tray locked slot until preview | Mastery ramp | Day 1 (≈18 min) |
| U-04 | Herringbone weave; Violet hue; LVL-01-04 | Reach LVL-01-04 | Free | Locked node shows prerequisite | Mastery; combination | Day 1 (≈28 min) |
| U-05 | Bleed clues; LVL-01-05 | Reach LVL-01-05 | Free | Clue card shows lock caption | Insight | Day 1–2 (≈40 min) |
| U-06 | Tone Bench (Pale/Deep); Chapter 2; LVL-02-01 | Complete LVL-01-06 | Free | Chapter 1 closing beat and tone bench glow | Anticipation and new mastery | Day 2–3 (≈55 min) |
| U-07 | Marginalia LVL-X-01 The Kettle That Sang | Complete LVL-01-06 | Free | New optional node on Studio Wall | Relaxed consolidation; Ending C requirement | Day 2–3 |
| U-08 | UP-01..03 studio restorations become purchasable | LVL-01-01 / 01-02 / 01-03 respectively | 40 / 50 / 60 Chroma | Dimmed furniture with label and cost | Ownership; goal gradient | Day 1–3 |
| U-09 | UP-04..06 studio restorations | LVL-01-06 / 02-01 / 02-02 | 70 / 80 / 90 Chroma | Dimmed Colour Lab/drying rack/skylight | Ownership | Day 3–5 |
| U-10 | Double-Wash Bench; Chapter 3; LVL-03-01 | Complete LVL-02-06 | Free | Chapter 2 closing beat and bench reveal | Mastery; story escalation | Day 5–9 (≈2.8 h) |
| U-11 | Marginalia LVL-X-02 The Umbrella Tree | Complete LVL-02-06 | Free | New optional node on Studio Wall | Relaxed consolidation | Day 5–9 |
| U-12 | UP-07..09 studio restorations | LVL-02-06 / 03-01 / 03-02 | 100 / 110 / 120 Chroma | Family shelf, Keeper's cabinet, piano | Ownership; audio layer reward | Day 7–12 |
| U-13 | Rift Lens; Chapter 4; LVL-04-01 | Complete LVL-03-06 | Free | Chapter 3 closing beat and Rift Lens | Mastery; determination | Day 10–18 (≈4.8 h) |
| U-14 | Marginalia LVL-X-03 The Paper Theatre | Complete LVL-03-06 | Free | New optional node on Studio Wall | Relaxed consolidation | Day 10–18 |
| U-15 | UP-10..11 studio restorations | LVL-03-03 / 04-01 | 130 / 140 Chroma | Reading lamp nook, memory map | Ownership | Day 12–20 |
| U-16 | LVL-04-06 Elio, Age Seven and the final choice | Complete LVL-04-05 | Free | Locked final node with 'After The Door in the Wall' | Anticipation and closure | Day 14–21 (≈6.5 h) |
| U-17 | UP-12 Inner Atelier Door; UV/Endings and credits | Complete LVL-04-05 / LVL-04-06 | 150 Chroma / Free | Dimmed inner door; ending choice card | Closure; full studio ownership | Day 14–21 |
| U-18 | Marginalia LVL-X-04 The Morning After the Rain; Ending C stamp if conditions met | Complete LVL-04-06 | Free | New optional node; Journal shows Shared Door progress | Post-story reflection; optional closure | Day 21–30 (≈7.5 h) |

### Day 1 / Day 7 / Day 30 journey

| Day | What the player likely does | What they feel | What they see | Need served | KPI to watch |
|---|---|---|---|---|---|
| Day 1 | Restores Harbor at Low Tide, The Unfinished Portrait, The Sleeping Wood; meets Nia and Mosskin; buys Clear the Front Window | Curiosity, competence, first tears of wonder | Dust clearing, first living painting, Chroma spending choices | Competence, curiosity | First-session completion of 2–3 paintings; tutorial completion; zero confusion blockers |
| Day 7 | Reaches Chapters 2–3; meets Wren; unlocks double-wash; restores 3–5 studio zones | Mastery, empathy, deepening mystery | Colour Laboratory alive, piano tune, Wren's grey apron | Mastery, relatedness | Chapter 2 completion; hint rate; optional Echo rate; session length near 25–40 min |
| Day 30 | Finishes Chapter 4, sees an ending, returns for Keepsakes/Marginalia/Ending C or Journal reading | Closure, ownership, reflection | Complete living gallery, all threads, endings seen | Closure, autonomy | Final painting completion; endings seen; Journal revisits; no negative store reviews about grind or pressure |

## 5. Studio restorations and cosmetic tool finishes

All 22 progression purchases are **optional and cosmetic/ownership-only**. None changes a rule, difficulty, reward, hint quality, seal or story access. Autonomy comes from choosing which room or tool finish to save for and in what order. This is intentional: the economy exists to make the studio visibly heal, never to sell power (and there is nothing to sell).

### Studio restorations (`UP-01..12`)

| Upgrade ID | Name | Cost (Chroma) | Prerequisite | Effect and visible world change | Gameplay trade-off | Earliest typical earn time (ASM) |
|---|---|---|---|---|---|---|
| `UP-01` | Clear the Front Window | 40 | LVL-01-01 | Dust clears from the front window; daylight and street colour enter the studio. | None — cosmetic/ownership only | ~8 min |
| `UP-02` | Sweep the Oak Floor | 50 | LVL-01-02 | Debris clears; the woven oval rug appears under the easel. | None — cosmetic/ownership only | ~18 min |
| `UP-03` | Rehang the Gallery Rail | 60 | LVL-01-03 | A brass rail and hanging wires return; restored paintings display in order on the Studio Wall. | None — cosmetic/ownership only | ~28 min |
| `UP-04` | Wash the Skylight | 70 | LVL-01-06 | A soft sunbeam and drifting dust motes cross the restoration easel. | None — cosmetic/ownership only | ~55 min |
| `UP-05` | Restore the Colour Laboratory Bench | 80 | LVL-02-01 | The mixing bench is polished; glass vials and pigment bottles gleam in their rack. | None — cosmetic/ownership only | ~65 min |
| `UP-06` | Repair the Drying Rack | 90 | LVL-02-02 | The drying rack straightens; small pots of ivy and rosemary return to the sill. | None — cosmetic/ownership only | ~78 min |
| `UP-07` | Reframe the Family Shelf | 100 | LVL-02-06 | Family frames, a chipped teacup and a bowl of buttons return to the shelf. | None — cosmetic/ownership only | ~2.8 h |
| `UP-08` | Reopen the Keeper's Cabinet | 110 | LVL-03-01 | Spools of Memory Thread appear in the cabinet, one for every restored painting. | None — cosmetic/ownership only | ~2.9 h |
| `UP-09` | Tune the Studio Piano | 120 | LVL-03-02 | The upright piano returns to tune; the Studio Morning music gains its felt-piano melody layer. | None — cosmetic/ownership only | ~3.1 h |
| `UP-10` | Relight the Reading Lamp | 130 | LVL-03-03 | A warm reading nook appears with Maren's chair and a stack of sketchbooks. | None — cosmetic/ownership only | ~3.5 h |
| `UP-11` | Restore the Memory Map | 140 | LVL-04-01 | A wall map fills with coloured threads linking every restored memory world. | None — cosmetic/ownership only | ~5.0 h |
| `UP-12` | Open the Inner Atelier Door | 150 | LVL-04-05 | Maren's inner atelier door opens; the studio glows as a complete living gallery. | None — cosmetic/ownership only | ~6.3 h |

### Cosmetic tool finishes (`TU-01..10`)

| Upgrade ID | Name | Cost (Chroma) | Prerequisite | Effect | Gameplay trade-off |
|---|---|---|---|---|---|
| `TU-01` | Brass-rim Keeper's Loupe | 30 | None | Cosmetic brass rim and soft glint on the Loupe; no rule change. | None — purely cosmetic; identical rules and outcomes |
| `TU-02` | Starglass Keeper's Loupe | 60 | None | Extra constellation sparkle when a clue card opens; no rule change. | None — purely cosmetic; identical rules and outcomes |
| `TU-03` | Goose-down Soft Fan | 30 | None | Softer dust plume VFX; no rule change. | None — purely cosmetic; identical rules and outcomes |
| `TU-04` | Silk-bristle Soft Fan | 60 | None | Decorative handle and warm highlight trail; no rule change. | None — purely cosmetic; identical rules and outcomes |
| `TU-05` | Silver-eye Linen Needle | 40 | None | Silver needle glint and soft pluck; no rule change. | None — purely cosmetic; identical rules and outcomes |
| `TU-06` | Ivory-handle Linen Needle | 70 | None | Ivory handle skin; no rule change. | None — purely cosmetic; identical rules and outcomes |
| `TU-07` | Wide-blade Palette Knife | 40 | None | Decorative wider glint, identical scrape area; no rule change. | None — purely cosmetic; identical rules and outcomes |
| `TU-08` | Damascus Palette Knife | 70 | None | Engraved blade skin; no rule change. | None — purely cosmetic; identical rules and outcomes |
| `TU-09` | Marble Colour Mixer | 50 | None | Marble palette bowl skin; no rule change. | None — purely cosmetic; identical rules and outcomes |
| `TU-10` | Gilded Colour Stirrer | 90 | None | Gold stirrer VFX in the mixing well; no rule change. | None — purely cosmetic; identical rules and outcomes |

## 6. Anti-exploit and integrity

| Area | Rule |
|---|---|
| Clock manipulation | N/A — no timers, streaks, daily rewards, offline earnings or time-based offers exist. Changing the system clock affects nothing. |
| Double-reward prevention | Every Chroma, Echo and chapter bonus is keyed by stable ID in `save.awarded_chroma_ids` (for example `paint.LVL-01-01.base`, `echo.LVL-01-01`, `chapter.01.bonus`) and granted only if the key is absent. Claims are written in the same atomic save transaction as the state change. |
| Idempotent claims | Re-entering a memory world, replaying a story beat or claiming the Memory Focus again never re-awards Chroma, Keepsake or seals. |
| Interrupted claim / app killed | A painting's completion, Chroma award and thread are committed together at Memory Focus claim; if the process dies before commit, the world restores at the pre-claim entrance and the claim can be repeated once. After commit, repeating is idempotent. |
| Negative balance / overflow | Purchase checks `balance ≥ cost`; `balance` is clamped to `[0, 9999]` on load and after every mutation; awards clamp to cap and never wrap. |
| Save tamper | Save is local single-player; out-of-range values fail schema validation and clamp to valid ranges (Chroma 0..9999, owned IDs must exist, costs re-derived from data, not trusted from save). Tampering cannot affect other players; no anti-cheat or server is required. |
| Dominant strategy / inflation | No repeatable faucet; no market; fixed sinks; max income 1,810 vs sinks 1,680. Replaying gives 0 Chroma. Studio restorations do not multiply income. |
| Purchase / refund | N/A — no IAP or real-money purchases inside the game. |
| Offline | Fully local; no network dependency, no server claim, no cloud restore. Reinstall starts a new local save unless the player backed it up manually (no cloud save in scope). |

## 7. Simulator results (10,000 sessions per cohort)

`tools/simulate_economy.py` (seed 20261230, standard library only) simulates the design ledger across 10,000 full runs per cohort. Cohorts: **Story-Focused** (completes 24 story paintings, 40% Echo discovery, no Marginalia), **Explorer** (story + 4 Marginalia, 75% Echo discovery), **Completionist** (everything, 100% Echo discovery). All cohorts attempt every available purchase in listed order whenever affordable. Pass criteria: 0 blocked story runs, 0 negative balances, 0 soft locks, all 24 story paintings complete in every run. Result: **PASS**.

| Cohort | Runs | Story complete | Blocked story runs | Negative-balance events | Minimum balance ever | Avg earned | Avg spent | Avg restorations owned (of 12) | Avg tool finishes owned (of 10) | Final balance mean / median / p10–p90 | All 22 cosmetic purchases possible |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Story-Focused | 10000 | 10000 | 0 | 0 | 0 | 1432.03 | 1391.62 | 10.06 | 9.92 | 40.41 / 40.0 / 10–70 | 0 of 10000 |
| Explorer | 10000 | 10000 | 0 | 0 | 0 | 1742.32 | 1679.68 | 12.0 | 10.0 | 62.64 / 60.0 / 30–90 | 9977 of 10000 |
| Completionist | 10000 | 10000 | 0 | 0 | 0 | 1810 | 1680 | 12 | 10 | 130 / 130.0 / 130–130 | 10000 of 10000 |

**Interpretation:** every run in every cohort completes all 24 story paintings with no negative balance. A Completionist who finds every Echo and restores all Marginalia can buy all 22 cosmetic items with exactly 130 Chroma left. An Explorer who finds ~75% of Echoes can buy everything in 99.77% of runs (the rest are short by a few Chroma, with no content locked). A Story-Focused player who skips Marginalia and most Echoes still buys ~10 of 12 studio restorations and ~10 tool finishes by the end; if they prioritize restorations, all 12 are affordable from guaranteed story income. Because every sink is optional, none of these outcomes blocks completion or an ending. **Limits:** this is a host-side ledger simulation, not player-behaviour evidence; actual Echo discovery and purchase choices must be measured in the vertical-slice playtest and, if telemetry is ever added, only with consent.

## 8. Psych rationale

| Progression mechanic | Need served | Principle | Evidence strength | Design guard |
|---|---|---|---|---|
| Chroma earned only by restoring | Competence and ownership | Self-determination; ownership | Research (self-determination) / Heuristic (ownership) | No payment, no randomness, no repeatable farm, no reward for spending |
| Visible studio restorations | Ownership and autonomy | Ownership; goal gradient | Heuristic / Limited | All optional, no mechanical power, no nagging, no fake scarcity |
| Optional Echoes and Keepsakes | Curiosity and completion | Curiosity gap; optional mastery | Limited | Never required for story; honest progress notes; Ending C conditions shown plainly |
| No daily loop, no timers | Calm and autonomy | Autonomy; no pressure | Research (autonomy) | No notification, streak, FOMO or time-limited content |
| 3 endings with earned C | Autonomy and closure | Peak-end; self-determination | Limited / Heuristic | All endings warm and complete; C depends only on optional in-game exploration |

## 9. Acceptance checklist

- [x] Every currency/resource has an ID, source, sink and test.
- [x] Whole-game balance table covers all 28 paintings and all 22 purchases through launch end.
- [x] Free-player completion is verified: nothing is purchasable with real money and nothing gates story progress.
- [x] Negative balances, double claims, clock cheating (N/A) and interrupted claims are handled.
- [x] Unlock schedule shows Day 1, Day 7 and Day 30 typical journeys and exact unlock conditions.
- [x] Simulator run count: 10,000 per cohort × 3 cohorts; PASS criteria met; limits stated.
- [x] Every progression mechanic has a Psych Rationale and evidence strength.
- [x] No progression rule violates `references/ethics.md` hard rules 1–5.

**Compliance note:** This file satisfies `modules/progression-and-economy.md` at Standard depth. All prices, bonuses and balances are design data in `spec_paintings.py` and are `ASM` starting values until validated in the vertical slice; the simulator is reproducible and its result file is checked into `data/economy-sim-results.json`.
