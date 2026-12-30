# GAME-DESIGN — Art Restoration Studio: The Paintings That Remember

> *"Every painting holds a memory. Every colour hides a secret. And some memories are waiting to be painted back into existence."*

## 0. Document control

| Field | Value |
|---|---|
| Game | **Art Restoration Studio — The Paintings That Remember** |
| Genre / theme | Story-driven art-restoration mystery adventure / memories, imagination, family secrets, forgotten history |
| Repository | `https://github.com/WaterWheelSite/art-restoration-studio` (public, created 2026-12-30; DEC-002/DEC-003) |
| Output root | `C:\Work\Game-dev\art-restoration-studio\.docs\gameplan\` (absolute; workspace-root `.docs/gameplan/` belongs to Laser Escape and was left untouched — DEC-002) |
| Preset / mode | **Standard** (ASM-001; default rule; OQ-001) · **one-go**: Checkpoints 1–3 completed with no `"continue"` waits |
| Authoring | AI design assistant, per the user's one-go / no-approval instruction, 2026-12-30 |
| Source | User brief "Art Restoration Studio — The Paintings That Remember" (FACT-USER, 2026-12-30); no other source material supplied |
| Status | Gates 1–3 and 5 complete at **design level**; Gate 4 **`HOLD — awaiting prototype test results`**; Gate 6 **`HOLD — verification pending`**; no Unity project, build, runtime test, playtest or legal sign-off exists |
| Master-document rule | This file is the complete single master document for all work finished so far; each section names its owning file. Registers are the source for counts; if this summary and a register disagree, the register wins and this file is rebuilt. |

## 1. Executive summary

**Art Restoration Studio — The Paintings That Remember** is a story-driven **2.5D art-restoration mystery adventure**. **Elio Vell**, a 19-year-old apprentice painter, inherits his grandmother **Maren Vell's** abandoned atelier on Lamplight Lane in Brackenby. Among the dust, damaged canvases and unfinished artwork he finds a note — *"Start with the sea."* When he cleans, mends and repaints the first painting, *Harbor at Low Tide*, its tide begins to move, a child waves from the quay, and Elio steps through the frame into a coastal memory frozen inside the canvas.

The core loop is tactile and readable: **clean grime → mend tears with the matching weave → scrape overpaint → read the Memory Echo clue → mix memory pigments at the Colour Laboratory → paint the bay**. Seven memory hues — Tide, Sun, Rose, Leaf, Violet, Dusk and Hearth — each come from a fixed two-vial recipe of six base pigments; from Chapter 2, **Pale** and **Deep** tones add a third vial; from Chapter 3, **double-wash** bays need an undercoat then a glaze; from Chapter 4, **rift chains** must be restored upstream-to-downstream or downstream colour fades softly and repaints from a cached recipe in one press. **There is no fail state, timer, life or move limit; hints, Undo and Reset Bay are free and unlimited.**

When a painting is whole it **awakens**; Elio enters a walkable side-scrolling memory diorama, restores two Memory Anchors (Mend and Colour), optionally inspects an Echo Anchor (+10 Chroma; 4 of them are Keepsake Threads), claims the **Memory Thread** at the Memory Focus, and witnesses a skippable two-line story beat.

Across **24 story paintings in 4 chapters** plus **4 optional Marginalia**, Elio discovers that Maren was **The Keeper of Memories**, who preserved the town's painful, precious or important memories inside paintings. Her former apprentice **Wren** asked Maren to erase their grief; when Maren refused, Wren's refused grief became **The Colourless**, a soft grey erasure that now consumes the gallery. Behind the studio wall waits the hidden canvas **Elio, Age Seven**: Maren did not disappear — she painted herself into the lock of the final family memory to keep the Colourless from taking it. Elio restores that last painting, learns the truth, and chooses one of **three complete endings**: **Bring Maren Home**, **Keep the Door Painted**, or the earned **Paint a Shared Door** (requires all 4 Keepsake Threads and all 4 Marginalia).

The package is a **premium, offline, single-player PC/Steam game** (Steam Deck Verified target) with **no ads, IAP, live ops, daily loops, notifications, telemetry, cloud save or external links**. It is a complete Standard game-design and implementation-plan package with **293 generated asset prompts + 100 source-only rows (0 missing)**, **107 test cases**, **40 requirements**, **24 screens**, **689 traceability rows**, and honest HOLD status for everything that needs a real Unity build, playtest or legal sign-off.

## 2. Game Profile

*Owner: `profile.md` (+ `data/paintings.json` meta).*

- **Player fantasy:** You are Elio, the apprentice who inherits your grandmother's abandoned atelier and discovers that the damaged paintings are living memories — and that your hands can paint them back into existence.
- **Player promise:** *"Every painting holds a memory. Every colour hides a secret. And some memories are waiting to be painted back into existence."* Restore damaged canvases with pigments, brushes, mended linen and artistic care, step into the memory worlds inside them, and uncover what your grandmother sacrificed to protect.
- **Core action:** In a side-scrolling 2.5D studio, **clean** grime with the Soft Fan, **mend** torn canvas with the Linen Needle, **scrape** overpaint with the Palette Knife, **mix** two- or three-vial pigments at the Colour Laboratory and **paint** missing bays; when the painting awakens, **step into** its memory-world diorama, restore its anchors, claim its Memory Thread and read its story beat.
- **Core rule:** Every bay has layers — grime, optional tear (Linen/Cross/Herringbone weave), optional overpaint strokes, and a pigment target of one of 7 hues × 3 tones (Pure/Pale/Deep), optionally double-wash (undercoat then glaze), optionally in a rift chain (upstream before downstream). A bay is Restored only when every required layer matches; a painting is Awakened when every bay is Restored. Wrong actions never consume resources or fail the player.
- **Core loop:** Choose a painting on the Studio Wall → diagnose/clean bays → stabilise tears and overpaint → read Memory Echo clue → mix hue and tone → paint → bay restored → painting awakens → enter memory world → restore 2 anchors, optional Echo, claim Memory Thread → 2-line story beat → Restored summary with Chroma and seals → Studio Hub → next painting or clean stop.
- **Win / fail / stopping:** Win = restore all bays, claim the Thread, restore all 24 story paintings and choose an ending. Fail = **none** (ASM-007, DEC-009). Every painting stops at `SCR-COMPLETE-01` with autosave; Studio Hub and Journal are also clean stops.
- **Session:** 25–40 min = 2–3 paintings plus hub/Journal visit; story 6–8 h, completionist 8–10 h (ASM-006).
- **Player Needs Profile:** primary **explorer** + **creator/builder**; secondary **relaxer**, **narrative-immersed**, **collector**. Top needs: competence/insight, curiosity/discovery, autonomy/ownership. Intentionally not targeted: competition, leaderboards, urgency/FOMO, streaks, notifications, spending-driven status, gambling-style rewards.
- **Experience Hypothesis (falsifiable):** *"For curious, cozy-mystery players aged 10+ who enjoy making things with their hands and stories about family and memory, Art Restoration Studio — The Paintings That Remember delivers the fantasy of an apprentice restorer whose pigments and brushes bring damaged paintings — and the memories inside them — back to life, through a layer-based restoration loop (clean, mend, scrape, mix a hue and tone, paint a bay, then step into the restored memory world), and it succeeds if, in a moderated 5-player prototype playtest, at least 4 of 5 understand the goal of the first two prototype paintings unaided, at least 4 of 5 can explain unprompted that a hue is made from two base pigments and a tone adds a third vial, at least 4 of 5 want to restore another painting, median enjoyment is at least 4/5, median perceived fairness is at least 4/5, and there are zero crashes or P0 blockers."*
- **Classification axes (separate):** story-driven art-restoration mystery adventure · level session grouped by chapter · 4 chapters × 6 story paintings + 4 Marginalia · **2.5D hybrid** (3D characters/hero props on X–Y plane + 4 painted 2D parallax layers + 2D soft-depth UI) · side-view perspective camera · painterly handcrafted storybook · move/interact/hold-drag/select/mix/paint/choose · character-led linear mystery with one final three-way choice and three endings · layered complexity · Windows 10/11 PC via Steam + Steam Deck Verified target · keyboard/mouse + XInput gamepad · premium one-time purchase · small team (6–7 people, 10–12 months) · audience 10+ · Standard preset.
- **One thing that must be fun:** the tactile restoration "aha" — cleaning a grey bay, reading its clue, mixing the right pigments, watching colour bloom into the canvas, then stepping through the finished painting into a living memory.
- **Largest design risk:** restoration becomes a chore or an opaque colour quiz (RSK-001/RSK-002) → Gate 4 tests repetition comfort, comprehension and "want another painting"; one new idea per tutorial painting, memory worlds break pacing, auto-assist, cut list protects schedule.
- **Largest technical risk:** hybrid 2.5D (3D characters/props against painted backdrops) looking cohesive and hitting 60 FPS target / 30 floor on Steam Deck with mask painting (RSK-003/RSK-004) → fixed light, concept-sheet pipeline, CPU masks, streaming, early real-hardware profiling, fallback OQ-011.
- **Smallest prototype:** Unity 6 greybox of `LVL-01-01` (clean, two-vial mix, mend, paint, memory diorama with anchors/Echo/Thread), `LVL-01-02` (overpaint scrape + clue), and compressed `LVL-02-01` (Pale/Deep tone); 12 `TEMP-ASSET` placeholders; real rules, hints, undo, save, input parity; 5-player Gate 4 test (`test-notes.md` §4–§5). **Current outcome: `HOLD — awaiting prototype test results` (`OQ-009`).**

## 3. Module Activation

*Owner: `module-activation.md`.*

- **Active (18):** Game understanding/profile, Mechanics, UI/screens, Player experience, Prototype/validation, Reuse audit, Technical architecture, Art/asset pipeline, QA/playtesting, Accessibility/localization, Ethics, Game feel/reward, Level/content, Narrative/world, Progression/economy, Animation/audio, Release/legal, Asset prompts.
- **NOT APPLICABLE (5):**
  - **Simulation** — no continuous/agent/resource simulation; deterministic restoration/pigment rules are state-machine rules in `mechanics.md`.
  - **AI/procedural** — all 28 paintings, clues, dioramas and 61 beats are handcrafted; no player-facing generation/adaptation.
  - **Monetization/live ops** — premium one-time purchase; no ads, IAP, subscription, events or live ops (DEC-004).
  - **Retention** — offline story with clean stops; no daily, streak, event, welcome-back or notification loop (DEC-004).
  - **Analytics/privacy** — offline, zero telemetry/analytics/account; no consent UI; data inventory/privacy outline live in `release-legal.md` §6.2.
- **BLOCKED (0).** Multiplayer/network was not requested and is not designed; the skill has no network module, so it would be BLOCKED if requested.

## 4. Reuse Audit (Gate 2)

*Owner: `reuse-register.csv` (24 candidates).* Evidence inspected 2026-12-30: local workspace (other game repos, `.docs/gameplan/` root, no Unity project for this game), sibling `music-workshop/tools` and `jewelry-master/tools`, and GitHub org repos `WaterWheelSite/unity-publishing-pipeline` (top-level `pubpipe`, `profiles`, `unity`, `tests`; README build-once/publish-everywhere, proven targets include Linux desktop, not Windows/Steam/Deck) and `WaterWheelSite/game-dev-unity-skills` (handbook/requirements/standards reference, not a shipped library).

| Decision | Count | Items |
|---|---|---|
| `REUSE` | 7 | Unity 6000.3.30f1 LTS, URP, UGUI/TextMeshPro, Unity Test Framework, Fraunces, Atkinson Hyperlegible (plus engine audio as part of AudioManager NEW) |
| `CONFIGURE` | 4 | unity-publishing-pipeline (Windows/desktop artifact lane only), game-dev-unity-skills (reference baseline), Unity Input System, Unity Localization |
| `COMPOSE` | 0 | No shared component stack exists to compose |
| `EXTEND` | 0 | No shared component to extend |
| `NEW` | 13 | Save service, RestorationRules, PigmentLab, CanvasMaskPainter, HintService, EconomyService, UIManager, MemoryWorldController, AudioManager, CharacterRigController, ParallaxBackdropController, ContentTool/BuildValidator, art/audio asset library, host validators (sibling tools are game-specific) |
| `REBUILD` | 0 | Nothing to rebuild |

No runtime component is claimed to exist without project evidence. Gate 2 passes at design level; Unity integration and pipeline lane checks are HOLD until M1.

## 5. Mechanics and Interaction

*Owner: `mechanics.md`.*

- **Core loop layers:** Micro (0.1–3 s tool feedback) → Bay (20–90 s) → Painting (8–18 min) → Session (25–40 min) → Chapter (2–3 h) → Whole game (8–10 h); **Daily = N/A** — no daily loop.
- **Entry and stopping:** `SCR-STUDIO-01` hub with Studio Wall, Easel, Colour Laboratory, Journal, Restorations board; every painting ends at `SCR-COMPLETE-01` (Chroma count, seals, thread, next preview, Return to Studio primary); Pause → Return saves.
- **Controls:** 18 intents `CTRL-01..18` mapped to keyboard/mouse + XInput gamepad; remappable; 300 ms screen-change debounce; 150 ms tool debounce; drag threshold 12 px; snap 28 px; tool radius 36–48 px; hold-to-fill 600 ms; 48 px minimum targets; full hold-free mode.
- **Pigment grammar:** 6 base pigments (`PIG-01..06`) → 7 hues (`HUE-01..07`) by fixed two-vial recipe (Tide = Ultramarine + Bone White; Sun = Ochre + Bone White; Rose = Carmine + Bone White; Leaf = Ultramarine + Ochre; Violet = Ultramarine + Carmine; Dusk = Ultramarine + Lamp Black; Hearth = Umber + Bone White). Tones (`TONE-01..03`): Pure none, Pale adds a third Bone White vial, Deep adds a third Lamp Black vial; duplicate vial legal only as third modifier. Wrong multiset = Clouded, auto-rinse, no cost.
- **Layer rules:** grime → Soft Fan; tear → Linen Needle with matching weave (`WEAVE-01` Linen, `WEAVE-02` Cross, `WEAVE-03` Herringbone); overpaint 1–2 strokes → Palette Knife; paint/glaze → Round Brush; double-wash undercoat before glaze; rift groups ordered 1..n with soft Faded state and cached one-press repaint.
- **State model:** bay `Sealed → Cleaned → Stable → UndercoatPainted → Painted → Restored ↔ Faded`; painting `Locked → Available → Unrestored → Awakened → MemoryWorldActive → Completed`; whole game flow through 24 screens.
- **Seals (cosmetic only):** Restored always; Attuned if Echo claimed; Unaided if 0 Hint-button presses (Gentle Guidance, hold-free and auto-assist do not remove it — DEC-012). Chroma never reduced by hints.
- **Tutorial & onboarding:** 12-step LVL-01-01 sequence T1–T12; first 10 content units each teach one idea; skip anytime; replay from Pause/Settings; returning player skip.
- **Hints/assist:** free unlimited 3 tiers from authoritative data; auto-assist card once per bay/visit after 3 wrong actions (Show Nudge counts as Hint) and automatic Tier-2-style recipe caption after 5 wrong actions (does not hide Unaided); never nags, never sells.
- **Failure/recovery:** no lose screen; rejection table with soft sound, plain caption, no resource loss; undo 20 actions; reset bay free; rift faded repaint one press; save error recovery popup.
- **13 mechanics `MECH-001..013`:** diagnose/clean; mend; scrape; mix hues; tone modifiers; paint bay; double-wash; rift ordering; awaken/enter; anchors/Echo/Thread; hints/undo/assist; Chroma/studio restorations; final memory/choice. Each has mastery arc, Psych Rationale and UX risk.
- **Physics/determinism:** N/A — no rigidbodies; deterministic boolean layer predicates and multiset checks; seeded VFX only.

## 6. Reward Map and Game Feel

*Owner: `reward-map.md`; general ladder/pitch rules in `references/game-feel-and-reward.md`.*

- **Colour combo (`COL-01..06`):** Touch (amber `#D99B3D`, D5) → Blend (sun `#E3A72F`, E5) → Snap (coral `#D7614C`, F#5) → Bay Restored (rose `#C7506A`, A5→B5→D6) → Painting Awakens (prism, full F-major chord, FOV 28→25° over 1600 ms) → Memory World/Ending (prism thread/door, B♭ major swell). Brightest colours never rest in idle UI; every step has glyph/caption/pitch backup and reduced-motion static replacement; max 3 px shake; no full-screen white flash; ≤3 flashes/s.
- **24 reward rows `DM-001..024`:** clean tick; mend snap; overpaint reveal; vial; mix swirl/success; Clouded comfort; paint fill; first-try flourish; bay restored; restoration chain; rift lock; painting awakens; step into painting; anchor; Echo; Memory Thread; summary/seals; chapter milestone; studio purchase; final memory; ending/credits; hint; mismatch comfort.
- **Quiet dips:** 150–300 ms before Awakening (DM-013) and Final Memory (DM-021); never before rejection/hint. No intensity 4–6 peaks stacked back-to-back; Awakening and Thread ≥60 s apart; chapter peaks separated by a full painting.
- **Reward policy:** skill/discovery only; no payment or chance; previews match delivery; no manufactured near-miss percentages (only factual “Bay 2 of 5 restored”).

## 7. Level and Content Design

*Owner: `levels.md`; canonical data `data/paintings.json`.*

- **Structure:** 4 chapters × 6 story paintings = 24 (`LVL-01-01..LVL-04-06`) + 4 optional Marginalia (`LVL-X-01..04`) = **28 paintings**, **56 painted states**, **172 bays** (148 story + 24 Marginalia), **8 fully specified samples** with canonical site lists (Standard requires 5–10). Remaining 20 have complete high-level specs; full bay data is production authoring and the build validator rejects unauthored content.
- **Chapters:** 1 *The Dust and the Door* (clean, mend, two-pigment, memory worlds); 2 *The Colour Laboratory* (Pale/Deep tones, bleed clues, grey handprint); 3 *The Keeper's Hand* (double-wash, hidden layers, Wren, hidden alcove); 4 *The Colourless* (rift chains, all mechanics, final memory, three endings).
- **Sample paintings (8):** `LVL-01-01` Harbor at Low Tide (Tutorial, 3 bays); `LVL-01-02` The Unfinished Portrait (Tutorial+, 4); `LVL-01-04` The City That Went Quiet (Medium, 5, KT-01); `LVL-02-01` Orchard in First Frost (Tutorial+ tone, 5); `LVL-02-06` The Colourless at the Window (Story/Hard, 6); `LVL-03-01` The Wedding That Was Never Painted (Tutorial+ double-wash, 6); `LVL-03-04` The Keeper's Apprentice (Hard, 7, KT-03); `LVL-04-06` Elio, Age Seven (Finale/Expert, 9, 3 rift chains, 5 double-washes). **Host canonical replay: 8/8 PASS.**
- **Difficulty curve:** sawtooth ramp of ~3 paintings then relief painting or Marginalia; target first-try bay success 95% tutorial → 85% early → 70–75% mid → 58–65% hard → 50% finale (ASM); no fail state; times 8–28 min per painting (ASM).
- **Content types:** Tutorial (1), Tutorial+ (4), Standard (12), Hard (3), Story chapter finale (4, LVL-04-06 also Finale), Bonus/Relax Marginalia (4). No daily, endless, challenge or timed types.
- **Data schema v1:** `id`, `chapter`, `asset_id`, `title`, `type`, `tier`, `bays`, `hues`, `tones`, `techniques`, `new`, `echo`, `keepsake`, `est_min`, `chroma_base`, `canonical_sites` (for samples), `diorama`, `story beats` binding; validator checks counts, enums, recipes, tone availability, rift order, clue length, sample replay.
- **Pipeline:** author ScriptableObjects + export schema v1 JSON → host/Unity validators → canonical replay → human play check (within ±25% time; teach once) → art/text binding → versioned manifest and rollback. Production rate 2–3 paintings/week (ASM-027).
- **Post-launch content:** N/A — no live ops/events/paid DLC (DEC-004); free patches only via DEC and full regression.

## 8. Narrative and World

*Owner: `narrative.md`.*

- **Premise & rules:** Maren's paintings hold preserved memory worlds sealed with a Keeper's Knot; damage to a painting is damage to the memory; the Colourless only removes; Maren painted herself into the final family memory as its lock; Elio can enter restored memories and help them hold together but cannot change what happened.
- **Cast (5):** Elio Vell (apprentice, wants to understand and belong; flaw: thinks love means keeping everything; changes by learning memories are tended/shared); Maren Vell (Keeper/grandmother; carried everyone's grief alone; learns to trust and share); Wren (former apprentice; refused grief became the Colourless; guarded, exhausted, quietly kind; learns grief can be given a place to rest); Nia (harbor memory child; keeps promises; bright and literal); Mosskin (forest guardian; shy, polite, protective; learns to trust Elio). Memory figures: Odile, the Dancer, the Cartographer, the townsfolk.
- **Arc (6 beats):** `ARC-01` Hook → `ARC-02` Rising action → `ARC-03` Midpoint twist (Wren/Colourless, Elio's childhood painting) → `ARC-04` Complication (rift chains, Wren's plea, Maren's apology) → `ARC-05` Climax (*Elio, Age Seven*, the lock revealed, final choice) → `ARC-06` Resolution (3 endings + epilogue).
- **61 story beats `STB-001..061`:** all exact text in `narrative.md` §4, max 2 short lines, all skippable, all keyed (`story.stb_NNN.line_1/2`), replayable in Journal; 27 optional Echo notes in `data/paintings.json`; 4 Keepsake reflection beats `STB-058..061`.
- **Mystery boxes (4):** why Maren disappeared/what the Colourless is; what the Colourless is/whose handprint; who the apprentice is/what is behind the second door; what last memory Maren protects/can Elio bring her back. Each planted, recalled and answered.
- **Endings:** `END-A` Bring Maren Home (always); `END-B` Keep the Door Painted (always); `END-C` Paint a Shared Door (all 4 Keepsakes `KT-01..04` + all 4 Marginalia complete). All complete and warm; C is never called the “true” ending; after an ending the player may continue collecting for C (`ASM-030`).
- **World change:** studio layers/overlays heal through 12 restorations; gallery fills with restored canvases; each painting adds animated living detail; Chapter transitions add studio zones, ambient light, music layer (UP-09 adds MUS-001-B), hidden alcove/door.

## 9. Progression and Economy

*Owner: `economy.md`; simulator `tools/simulate_economy.py`; results `data/economy-sim-results.json`.*

- **Currencies/resources:** `CUR-01` Chroma (soft currency, start 0, cap 9,999; not money, no purchase); `ITEM-01` Memory Thread (28, permanent); `ITEM-02` Keepsake Thread (4, permanent).
- **Chroma sources:** first-time painting completion `20 + 5 × bays`; first-time optional Echo +10; chapter completion +30. Story base 1,220 + chapter bonuses 120 = **1,340 guaranteed**; Marginalia base **200**; 27 Echoes ×10 = **270**; **max income 1,810**. Replays pay 0. No repeatable faucet.
- **Sinks:** 12 Studio Restorations `UP-01..12` total **1,140** (40..150) and 10 cosmetic Tool Finishes `TU-01..10` total **540** (30..90) = **1,680**; completionist surplus **130**. All 22 sinks are cosmetic/ownership-only; no rule, difficulty, hint, seal or story access changes.
- **Free completion proof:** no real-money SKU exists; Chroma never gates content; 0 Chroma still completes all 28 paintings and Endings A/B/C (C requires Keepsakes/Marginalia, not Chroma). All 12 restorations are affordable from guaranteed story income if prioritised.
- **Simulator:** 10,000 runs × 3 cohorts, seed 20261230 — **PASS**: 0 blocked story, 0 negative balances. Story-Focused (no Marginalia, 40% Echoes): avg earned 1,432 / spent 1,392 / final mean 40.4, 10.06 restorations, 9.92 tool finishes. Explorer (Marginalia, 75% Echoes): 1,742.3 / 1,679.7 / mean 62.6, all 22 purchases possible in 9,977/10,000. Completionist (100%): 1,810 / 1,680 / final 130, all purchases 10,000/10,000. Limits: host ledger simulation, not player-behaviour evidence.
- **Unlock schedule:** U-01..U-18; no real-time gating; Day 1 = Chapter 1, Day 7 = Chapters 2–3, Day 30 = finale/endings/Ending C (ASM-015).
- **Anti-exploit:** idempotent award keys (`paint.<id>.base`, `echo.<id>`, `chapter.NN.bonus`), atomic claim with state, clamps 0..9,999, data-derived costs, no clock-timed mechanics, no repeatable farm, no IAP/refund path.

## 10. UI, Screens and Design System

*Owner: `screens-and-ui.md`.*

- **24 screens:** `SCR-SPLASH-01`, `SCR-MENU-01`, `SCR-STUDIO-01`, `SCR-WALL-01`, `SCR-PREVIEW-01`, `SCR-RESTORE-01`, `SCR-MIX-01`, `SCR-CLUE-01`, `SCR-HINT-01`, `SCR-PAUSE-01`, `SCR-SETTINGS-01`, `SCR-JOURNAL-01`, `SCR-THREAD-01`, `SCR-TRAVEL-01`, `SCR-WORLD-01`, `SCR-ANCHOR-01`, `SCR-COMPLETE-01`, `SCR-STORY-01`, `SCR-CHOICE-01`, `SCR-ENDING-01`, `SCR-CREDITS-01`, `SCR-CONFIRM-01`, `SCR-ERROR-01`, `SCR-LOAD-01`.
- **N/A screens:** ads, IAP/purchase/restore, consent/privacy (no data), rate prompt, daily reward/puzzle, parent gate, notifications, shop, battle pass, language selector (English read-only in Settings).
- **Flow:** Splash → Menu → Studio → Wall → Preview → Restoration (↔ Mix/Clue/Hint) → Travel → Memory World (↔ Anchor/Story) → Complete → Studio; final → Choice → Ending → Credits → Menu. Back closes top overlay then parent; gameplay Back opens Pause; 300 ms debounce; focus loss pauses/mutes safely.
- **Design tokens:** 1920×1080 reference, 16:9/16:10/21:9, 8 px spacing grid, 64/48 px safe margins, 48 px targets. Primary ink `#1C2430`, teal `#2C7A78`/`#1F5B5A`, amber `#D99B3D` (pressed `#B77B28`, label `#10151C`), backgrounds `#16202B`/`#243545`, parchment `#F3E7D3`, surface `#F7EEDF`/`#FFF8EC`, text `#1E2733`/`#4F5D6C`, success `#2F6B3A`, warning `#7A4E0F`, error `#A63A4E`, disabled `#D8CDBD`/`#4F5359`, focus `#2F7FD1`. Memory hues: Tide `#2670A3`, Sun `#E3A72F`, Rose `#B63F5C`, Leaf `#5E9B52`, Violet `#7656A6`, Dusk `#3A4668`, Hearth `#8F603E`.
- **Contrast:** 27 pairs measured, **27 PASS / 0 FAIL**; lowest text 4.65:1 (cream symbol on Tide), lowest UI 3.59:1 (focus ring on surface).
- **Typography:** Fraunces 600–700 (OFL, fallback Georgia) for display 72/84, heading 44/54, chapter 36/46; Atkinson Hyperlegible 400/700 (OFL, fallback Verdana/Arial) for body 28/38, caption 22/30, button 28/36, numbers 36/44; text scale 100/125/150%; no baked text except logo `AST-UI-024`.
- **Components & depth:** 18 component families with all states; 2.5D soft-depth parchment UI — top-left 45° light, #FFF9EE highlight, #B9A68D shade, 6/8/10 px bevels, 3 px ink outline (4 px popups/seals), elevation 0–3, pressed button moves down 6 px in 70 ms, release 180 ms spring, 4 px focus ring, reduced-motion static variants.
- **Unity UI plan:** UIRoot Screen Space Overlay CanvasScaler 1920×1080, SafeAreaRoot, HUD (50)/Panel (60)/Popup (80)/Pause (90)/Overlay (100); additive scenes Restoration and MemoryWorld; pooled popups; addressables per chapter; 5-resolution layout matrix + 150% text + 35% pseudo-localization.

## 11. Art Direction and Asset Pipeline

*Owner: `art-assets.md`; register `data/asset-register.csv`; prompts `asset-engine.md`.*

- **Direction:** tactile, luminous, painterly, handcrafted, wistful storybook. Warm parchment/ink/teal UI; five worlds — Vell Atelier (hub), Harbor Quay, Glasshouse Garden, Keeper's Studio Memory, Last Kitchen by the Sea — each with a distinct palette, motifs and four painted layers. Fixed top-left 45° light in all 2D art; 3D characters/props use warm key + cool teal rim + soft blob contact shadows.
- **Hybrid 2.5D representation:** 5 stylised 3D characters (Elio 28k tris/46 bones; Maren 30k/48; Wren 26k/44; Nia 22k/38; Mosskin 24k/34; LOD0/1/2 ≈ 100/50/25%) and hero props (`AST-MESH-001..011`) on the Z=0 plane; 4-layer painted backdrops per world (far/mid/near/foreground parallax 0.15/0.40/0.80/1.20); 2D soft-depth UI. Camera perspective 28° FOV, 12 m from play plane, gentle horizontal follow max 2.5 m/s.
- **2D soft-depth look:** 3–4 layer sprites (shadow, body gradient, highlight, optional rim), bevels 6–10 px, outline 3–4 px, soft shadows elevation 0–3, paper/linen/wood/brass material cues, pressed travel 6 px, no flat unshaded final rectangles, no colour-only signal.
- **Asset inventory (base AST 152 → 200 visual outputs):** 28 paintings → 56 damaged/restored PNGs (2048×1152); 32 environment layers/overlays; 10 character visuals (5 concept sheets + 5 portraits); 27 gameplay object icons; 37 UI bases → 57 outputs (5 buttons × 5 states = 25); 12 VFX flipbook sheets; 6 Steam capsules/background. Source-only: 11 `AST-MESH-*`, 2 fonts, 7 real captures (`AST-CAPTURE-001..007`, HOLD until build).
- **Budgets:** textures ≤512 MB; UI atlases ≤48 MB; VFX ≤64 MB; paintings streamed ≤120 MB per chapter; backdrops ≤96 MB; build ≤4 GB; 3D/prop tri and texture budgets per register; sample budget ≤3 concurrent restore bursts and ≤64 particles.
- **Pipeline:** reuse check → licence record → prompt/commission → silhouette/palette/scale validation → import and inspect in real 2.5D camera → animation/VFX sheet verification → acceptance review → placeholder replacement → contrast/colourblind QA. `TEMP-ASSET-001..012` only in prototype; none in register/prompts/release.

## 12. Animation, Audio and Haptics

*Owner: `animation-audio.md`; data `tools/spec_audio.py`; prompts `asset-engine.md`.*

- **Animation count:** **88** `ANM-*` — 21 authored 3D skeletal clips (`ANM-CHAR-*`), 59 procedural runtime animations (UI 19, gameplay 20, ambient 20), 8 generated VFX flipbooks (`ANM-FX-001..008` → `AST-VFX-001..008`). All have trigger, duration, easing, loop, layers, interrupt, reduced-motion alternative, sound/haptic link.
- **Coverage:** 19 UI transitions/buttons/tabs/toggles/seals/count-ups; 21 characters across 5 cast members; 20 gameplay layer/anchor/portal/rift/tutorial effects; 20 ambient loops (4 per world, one per depth layer); 8 VFX sheets.
- **SFX:** 40 bases (`SFX-GP-001..024`, `SFX-CH-001..006`, `SFX-UI-001..010`) → **78 variant files**; frequent actions use 3 variants with 2–4% variation; soft Clouded/rejection sounds; every base has a sound-off visual/caption substitute.
- **Music:** 8 families (`MUS-001..008`) → **15 outputs** (base + adaptive layers): Studio Morning (piano base + celesta layer after UP-09), Dust and Door, Colour Laboratory, Keeper's Hand, The Colourless, Restored (one-shot sting), Inside the Canvas, Final Choice/Ending. 64–88 BPM, D/G/A/F major, E/D minor, B♭ major; crossfades 900–2500 ms; quiet dips 150–300 ms before Awakening/Thread.
- **Mix:** Master/Music/SFX/UI/Character; loudness −16 LUFS integrated / −1 dBTP (ASM-023); 24-voice limit; music ducks 6–8 dB under peaks; focus loss mutes and resumes; WAV 48 kHz source, OGG Vorbis quality 0.7 build.
- **Haptics:** 8 optional XInput patterns `HAP-001..008`; independent Settings toggle; never the only feedback.
- **Prompt pack:** 78 SFX variant prompts + 15 music prompts in `asset-engine.md` §2–3, each with moment, instrumentation, tempo/key, length, loop, loudness and avoid list.

## 13. Technical Plan

*Owner: `technical-plan.md`.*

- **Baseline:** Unity **6000.3.30f1 LTS** (shared pipeline baseline; confirm current LTS/pin at M1), URP bundled with that editor, IL2CPP Win64, Input System, UGUI/TextMeshPro, Test Framework, Localization (or keyed JSON if lighter — decide M1); Windows 10 64-bit 21H2+/Windows 11; Steam Deck Verified target (SteamOS 3.x, 1280×800, Proton); Git + Git LFS.
- **Assemblies:** `ArtStudio.Domain`, `.Application`, `.Content`, `.Infrastructure`, `.Presentation`, `.Editor`, `.Tests.EditMode`, `.Tests.PlayMode`; domain rules free of Unity scene dependencies.
- **18 systems `SYS-001..018`:** GameFlow, InputRouter, PaintingLoader, RestorationRules, PigmentLab, CanvasMaskPainter, MemoryWorldController, SaveSystem, EconomyService, HintService, JournalService, AudioManager, UIManager, SettingsAccessibility, StoryService, LocalizationService, BuildValidator, ContentTool. Each has responsibilities, interface/events, failure/offline behaviour, test hooks.
- **Save:** local versioned JSON at `Application.persistentDataPath`, schema v1, atomic temp→backup→replace, `.bak` recovery, separate settings file, max 256 KB, migration registry, clamps; saves on layer/restore/anchor/Echo/Focus/purchase/beat/pause/focus-loss with 250 ms debounce. No clock-dependent mechanics; no cloud.
- **Determinism:** N/A for physics; boolean layer predicates and multiset pigment checks; seeded VFX counters; host replay + EditMode/PlayMode deterministic state tests.
- **Performance budgets (ASM-021):** 60 FPS target / 30 floor; Deck working memory ≤1.8 GB; draw calls ≤180; installed size ≤4 GB; cold start ≤8 s Deck (≤6 s min PC); painting load ≤2.0 s Deck; memory-world load ≤1.5 s; input feedback ≤100 ms; gameplay GC ≤64 B/frame; texture memory ≤512 MB; audio ≤96 MB; 30-minute soak plateau ±5%.
- **Build/CI:** host validators → Unity `BuildValidator.RunAll` → EditMode/PlayMode → Win64 IL2CPP release → artifact size/PII scan → Deck/PC smoke; semver + build number; artifact `ArtRestorationStudio_<version>_win64_<build>.zip`; shared `unity-publishing-pipeline` CONFIGURE for Windows/desktop artifact lane only; Steam upload manual via Steamworks; rollback via Steam beta/default branch and previous `content_manifest.json`.
- **Debug strip:** 8 editor/development cheats (F1–F8) behind editor-only asmdef + `#if UNITY_EDITOR || DEVELOPMENT_BUILD`; `BuildValidator.StripCheck` + `TC-CONT-010` prove no `DebugCheats`/`TEMP-ASSET` in release.

## 14. Accessibility and Localization

*Owner: `accessibility-localization.md`.*

- **16 measurable items `A11Y-01..16`:** contrast (27/27 PASS host), colourblind-safe hue/tone/weave/bay/seal signals (icon + name + pattern + shape), full sound-off play, reduced motion (static/instant replacements for all 88 animations), 150% text on 5 resolutions, high contrast (5 px outlines), keyboard-only full flow, gamepad parity + remap, hold-free input, screen-reader semantics (OQ-013 for Windows bridge), photosensitivity ≤3 flashes/s and no full-screen white, captions/subtitles for all audio cues, accessible tutorial, pause/exit safety, 48 px targets/8 px spacing, localisation readiness.
- **Reduced motion:** instant screen cuts; static button/focus/pressed sprites; alpha-only or instant popups; static parallax; no FOV push/shake/portal push/particles; static character pose; static chapter/ending cards; all information preserved.
- **Launch language:** English (`en-US`) only at launch; 35% expansion reserve; keyed strings `ui.*`, `lvl.*`, `story.*`, `tutorial.*`, `hint.*`, `ending.*`, `settings.*`, `caption.*`; no baked text except logo; fonts cover English/punctuation; RTL not planned; future candidates es-419, fr-FR, de-DE, pt-BR, it-IT, ja-JP, zh-Hans (ASM-026).

## 15. QA, Playtests and Gate Status

*Owner: `test-notes.md`; traceability `registers/traceability.csv`.*

- **Test cases:** **107** `TC-*` across UI/navigation (14), core gameplay (25), content/story/endings (10 content + 4 narrative), economy (6), characters (4), animation (6), audio (6), accessibility (15), save (6), performance (4), playtests (3), release (4). Host tools run design-data checks only.
- **Host checks (actually run 2026-12-30):** `validate_package.py` PASS, `replay_paintings.py` 8/8 PASS, `simulate_economy.py` 10,000×3 PASS, `check_contrast.py` 27/27 PASS. Full results in `tools/validation_result.txt`, `tools/replay_result.txt`, `data/economy-sim-results.json`, `data/contrast-results.json`. These are not Unity runtime tests.
- **Gate 4 — Prototype:** **`HOLD — awaiting prototype test results` (`OQ-009`)**. Protocol: 5 target players, 30–40 min, three prototype paintings with 12 `TEMP-ASSET` placeholders; pass thresholds ≥4/5 understand goals, ≥4/5 explain hue+tone rule, ≥4/5 want more, median enjoyment ≥4/5, median fairness ≥4/5, zero crashes/P0, median 6–13 min/painting. No build or playtest has run.
- **Gate 5 — Production/traceability:** design-level complete; 689 traceability rows link requirements, systems, screens, paintings, beats, pigments, mechanics, controls, rewards, upgrades, resources, endings, animations, SFX, music, assets, accessibility, policy and ethics. All `REQ-001..040` covered; every ID resolves.
- **Gate 6 — Release:** **`HOLD — verification pending` (`OQ-010`)**. Missing: Unity project/build, Unity tests, device/Deck performance and soak, full accessibility passes, real screenshot/trailer capture, IP/trademark search, legal/privacy notice URL, rating questionnaire, store page review, sign-off.

## 16. Release, Legal and Production

*Owner: `release-legal.md`; policy `registers/policy-register.md`; risks `registers/risk-register.md`.*

- **Business model:** premium one-time purchase, Steam, USD 19.99 planning tier (ASM-003); **no ads, IAP, subscriptions, live ops, battle passes, daily loops, notifications, telemetry, cloud save, achievements, chat, UGC or external links inside the game**; zero runtime network calls; local save/settings only.
- **Launch scope:** 24 story + 4 Marginalia paintings, 12 UP + 10 TU cosmetics, 3 endings, 61 beats, full accessibility, English, Windows PC + Steam Deck Verified target. **MVP:** three-unit Unity greybox prototype with placeholders for Gate 4. **Cut list in order:** (1) Marginalia (Ending C → 4 Keepsakes only), (2) 3 cosmetic tool finishes, (3) Steam Deck Verified → Playable via DEC, (4) trim ambient animations to mid+foreground.
- **Production:** 6–7 roles, 10–12 months, budget lean $220k / base $300k (ASM-025); milestones M0 design baseline → M1 prototype (weeks 1–2) → M2 vertical slice (weeks 3–10) → M3 content production (weeks 11–26) → M4 beta/polish (weeks 27–32) → M5 demo/soft-launch window (weeks 33–36) → M6 launch (week 37) → M7 90-day post-launch. Build-start gate: design baseline sign-off, prototype bind criteria, Unity licence/tools, placeholder assets, 5-player plan.
- **Policy register:** `POL-001..009` (Steam assets, OS/system requirements, Deck compatibility, content survey/age rating, user reviews, refunds, IARC, Steam privacy, localisation) checked 2026-12-30; re-verify current platform policy at M5 and M6.
- **Store:** 6 Steam capsule/page art assets (`AST-STORE-001..006`), 6 real screenshots (`AST-CAPTURE-001..006`), 30 s trailer storyboard (`AST-CAPTURE-007`), 247-char short description, long description + 6 bullets, target ESRB Everyone / PEGI 7, all captures HOLD until build.
- **Privacy & data:** game collects/transmits no personal data; local save/settings only; no account/SDK; privacy notice and support contact to be published on store page before M5 (OQ-008); children's data not collected; no parent gate needed inside game.
- **Licences:** fonts Fraunces + Atkinson Hyperlegible (SIL OFL 1.1); Unity packages (Unity Terms/Companion Licence, verify seat); Blender/Python/Git LFS tools only; all art/audio original/commissioned with IP assignment; AI-content tools/disclosure to verify before release (POL-004). **IP/trademark search is HOLD (OQ-008) and required before store page.**
- **Soft launch/demo:** 2–4 week Steam page/demo/Playtest window (ASM-029), opt-in survey + Steam aggregates (no in-game telemetry), gates: enjoyment ≥4/5, completion ≥55%, crash reports ≤2%, ≥100 surveys or ≥8 moderated sessions; proceed/tune/fix/stop recorded in Decision Log.
- **90-day post-launch:** weeks 1–2 hotfix/support; 3–4 tune from surveys/reviews; 5–8 free bonus/QoL patch; 9–12 free polish/localisation assessment + satisfaction review; rollback via Steam depot branch; no seasonal events/paid-only progress; review response ≤3 business days (ASM).
- **Risks:** 14 active `RSK-001..014` (chore loop, colour puzzle opacity, hybrid art slip, Deck performance, story/tone clarity, scope/budget, tutorial overload, save corruption, accessibility defects, audio fatigue, legal/IP/store, platform policy change, content rate, Gate 4 not run).

## 17. Ethics and Thank You Test

*Owner: `ethics-audit.md` (76 rows; references `references/ethics.md`).*

- **Result:** **76/76 PASS, 0 FIX**. Every active mechanic (13), reward row (24), screen (24), absent-feature class (ads/IAP/retention/notifications/analytics/child pressure), accessibility bundle, story/endings and overall Thank You Test are audited against `EQ-01..EQ-21`.
- **Key checks:** skill/play/discovery-only rewards (no paid randomness or gambling look-alikes); no pay-to-win or paywalled completion (no IAP at all); no fake urgency/scarcity; no guilt/shame copy; no purchase prompts; free unlimited hints; every session has a clean stop; no notifications/streaks; colourblind/sound-off/reduced-motion accessible; no child spending/data/social pressure; no analytics before consent (none exists); no guaranteed retention/revenue claims in copy.
- **Thank You Test:** *"The player will be glad tomorrow that they played because the paintings they restored are visibly theirs, the memories inside them were treated with care, the studio became warmer, and they could stop at any painting with a saved, honest ending and nothing left nagging at them."* **PASS at design level**; behavioural verification is part of Round 1/2 playtests (HOLD).

## 18. Asset Engine

*Owner: `asset-engine.md` (mandatory final pack).*

- **Coverage result: PASS — zero missing prompts.** **293 generated outputs** = 200 visual (56 paintings, 32 environments, 10 characters, 27 objects, 57 UI outputs, 12 VFX flipbooks, 6 store) + 78 SFX variants (40 bases) + 15 music outputs (8 families). **100 source-only rows** = 2 fonts, 11 authored 3D meshes/rigs, 21 authored skeletal clips, 59 procedural runtime animations, 7 real captures (`AST-CAPTURE-001..007`, HOLD).
- Every prompt is standalone with subject, style anchor (tactile, luminous, painterly, handcrafted, wistful storybook; palette hex), composition/camera, exact size/format/transparency/9-slice, state/variant, audio duration/BPM/key/loop/loudness, exclusions and acceptance check. 2.5D soft-depth rules are repeated for every 2D UI/backdrop asset; 3D concept sheets repeat character identity and palette.
- No `TEMP-ASSET` in the pack; no prompt asks for existing IP, watermarks, baked text (except approved logo), gambling/urgency imagery or imitations of named artists.
- `data/asset-register.csv`: 165 contract rows (152 base AST + 11 meshes + 2 fonts); `animation-audio.md` cross-links all 88 ANM / 40 SFX / 15 music / 8 haptic IDs.

## 19. Registers snapshot

*All current as of 2026-12-30; owners `registers/*`.*

| Register | Count / status |
|---|---|
| `requirements.md` | **40 requirements** — P0 23, P1 15, P2 2, P3 0; all `Specified — runtime HOLD` except host design checks noted |
| `id-registry.md` | **1,174 unique IDs** discovered by scan (exact count in the file header; regenerated after final docs) — every family with owner and status |
| `assumptions.md` | **30 open assumptions** (`ASM-001..ASM-030`) |
| `decision-log.md` | **21 decisions** (`DEC-001..DEC-021`), all dated 2026-12-30 |
| `open-questions.md` | **13 open questions** (`OQ-001..OQ-013`); `OQ-009` Gate 4 HOLD, `OQ-010` Gate 6 HOLD |
| `risk-register.md` | **14 active risks** (`RSK-001..RSK-014`) |
| `policy-register.md` | **9 policy rows** (`POL-001..POL-009`), checked 2026-12-30, next review 2027-01-30 and before M5/M6 |
| `reuse-register.csv` | **24 reuse candidates** — 7 REUSE, 4 CONFIGURE, 13 NEW, 0 COMPOSE/EXTEND/REBUILD |
| `traceability.csv` | **689 rows** — requirements, systems, 24 screens, 28 paintings, 61 beats, 16 pigments/hues/tones, 13 mechanics, 18 controls, 24 rewards, 22 upgrades, 4 keepsakes, 3 resources, 3 endings, 88 animations, 40 SFX, 15 music, 152 AST + 11 meshes, 16 A11Y, 9 POL, 76 ETH |
| `deliverable-manifest.md` | **32 deliverables** — 27 Written, 5 N/A — reason (simulation, AI/procedural, monetization, retention, analytics/privacy) |
| Host evidence | `tools/validation_result.txt` PASS; `tools/replay_result.txt` 8/8 PASS; `data/economy-sim-results.json` PASS 30,000 runs; `data/contrast-results.json` 27/27 PASS |

## 20. Traceability and coverage summary

- **Requirements → design → systems → assets → tests:** every `REQ-001..040` appears in `registers/traceability.csv` with design/system/component/data/test links; missing links = 0 under `tools/validate_package.py`.
- **Story/content/UI/economy/audio/animation/accessibility IDs:** 61 `STB-*`, 28 `LVL-*`, 24 `SCR-*`, 12 `UP-*` + 10 `TU-*` + 3 resource IDs, 88 `ANM-*`, 40 `SFX-*` (78 variants), 15 `MUS-*`, 8 `HAP-*`, 16 `A11Y-*` all appear in traceability and ID registry.
- **Ads/analytics IDs:** N/A — no ad placements, IAP products, analytics events, consent categories, notifications or retention features exist (DEC-004); absence is recorded in module activation, manifest, ethics audit, technical plan and tests.
- **Asset prompt coverage:** 293 generated prompts + 100 source-only rows; 0 missing; no duplicates; verified by `validate_package.py`.
- **Tests:** 107 test cases; every requirement maps to at least one test; P0 smoke list has 14 IDs.

## 21. Final self-check

- [x] Output root is `C:\Work\Game-dev\art-restoration-studio\.docs\gameplan\`; repo created at `WaterWheelSite/art-restoration-studio`; workspace-root package untouched (DEC-002/DEC-003).
- [x] Checkpoints 1–3 completed in one go with no `"continue"` waits (user one-go instruction).
- [x] Gate 1 profile, classification, needs, Experience Hypothesis, risks and smallest prototype are complete.
- [x] Gate 2 reuse audit inspected real local/org repositories and tools; 24 decisions recorded; every NEW has reuse-failure reason.
- [x] Gate 3 active modules (18) each have a deliverable satisfying their acceptance checklist; inactive modules (5) are `N/A — reason` everywhere.
- [x] Gate 5 production/traceability at Standard depth: 40 requirements, 107 tests, 689 traceability rows, all ID families resolved; 8 sample paintings replay PASS (host).
- [x] Gate 4 is **`HOLD — awaiting prototype test results`** (`OQ-009`), not PASS; prototype scope, 12 TEMP-ASSET placeholders, protocol, tasks, measures and thresholds are defined.
- [x] Gate 6 is **`HOLD — verification pending`** (`OQ-010`), not PASS; release verification, store captures, legal/IP, privacy notice and sign-off are listed with owners.
- [x] Ethics audit is 76/76 PASS, 0 open FIX; Thank You Test answered positively; no guaranteed addiction/retention/revenue claims.
- [x] Every deliverable is `Written` or `N/A — reason` in `deliverable-manifest.md`; no empty placeholder files.
- [x] `asset-engine.md` has 293 generated prompts + 100 source-only rows, zero missing, zero TEMP-ASSET.
- [x] Every number is labelled `FACT-USER`, `FACT-PROJECT`, `MEASURED`/host-check, `ASM`, `DEC`, `OQ` or `RSK` as appropriate; no fabricated Unity test, playtest, legal or performance evidence.
- [x] Registers are current; host validation (`tools/validate_package.py`) PASS; `PROGRESS.md` and `deliverable-manifest.md` match this master document.

**Status at handoff:** design package complete at Standard design depth; prototype testing and release verification intentionally HOLD. Next action: confirm `ASM-001..030`/`OQ-001..012`, bootstrap the Unity 6 project, build the 3-unit greybox prototype (`test-notes.md` §4) and run the 5-player Gate 4 playtest to move `OQ-009`; then proceed to M2 vertical slice per `release-legal.md` §2.4.
