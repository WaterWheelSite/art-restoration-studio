"""Build test-notes.md with concrete test cases, prototype protocol and honest gate status."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / ".docs" / "gameplan"

TC = []

def t(tc, reqs, ents, area, pre, steps, exp, typ, prio, plat="PC; Deck"):
    TC.append(dict(tc=tc, reqs=reqs, ents=ents, area=area, pre=pre, steps=steps, exp=exp, typ=typ, prio=prio, plat=plat))

# ---------------- UI 001..014
t("TC-UI-001", "REQ-022", "SCR-SPLASH-01..SCR-LOAD-01", "Menu/navigation", "Build on Main Menu and save with mid-game progress.",
  "Open every one of the 24 screens from the transition map; record screen ID, load time and back destination.",
  "All 24 screens open without error, match their specified layout and asset IDs, and every destination resolves; no dead-end screen.", "manual", "P0")
t("TC-UI-002", "REQ-022, REQ-021", "SCR-MENU-01; SCR-STUDIO-01; SCR-WALL-01", "Menu/navigation", "Main Menu with and without a save; one completed painting.",
  "Click every button once; verify destination, focus restoration and sound/animation; repeat via keyboard and gamepad.",
  "Every button performs its specified action; Continue/New Story states are honest; no button triggers unintended purchase, consent or external link.", "manual", "P1")
t("TC-UI-003", "REQ-022, REQ-025", "SCR-PAUSE-01; SCR-ERROR-01", "Menu/navigation", "In Restoration with Hint popup open, then Mix overlay open.",
  "Press Back repeatedly; open Pause; choose Resume; alt-tab away and return; repeat in Memory World.",
  "Back closes Hint, then Mix/Clue, then opens Pause; no progress lost; focus returns to the prior control; alt-tab pauses and mutes audio.", "manual", "P0")
t("TC-UI-004", "REQ-022, REQ-025, REQ-023", "SCR-PAUSE-01; SCR-STUDIO-01", "Menu/navigation", "Mid-painting state with 2/5 bays restored.",
  "Pause → Return to Studio; Pause → Return to Main Menu; Continue; Pause → Quit to Desktop and relaunch.",
  "Progress saved before each transition; Continue resumes with 2/5 bays, aura and ink state; focus loss never discards progress; quit confirm works.", "manual", "P0")
t("TC-UI-005", "REQ-022", "SCR-RESTORE-01; SCR-MIX-01; SCR-COMPLETE-01; SCR-CHOICE-01", "Menu/navigation", "On Main Menu, Complete summary and Final Choice.",
  "Double-tap and triple-tap primary, Confirm and Return buttons rapidly; press Enter and A together.",
  "Screen-changing actions fire at most once per 300 ms; no duplicate scene load, Chroma award, ending confirmation or purchase.", "manual", "P1")
t("TC-UI-006", "REQ-022, REQ-020, REQ-029", "SCR-UI-001..037", "Layout", "All 24 screens available in test scene.",
  "Capture every screen at 1280×720, 1280×800, 1920×1080, 2560×1080 and 3840×2160 at 100% text.",
  "No overlap, clipping, cropped clue text or unreachable action; 16:10 and 21:9 preserve all controls and walk-band markers.", "manual", "P1")
t("TC-UI-007", "REQ-029, REQ-030", "SCR-SETTINGS-01; SCR-MIX-01; SCR-RESTORE-01", "Layout/targets", "Reference 1920×1080 layout.",
  "Measure every interactive element and spacing between adjacent targets.",
  "All interactive targets ≥ 48×48 px at 1080p with ≥ 8 px spacing; focus ring 4 px fully visible.", "manual", "P1")
t("TC-UI-008", "REQ-022", "SCR-HINT-01; SCR-CLUE-01; SCR-CHOICE-01; SCR-CONFIRM-01", "Popup stacking", "Restoration and Final Choice states.",
  "Open Clue, then Hint, then Pause; attempt to click world; repeat with two popups; close in reverse.",
  "Only top popup receives input; world input blocked; Esc closes top first; no popup loses state; focus trap works.", "manual", "P1")
t("TC-UI-009", "REQ-024", "SCR-SETTINGS-01", "Settings", "Main Menu or Pause.",
  "Change each setting, leave, return, relaunch; change text scale and reduced motion; test reset cancel.",
  "Every setting applies immediately, persists after relaunch; no reset unless hold 1.5 s + confirm; conflicts resolved.", "manual", "P1")
t("TC-UI-010", "REQ-022, REQ-026", "SCR-CLUE-01; SCR-MIX-01", "Overlay layout", "Bay near right edge selected; Clue opened.",
  "Open Clue for a bay within 560 px of right edge; open Mix while canvas has multiple bays.",
  "Card docks left when it would obscure the target; Mix overlay hides no essential target info and preserves painting state.", "manual", "P2")
t("TC-UI-011", "REQ-021", "SCR-MENU-01", "Main Menu", "Fresh install; then complete LVL-01-01.",
  "Launch with no save; inspect Continue/New Story; complete one painting; return to menu.",
  "No save: Continue hidden, New Story primary, no error; with save: Continue largest, shows last painting and Chroma; no daily/ads/consent popups.", "manual", "P1")
t("TC-UI-012", "REQ-016, REQ-030", "CTRL-01..18; SCR-SETTINGS-01", "Input", "Settings Controls tab.",
  "Complete menu + tutorial with keyboard only, then gamepad only; remap every action; create a conflict; disconnect gamepad mid-hold.",
  "Both devices complete all flows; remap persists; conflict prompts swap/cancel; disconnect releases input and opens Pause safely.", "manual", "P1")
t("TC-UI-013", "REQ-040", "SCR-UI-ALL", "Localization layout", "Pseudo-localization build with +35% strings.",
  "Open every screen and popup with pseudo-localized text at 1920×1080 and 1280×720 at 100% and 150% scale.",
  "All strings fit or scroll without losing actions or overlapping; buttons grow or wrap within layout; no hard-coded English remains.", "manual", "P2")
t("TC-UI-014", "REQ-019, REQ-022", "SCR-WALL-01; SCR-JOURNAL-01", "Locked/completed states", "Save with Ch1 complete, one Marginalia unlocked, one locked node selected.",
  "Open Studio Wall; select locked node; switch chapters; open Journal with empty and full tabs.",
  "Locked node shows text prerequisite and wiggle without opening preview; tabs/counts correct; empty Journal shows guidance, not blank error.", "manual", "P2")

# ---------------- CORE 001..025
t("TC-CORE-001", "REQ-001", "LVL-01-01; MECH-001..010", "Core gameplay", "Fresh save, LVL-01-01 available.",
  "Open LVL-01-01 and complete it using clean, mix, mend, paint, enter, anchors, Echo and Focus.",
  "Painting reaches Awakened after 3 bays, Memory Thread is awarded at Focus, summary shows Restored + Attuned + Unaided, Chroma increases by 35 + 10.", "automated + manual", "P0")
t("TC-CORE-002", "REQ-002", "OBJ-001; TOOL-02", "Core gameplay", "LVL-01-01 B1 grimy.",
  "Use Soft Fan; hold 1 s inside B1; release halfway; hold again until 600 ms auto-fill; press Hint-free.",
  "Feedback begins ≤100 ms; partial cleaning persists; bay completes after auto-fill; Cleaned state and next tool requirement shown.", "automated", "P0")
t("TC-CORE-003", "REQ-003", "OBJ-002; WEAVE-01..03", "Core gameplay", "LVL-01-04 B1 requires Herringbone.",
  "Select Linen patch, drag to B1 anchor; release; then Linen again; then Cross.",
  "Thread springs back each time with caption naming Herringbone; no progress, no cost, no chain reset; hint still available.", "automated", "P1")
t("TC-CORE-004", "REQ-003", "OBJ-002; WEAVE-01..03", "Core gameplay", "Three tears for Linen, Cross and Herringbone.",
  "Drag each correct patch to its seam anchors; test wrong anchor and release outside.",
  "Correct patches snap and set Mended; wrong anchor/release cancels cleanly; ANM-GP-002/003 and SFX-GP-003/004 play.", "automated", "P1")
t("TC-CORE-005", "REQ-004", "OBJ-003; TOOL-04", "Core gameplay", "LVL-01-02 B2 and B4 overpainted.",
  "Drag Palette Knife along stroke; stop halfway; finish; repeat on 2-stroke B4; try scraping outside.",
  "Stroke progress persists; outside stroke does nothing; all strokes reveal clue/colour; ANM-GP-004/005 and SFX-GP-005/006 play.", "automated", "P1")
t("TC-CORE-006", "REQ-002, REQ-003, REQ-004, REQ-006", "OBJ-004; MECH-006", "Core gameplay", "Bays with grime, tear and overpaint unresolved.",
  "Try to paint each unstable bay with a valid mixed colour; then hold brush 600 ms on a stable bay and release at 300 ms.",
  "Unstable bays reject paint without consuming colour; caption names missing layer; 300 ms hold keeps partial fill; 600 ms hold auto-completes and restores bay.", "automated", "P0")
t("TC-CORE-007", "REQ-001, REQ-005", "OBJ-004; MECH-004/006", "Core gameplay", "LVL-01-02 B1 complete except paint.",
  "Paint correct Rose; then inspect using Loupe; reset bay; repaint.",
  "Bay becomes Restored only when all required layers match; Loupe shows restored note; Reset Bay returns to Stable with recipe cache kept.", "automated", "P1")
t("TC-CORE-008", "REQ-005", "PIG-01..06; HUE-01..07", "Colour Laboratory", "Mix overlay in Restoration.",
  "For each of the 7 hues, select the exact two-vial recipe and press Mix; record result card text and hue.",
  "Each of 7 recipes yields the matching hue card with icon, pattern, name and ‘correct’; no other pair yields a hue.", "automated", "P0")
t("TC-CORE-009", "REQ-005, REQ-011", "OBJ-008; MECH-004", "Colour Laboratory", "Mix overlay with two empty-able slots.",
  "Try all 15 unordered pairs not in the 7 recipes, plus 1-vial and 0-vial Mix; observe Clouded.",
  "Wrong pairs and <2 vials do not consume anything; wrong pairs show Clouded and auto-rinse in 300 ms; caption is plain and non-punishing; no Chroma/hint count changes.", "automated", "P1")
t("TC-CORE-010", "REQ-006, REQ-026", "TONE-01..03; OBJ-007..016", "Colour Laboratory", "Chapter 2 pigments unlocked.",
  "Mix Pale and Deep for Tide, Dusk, Hearth and one other hue, including duplicate third vial; verify badges and caption.",
  "Pale adds one Bone White and Deep adds one Lamp Black as third vial; duplicate only accepted as third modifier; Pure uses two vials; results correct with icon + name.", "automated", "P0")
t("TC-CORE-011", "REQ-006", "OBJ-005; OBJ-008", "Colour Laboratory", "Mix overlay empty.",
  "Add 2 vials, add 3rd valid modifier; select a 4th vial; remove slot 1; add invalid duplicate third vial; Mix.",
  "4th vial refused with caption; removing slot works; invalid duplicate clouds only on Mix; well never holds more than 3 vials.", "automated", "P2")
t("TC-CORE-012", "REQ-007", "LVL-03-01; MECH-007", "Double-wash", "B1 in LVL-03-01 stable, undercoat not applied.",
  "Mix Rose Pale (glaze) and try to paint first; then mix Rose Pale (undercoat), paint; try to paint glaze without mixing glaze.",
  "Glaze-first is blocked with ‘Paint the undercoat first’; undercoat applied sets UndercoatPainted; well clears for glaze; no paint consumed on blocked attempts.", "automated", "P1")
t("TC-CORE-013", "REQ-007", "LVL-03-01; LVL-03-04; HUE/TONE", "Double-wash", "Bays with double-wash undercoat and glaze.",
  "Complete one sample bay (B1) and one hard bay (B7) using undercoat then glaze; inspect clue chips.",
  "Both coats validated separately; bay Restored only after glaze; clue card shows undercoat → glaze labels and both recipes in Hint Tier 2.", "automated", "P1")
t("TC-CORE-014", "REQ-008", "LVL-04-01; LVL-04-06; OBJ-016", "Rift", "LVL-04-01 rift chain and LVL-04-06 R1/R2/R3.",
  "Restore downstream bay B2 of R1 before upstream B1; then restore B1; observe B2; repaint B2 once.",
  "B1 restores; B2 becomes Faded with recipe cached; one press repaints from cache without re-mixing; no Chroma lost; chain not counted as failed.", "automated", "P1")
t("TC-CORE-015", "REQ-008", "LVL-04-06; OBJ-016", "Rift", "Final painting with three rift groups.",
  "Restore R1, R2 and R3 in order; then deliberately out-of-order once and recover; verify group lock.",
  "Each group locks when all bays Restored simultaneously; tendrils retract; ANM-GP-018/SFX-GP-023 fire; out-of-order still recoverable with no dead state.", "automated", "P1")
t("TC-CORE-016", "REQ-010", "SCR-HINT-01; MECH-011", "Hints", "Various bay states: dirty, torn, overpainted, stable, undercoat done, rift out-of-order.",
  "Press Hint and advance tiers 1→2→3 for each state; compare against data/paintings.json target.",
  "Each tier matches the authoritative next layer, weave, recipe and vials; no hint contradicts the solution; Tier 3 highlights the exact target.", "automated", "P1")
t("TC-CORE-017", "REQ-010, REQ-011", "SCR-HINT-01; MECH-011", "Hints/assist", "Fresh painting with 0 hints.",
  "Use Hint once then complete; separately trigger 3 wrong mixes and inspect nudge card; choose Keep Trying; trigger 5 wrong actions; complete with no Hint; inspect seals.",
  "One Hint removes only Unaided seal, Chroma unchanged; nudge card appears once per bay per visit; 5-wrong automatic recipe does not remove Unaided; Chroma never reduced.", "automated + manual", "P1")
t("TC-CORE-018", "REQ-015, REQ-013", "LVL-01-01; tutorial T1–T12", "Tutorial", "Fresh save; then completed tutorial flag.",
  "Play tutorial with keyboard, gamepad, sound off and reduced motion; skip at T4; replay from Pause/Settings; check returning player on new painting.",
  "All 12 steps complete with one idea each; skip works; replay works; returning player sees no scripted steps unless replay chosen; no timer or forced hold.", "manual", "P1")
t("TC-CORE-019", "REQ-009, REQ-001", "LVL-01-01; SCR-TRAVEL-01; SCR-WORLD-01", "Memory world", "All bays restored, painting Awakened.",
  "Press Enter Painting; choose Not Yet; enter again; Step In; verify title, anchors 0/2, optional Echo marker state.",
  "Travel card appears once; Step In plays portal first time; Memory World loads in correct 4-layer diorama with 2 required anchors and Echo unknown.", "automated + manual", "P0")
t("TC-CORE-020", "REQ-009, REQ-011", "SCR-WORLD-01; SCR-ANCHOR-01; OBJ-012/013/015", "Memory world", "Inside LVL-01-01 memory world.",
  "Interact with Memory Focus before anchors; restore Mend Anchor; try Focus again; restore Colour Anchor; focus becomes ready.",
  "Focus locked until both anchors restored with honest caption; each anchor restores with local colour/feedback; leaving and re-entering keeps anchor states.", "automated", "P0")
t("TC-CORE-021", "REQ-009, REQ-010", "OBJ-014; DM-016; KT-01..04", "Memory world", "Inside any memory world; Echo unclaimed.",
  "Claim Focus without Echo; observe seals; re-enter and claim Echo; re-enter again and inspect Echo.",
  "First claim gives Restored and Unaided but not Attuned; re-entry Echo gives +10 Chroma once, sets Attuned, never duplicates; Keepsake paintings grant KT-01..04 once.", "automated", "P1")
t("TC-CORE-022", "REQ-009, REQ-015, REQ-035", "LVL-01-01; LVL-01-02; LVL-02-01", "Deterministic replay", "Prototype state machine on two resolutions (1280×720, 1920×1080).",
  "Replay the three prototype paintings twice with the same scripted inputs; compare bay states, Chroma, seals and final completion.",
  "Final domain state, Chroma and seals are identical across runs and resolutions; no RNG affects gameplay state; crashes 0.", "automated", "P0")
t("TC-CORE-023", "REQ-011", "CTRL-13; CTRL-14; MECH-011", "Undo/reset", "Painting with several bay actions and one restored bay.",
  "Perform clean, mend, scrape, mix, paint, bay restore; press Undo repeatedly to stack limit; Reset Bay; try Undo after 21 actions.",
  "Undo reverses up to 20 discrete actions in LIFO order; Restored bay can revert only before Awakened; Reset Bay returns bay to Cleaned/Stable; no effect on Chroma/seals/Journal.", "automated", "P1")
t("TC-CORE-024", "REQ-011", "MECH-005; MECH-006", "Edge cases", "Restoration and Mix overlay open.",
  "Use wrong tool on a bay; press Mix with 1 vial; press Mix twice rapidly; hold outside canvas; alt-tab mid-hold; click already-restored bay.",
  "Every case yields a clear caption or no-op with no state corruption, no stuck animation, no negative Chroma and no lost progress.", "manual", "P1")
t("TC-CORE-025", "REQ-013", "SCR-CHOICE-01; SCR-ENDING-01; END-A/B/C", "Endings", "Completed final painting; separate saves: (a) no Keepsakes/Marginalia, (b) all 4 + all 4.",
  "Open Final Choice on each save; inspect C availability; select each ending; confirm; verify ending saved/replayable.",
  "A and B always available; C locked with exact unmet conditions in (a) and available in (b); every ending plays complete and warm; choice saved, can be replayed from Journal, no default preselection.", "automated + manual", "P1")

# ---------------- CONTENT 001..010
t("TC-CONT-001", "REQ-014, REQ-035", "LVL-*", "Content validation", "tools/validate_package.py and data/paintings.json.",
  "Run host validator; check 28 paintings, 24 story + 4 Marginalia, chapter counts, bay totals and enums.",
  "28 paintings, 24 story, 4 Marginalia, 148 story bays, 24 Marginalia bays, 8 samples with canonical sites; all fields valid; 0 errors.", "automated", "P0", "Host")
t("TC-CONT-002", "REQ-035", "8 sample LVL-*", "Canonical replay", "tools/replay_paintings.py with data/paintings.json.",
  "Run canonical replay over the 8 sample paintings; verify every site reaches Restored and every painting Awakened.",
  "8/8 samples COMPLETE; every reference is the correct hue/tone/weave/rift; no unsolvable bay.", "automated", "P0", "Host")
t("TC-CONT-003", "REQ-014", "LVL-*; U-01..U-18", "Unlocks", "Host content check and fresh save.",
  "Verify chapter order and Marginalia unlock prerequisites; attempt to open locked nodes via UI and debug.",
  "Only LVL-01-01 is available at start; each next goes live after the prior Memory Thread; Marginalia X-01..04 unlock after 01-06, 02-06, 03-06, 04-06; locked nodes cannot be bypassed through UI.", "automated", "P1")
t("TC-CONT-004", "REQ-017", "CUR-01; CHAPTER_BONUS", "Chapter rewards", "Chapter 1 complete with/without Echoes and Marginalia.",
  "Complete all six LVL-01-* paintings; inspect Chroma ledger; open LVL-X-01; complete it.",
  "Base 250 + chapter bonus 30 + earned Echoes; bonus fires once; Marginalia gives its base + Echo, no chapter bonus; no duplicate claim.", "automated", "P1")
t("TC-CONT-005", "REQ-012, REQ-034", "STB-001..STB-061; LVL-*", "Story binding", "narrative.md and data/paintings.json.",
  "Run validator: count beats, lines, per-painting mapping, Mystery Boxes, missing keys.",
  "61 beats, each ≤2 lines, skippable flag set for every beat; each story painting has two beats; reference IDs resolve; mystery boxes complete.", "automated", "P1", "Host")
t("TC-CONT-006", "REQ-013, REQ-014", "LVL-04-06; END-C; KT-01..04", "Ending C unlock", "Saves with various Keepsake/Marginalia combinations.",
  "Evaluate Ending C condition across 16 combinations of 4 Keepsakes and 4 Marginalia; verify UI copy states unmet counts.",
  "Ending C available only when all 4 Keepsakes and all 4 Marginalia are complete; otherwise shown locked with exact unmet counts; A/B always available.", "automated", "P1")
t("TC-CONT-007", "REQ-019", "SCR-JOURNAL-01; SCR-THREAD-01", "Journal", "Save with some threads, one Keepsake, one ending.",
  "Open Journal tabs; inspect entry, Echo tab, Keepsake reflection, ending stamp; replay story beat.",
  "Journal shows exact counts and statuses; missing Echo tab hidden; Keepsake reflection beat STB-058..061 appears once collected; replay works without rewards.", "manual", "P1")
t("TC-CONT-008", "REQ-019, REQ-013", "SCR-JOURNAL-01; SCR-WALL-01", "Post-ending", "Save with Ending A seen.",
  "Return to Studio after credits; check Wall, Journal and Ending C path; replay from Journal.",
  "Ending stamp recorded; all paintings and Keepsakes remain; player can continue toward Ending C or replay endings; no content lost.", "manual", "P2")
t("TC-CONT-009", "REQ-035, REQ-038", "SYS-017; data/paintings.json", "Build validator", "A test copy with a non-sample painting site list removed or corrupt.",
  "Run BuildValidator.RunAll and content validator against good data and deliberately broken copies (missing site, bad hue, bad bay count).",
  "Good data passes; every broken copy is rejected with a specific error and non-zero exit; build does not start.", "automated", "P1", "Host")
t("TC-CONT-010", "REQ-038", "AST-* TEMP-ASSET; DebugCheats", "Release strip", "Release build artifact and build logs.",
  "Run StripCheck; scan asset manifest for TEMP-ASSET; press F1–F8 in release build; inspect player log.",
  "No TEMP-ASSET references; no DebugCheats symbols or cheat key responses; release logs contain no PII or stack paths beyond sanitized errors.", "automated + manual", "P0")

# ---------------- ECONOMY 001..006
t("TC-ECO-001", "REQ-017", "CUR-01", "Economy", "Fresh save; LVL-01-01..LVL-01-06 completed with no Echoes.",
  "Record Chroma after each Memory Thread and chapter closing beat; check cap simulation near 9,999.",
  "Awards equal 35/40/40/45/45/45 + 30; balance never exceeds 9,999; every increment has an award key; no duplicate on re-entry.", "automated", "P1")
t("TC-ECO-002", "REQ-017", "CUR-01; ECHO_BONUS", "Economy", "Save before and after claiming optional Echo.",
  "Claim Echo, leave world, re-enter, claim Focus, replay; verify Chroma and award keys.",
  "Echo adds +10 once; Focus/replay never adds Chroma; missing Echo never blocks Thread or painting completion.", "automated", "P1")
t("TC-ECO-003", "REQ-018", "UP-01..UP-12; SCR-STUDIO-01", "Economy", "Save with 500 Chroma and LVL-01-06 complete.",
  "Buy each available UP in order; verify cost, prerequisite, overlay appearing, and no purchase when short or locked.",
  "Each UP deducts exact 40..150 Chroma, appears in Studio Hub via matching ENV-021..032, cannot be bought twice or before prereq; insufficient shows honest caption.", "manual + automated", "P1")
t("TC-ECO-004", "REQ-018, REQ-017", "TU-01..TU-10", "Economy", "Save with enough Chroma; sample painting with and without a finish owned.",
  "Buy all 10 tool finishes; compare bay restoration rules and Chroma outcomes with a control save.",
  "Each finish deducts exact cost and only changes visual/audio flourish; no rule, cost, hint quality, seal or Chroma outcome changes.", "automated + manual", "P2")
t("TC-ECO-005", "REQ-017", "SYS-009; SCR-STUDIO-01", "Economy", "Save with Chroma 0 and with Chroma < cost.",
  "Attempt every purchase; attempt rapid double-click buy; send malformed save values -100 and 999999.",
  "Purchases refused without negative balance; double-click buys once; malformed values clamp to 0..9999 and do not grant items.", "automated", "P1")
t("TC-ECO-006", "REQ-017", "tools/simulate_economy.py", "Economy simulation", "Python 3.10+.",
  "Run tools/simulate_economy.py; check 10,000 runs × 3 cohorts; open data/economy-sim-results.json.",
  "PASS: 30,000 runs; 0 blocked story runs, 0 negative balances; story complete 10,000 each cohort; Completionist ends with 130 surplus.", "automated", "P1", "Host")

# ---------------- CHAR 001..004, ANM 001..006, AUD 001..006
t("TC-CHAR-001", "REQ-020, REQ-032", "ANM-CHAR-001..013", "Characters", "Studio hub and memory world with Elio.",
  "Trigger idle, walk, inspect, clean, mend, mix, paint, think, surprised, celebrate, soft-sad, talk and step-through; interrupt each mid-play with movement or popup.",
  "Every clip triggers on its listed condition, blends/interrupts to a deterministic end state in the stated duration, and never leaves a stuck pose.", "manual", "P1")
t("TC-CHAR-002", "REQ-032, REQ-034", "ANM-CHAR-014..021", "Characters", "Memory worlds with Maren, Wren, Nia, Mosskin.",
  "Trigger each character's listed clips through story beats; verify signature sounds and portraits match the cast table.",
  "All 8 clips and 6 signature SFX trigger correctly; visual identity matches `AST-CHAR-001..010`; no missing character appears in a beat.", "manual", "P2")
t("TC-CHAR-003", "REQ-012, REQ-034", "AST-CHAR-006..010; SCR-STORY-01", "Characters", "Story beats for Elio, Maren, Wren, Nia, Mosskin.",
  "Advance every beat with each speaker; check portrait, name, line count and Skip.",
  "Correct portrait and speaker name every time; 2-line max; Skip closes and marks beat seen; no placeholder portrait.", "manual", "P1")
t("TC-CHAR-004", "REQ-032", "ANM-CHAR-001..021", "Characters", "Any world; open pause/popup during clip.",
  "Pause/unpause mid-clip; open a popup; return from background; finish sequence.",
  "Clips never freeze mid-frame after resume; paused state holds cleanly and resumes or snaps to deterministic end state without popping.", "manual", "P2")
t("TC-ANM-001", "REQ-032", "ANM-UI-001..004, 012, 017..019", "Animation", "All screens/popups.",
  "Navigate every screen and popup; measure transition durations and inspect reduced-motion comparison.",
  "Fade/slide/popup/tab/toast/scroll animations match specified ms and easing, skip to end on input where specified, and reduced motion uses static swaps.", "manual", "P2")
t("TC-ANM-002", "REQ-032", "ANM-UI-005..011, 013..016", "Animation/buttons", "Every button type in default/hover/focus/pressed/disabled.",
  "Exercise every button state with mouse, keyboard and gamepad; inspect bevel travel, focus ring and reduced-motion variant.",
  "All buttons have idle shimmer, hover lift, focus ring, 6 px bevel press, spring release, disabled and locked states; no button relies on colour alone.", "manual + automated", "P1")
t("TC-ANM-003", "REQ-032", "ANM-FX-001..008; AST-VFX-001..008", "VFX", "Gameplay VFX trigger conditions.",
  "Capture each flipbook trigger; count frames, cell size, frame rate, first/last frame and overlap pool.",
  "Each sheet matches its cols×rows×512 px grid, frame count and 12 fps; starts clean and settles; pooled instances ≤3; no full-screen flash.", "manual + automated", "P1")
t("TC-ANM-004", "REQ-027", "ANM-UI/CHAR/GP/ENV/FX-*", "Reduced motion", "Settings Reduced Motion ON.",
  "Walk through all 88 animation IDs or their auto-trigger paths; compare with reduced motion OFF.",
  "No screen shake, camera FOV push, parallax drift, ambient sway, button bounce, portal push or particle motion remains; static/colour/text replacements appear and all information is preserved.", "manual + automated", "P0")
t("TC-ANM-005", "REQ-032", "ANM-ENV-001..020", "Ambient loops", "Studio and four memory worlds.",
  "Observe each world for 30 s; open popup; pause; focus loss; resume.",
  "All 20 ambient loops play at stated parallax/speed, never obscure the walk band or markers, and pause/disappear cleanly under popup/pause/focus loss.", "manual", "P2")
t("TC-ANM-006", "REQ-032", "DM-001..DM-024; COL-01..06", "Combo/reward", "Chain one painting with 3+ bay restores and an Awakening; trigger a mismatch between.",
  "Record pitch order, combo step, particle count, timing, quiet dip and reduced-motion version; attempt to stack two COL-05 events within 60 s.",
  "Pitch climbs D5..D6, step 1..4 escalates with no >3 px shake; quiet dip before Awakening; no 4-6 peak stacks back to back; every row matches reward-map.", "manual", "P1")
t("TC-AUD-001", "REQ-032", "SFX-GP/CH/UI-*", "Audio SFX", "Audio debug log or audible session.",
  "Trigger every one of the 40 SFX bases across its 78 variants; check duration, variant rotation and pitch variation.",
  "All 40 bases trigger on defined conditions; 78 variant files present; repeated actions rotate 3 variants with 2–4% variation; lengths within ±10%; soft character; no missing clip fallback.", "manual + automated", "P1")
t("TC-AUD-002", "REQ-032", "DM-010, DM-011, DM-013, DM-017, DM-021", "Audio pitch/timing", "Chain restores then Awakening; Memory Focus.",
  "Measure pitch sequence, quiet dip and chord relative loudness across 5 repeated tests.",
  "Pitch sequence D5→E5→F#5→A5→B5→D6; 150–300 ms dip before Awakening/Thread; payoff chord louder/broader than any earlier level cue; no audio clipping.", "manual", "P2")
t("TC-AUD-003", "REQ-033", "MUS-001..008-A/B", "Music", "Chapter transitions, restoration, memory world, ending C.",
  "Trigger every cue family and adaptive layer; verify 15 outputs play, loops are seamless, transitions match crossfade times.",
  "All 15 music outputs present; adaptive layers enter on their listed triggers (piano on UP-09, rift tension, memory anchor, Ending C layer); fades 600–2500 ms; no restart from zero after focus regain.", "manual + automated", "P1")
t("TC-AUD-004", "REQ-032, REQ-024", "AudioManager; HAP-001..008", "Audio mix", "Gameplay with music, SFX, 3 overlapping bay bursts and popup.",
  "Check mixer levels, voice limit, ducking, haptics toggle, focus loss and alt-tab.",
  "Mixer groups at stated dB; ≤24 voices with priority steal; music ducks 6–8 dB; haptics toggle silences all HAP events while visual/audio feedback remains; focus loss mutes and restores.", "manual", "P1")
t("TC-AUD-005", "REQ-028, REQ-031", "SFX-*; SCR-RESTORE-01; SCR-WORLD-01", "Sound-off", "Settings Mute ON and volume 0; captions ON.",
  "Complete LVL-01-01, LVL-01-02 and LVL-04-01 entirely muted; verify every critical cue has caption/visual.",
  "All paintings and endings reachable with sound off; captions describe critical audio; no gameplay decision depends on hearing; no audio required for hint/tier success.", "manual", "P0")
t("TC-AUD-006", "REQ-032", "SFX-*; MUS-*", "Audio quality", "All audio files imported.",
  "Measure integrated loudness and true peak per track; inspect Clouded/rejection sounds and reward chimes by ear.",
  "Programme near -16 LUFS ±1, true peak below -1 dBTP (or documented per-track exception with DEC); no harsh buzzer, clipping, sudden volume jumps or copyrighted melody.", "manual", "P2")

# ---------------- A11Y 001..015
t("TC-A11Y-001", "REQ-026, REQ-029", "UI tokens", "Contrast", "tools/check_contrast.py and in-engine sample.",
  "Run contrast script; inspect rendered text samples on 5 screens with high contrast off/on.",
  "27/27 pairs PASS at stated thresholds; measured ratios match data/contrast-results.json; no rendered text pair below 4.5:1 (3:1 large/UI).", "automated + manual", "P0", "Host; PC; Deck")
t("TC-A11Y-002", "REQ-026", "HUE-01..07; TONE-01..03; WEAVE-01..03", "Colourblind", "Screenshot set of all hue cards, tone badges, weave patches, seals and bay states.",
  "Apply protanopia, deuteranopia and tritanopia simulation; ask a tester to distinguish every item by icon/pattern/name only.",
  "All 7 hues, 3 tones, 3 weaves, 3 seals and 6 bay states distinguished with colour removed; no meaning lost; icons/patterns readable at 64 px.", "manual", "P0")
t("TC-A11Y-003", "REQ-026", "DM-001..DM-024; SCR-WORLD-01", "Non-colour signals", "Gameplay session with a greyscale filter or colourblind simulation.",
  "Complete LVL-02-01 and LVL-04-01; identify clues, tones, weave, rift arrows, anchors and seals without hue.",
  "Every puzzle solved using icon/pattern/name/caption; no colour-only state; reward steps readable by glyph/pitch/caption.", "manual", "P1")
t("TC-A11Y-004", "REQ-028", "Full game", "Sound-off playthrough", "Mute ON; captions ON; save at start.",
  "Complete all 28 paintings (or a scripted full-content playthrough) with sound off; verify endings A/B/C and all Echoes/Keepsakes.",
  "Full completion achieved with sound off; no critical cue missing a visual/caption substitute; all achievements/endings/records identical to sound-on run.", "manual", "P0")
t("TC-A11Y-005", "REQ-029", "SCR-UI-ALL", "Text scaling", "Text scale 100%, 125%, 150%; 5 resolutions.",
  "Capture all 24 screens at 150% on 1280×720, 1280×800, 1920×1080, 2560×1080 and 3840×2160.",
  "No clipped, overlapping or off-screen text; clues and captions fully readable; body ≥ 150% of 28 px; 100% and 125% also pass.", "manual", "P0")
t("TC-A11Y-006", "REQ-029", "SCR-UI-ALL", "Text scaling actions", "150% text on the smallest supported window 1280×720.",
  "Navigate every screen and complete a painting, mixing, hint, Journal, settings, choice and credits.",
  "Every action remains reachable via scroll/reflow; no button covered; focus ring visible; no truncated critical instruction.", "manual", "P1")
t("TC-A11Y-007", "REQ-027", "Full game", "Reduced motion", "Reduced Motion ON.",
  "Play LVL-01-01, LVL-01-02, LVL-02-01 and LVL-04-01 with reduced motion; inspect all transitions, popups, VFX and ending A.",
  "No shake, zoom, parallax, drift, bounce, portal push or particle motion; static alternatives carry all information; ending readable; no discomfort reported by testers.", "manual", "P0")
t("TC-A11Y-008", "REQ-029", "SCR-UI-ALL; SCR-RESTORE-01; SCR-WORLD-01", "High contrast", "High Contrast ON; lowered room lighting and bright lighting.",
  "Inspect all screens, clue cards, bay outlines, anchors, focus rings and error text in both lighting conditions.",
  "5 px outlines visible; paper texture removed behind text; contrast pairs still pass; no element lost or obscured; focus and selected states distinct.", "manual", "P1")
t("TC-A11Y-009", "REQ-030", "Full game", "Keyboard only", "Keyboard only; mouse disconnected/ignored.",
  "From splash complete tutorial painting, mix a 3-vial tone, open Hint, visit Journal, change Settings, complete one memory world, reach Main Menu.",
  "Complete flow without mouse; logical tab/arrow order; visible focus at all times; no focus trap; Esc closes top overlay; Shift+Tab reverse works.", "manual", "P0")
t("TC-A11Y-010", "REQ-016, REQ-030", "Full game", "Gamepad only", "XInput gamepad; keyboard/mouse ignored.",
  "Complete LVL-01-01, LVL-01-02, LVL-02-01 and one rift painting using gamepad; open every menu; remap one action.",
  "All actions and screens complete on gamepad; control glyphs match device; remap persists; no mouse-only or keyboard-only interaction exists.", "manual", "P0")
t("TC-A11Y-011", "REQ-030, REQ-011", "CTRL-06, 08, 09, 12; Settings", "Hold-free input", "Hold-free ON; keyboard and gamepad tested.",
  "Complete LVL-01-01, LVL-01-02, LVL-02-01 and a rift painting using only press/release or press-once gestures.",
  "All bays, anchors and rifts completable; same Chroma, seals and time estimates within tolerance; no hold longer than 100 ms required.", "manual", "P1")
t("TC-A11Y-012", "REQ-030", "SCR-UI-ALL", "Screen reader", "Platform screen reader / OS accessibility bridge enabled; labels built.",
  "Run screen-reader pass on Main Menu, Wall, Restoration HUD, Mix, Hint, Clue, Settings, Anchor, Choice, Error, Complete.",
  "Every interactive element exposes label, role, value and state; changing tab/slider/toggle/result announced; focus order follows visual order; no unlabelled icon button.", "manual", "P1")
t("TC-A11Y-013", "REQ-031", "VFX-*; COL-03..06; SCR-ENDING-01", "Photosensitivity", "All VFX and reward sequences captured at 60 fps.",
  "Frame-by-frame review; measure full-screen luminance transitions >10% and count per second across every sequence.",
  "Never more than 3 luminance flashes per second; no full-screen white flash; glow covers ≤35% screen at peak; endings slow/fade only.", "manual + automated", "P0")
t("TC-A11Y-014", "REQ-015, REQ-027, REQ-028", "LVL-01-01 tutorial T1–T12", "Accessible tutorial", "Fresh save; test standard, sound-off, reduced-motion and 150% text runs.",
  "Complete tutorial in each mode; skip at T4; replay from Pause and Settings; repeat with keyboard and gamepad.",
  "All 12 steps clear in every mode; captions replace audio; reduced motion static prompts; 150% text fits; skip/replay works; no forced hold.", "manual", "P0")
t("TC-A11Y-015", "REQ-040, REQ-024", "Localization keys; fonts", "Localization workflow", "Build with key extraction report and pseudo-localization table.",
  "Run key extraction checklist; check every visible string resolves to a key; verify fonts/glyphs; run +35% pseudo-localization on all screens.",
  "No hard-coded visible strings except debug; no missing keys/glyphs; English text renders in Fraunces/Atkinson; +35% test passes without lost actions; no baked text except logo.", "automated + manual", "P1")

# ---------------- SAVE 001..006
t("TC-SAVE-001", "REQ-023", "SYS-008", "Save triggers", "Mid-painting and memory-world save.",
  "Perform each save trigger (bay layer, bay restore, awakening, anchor, Echo, Focus, beat, purchase, ending, settings, pause return, focus loss); kill process after each.",
  "All listed state changes persist after relaunch; debounce ≤250 ms; no duplicate awards; settings persist separately.", "automated", "P0")
t("TC-SAVE-002", "REQ-023", "SYS-008", "Atomic write", "Automated harness injecting failure between temp write, backup move and replace.",
  "Kill process at each of 6 write steps 10 times; relaunch and load.",
  "Either the old complete save or the new complete save loads; never a half-written JSON; backup exists; no progress beyond the last committed layer lost.", "automated", "P0")
t("TC-SAVE-003", "REQ-023", "SYS-008; SCR-ERROR-01", "Corruption recovery", "Prepare valid save, corrupt main, valid backup, then corrupt both.",
  "Launch with (a) corrupt main + valid backup, (b) valid main, (c) both corrupt, (d) save.json missing on first run.",
  "(a) loads backup and shows recovery toast, corrupt file preserved; (b) loads main; (c) shows SCR-ERROR-01 with New Story/Quit and preserves corrupt copy; (d) starts clean setup without error.", "automated + manual", "P0")
t("TC-SAVE-004", "REQ-023", "SYS-008; SaveMigrator", "Migration", "Fixtures for old schema versions and v1 current save.",
  "Load each fixture; run migrations sequentially; save and reload; test unknown newer version.",
  "Fixtures migrate to v1 with expected fields and no data loss; idempotent on second load; newer unknown version is refused safely with backup guidance, not silently overwritten.", "automated", "P1")
t("TC-SAVE-005", "REQ-023, REQ-025", "SYS-008; SCR-PAUSE-01", "Lifecycle", "In Restoration mid-bay and in Memory World mid-anchor; Steam Deck suspend/resume.",
  "Alt-tab 10 times; pause/unpause; lock Windows session; Deck sleep/resume during hold and during popup; disconnect gamepad.",
  "World pauses safely; hold is released without completing; progress persisted; returning shows Pause or resumes cleanly; no corrupted audio, stuck VFX or lost anchor.", "manual", "P0")
t("TC-SAVE-006", "REQ-023", "SCR-ERROR-01; SYS-008", "Storage failure", "Read-only save folder or disk-full simulation.",
  "Trigger save; observe error popup; choose Continue Without Saving; later Retry when space is restored.",
  "Plain-language popup, no raw error; last good save safe; session continues; Retry succeeds and writes current state; no silent loss or crash.", "manual + automated", "P1")

# ---------------- PERF 001..004
t("TC-PERF-001", "REQ-036", "SYS-001..013", "Performance", "Windows minimum PC and Steam Deck builds; 3 representative scenes (Studio, LVL-04-06 Restoration, Memory World).",
  "Capture 5-minute Profiler/Frame Debugger sessions; measure FPS, frame-time spikes, draw calls and main-thread cost.",
  "60 FPS target and never below 30 FPS; draw calls ≤180 (≤220 recommended PC); no frame spike >33 ms during normal play after load.", "manual", "P1")
t("TC-PERF-002", "REQ-036", "Build artifact", "Performance budgets", "Release builds on min PC, recommended PC and Deck.",
  "Measure cold start, painting load, memory-world load, working memory, texture/audio memory and installed build size.",
  "Within budgets: cold start ≤8 s Deck / ≤6 s min PC; painting load ≤2.0 s Deck; world ≤1.5 s; memory ≤1.8 GB Deck / ≤2.0 GB min PC; build ≤4.0 GB.", "manual", "P1")
t("TC-PERF-003", "REQ-036", "30-minute soak", "Soak", "One continuous 30-minute session hitting every screen and memory world.",
  "Run automated soak script with input replay; sample memory, FPS, audio voices and object counts every 30 s; inspect logs.",
  "No memory leak (plateau ±5% after minute 5), stable FPS ≥50 avg on Deck, no growing audio voices/particles, no errors, save intact.", "automated + manual", "P1")
t("TC-PERF-004", "REQ-036, REQ-020", "SYS-006 CanvasMaskPainter", "Input/allocations", "LVL-04-06 canvas with 9 bays; Profiler recording.",
  "Hold-drag brush for 10 s across bay masks; measure input-to-visible-feedback latency and GC allocations per frame.",
  "Feedback starts ≤100 ms; gameplay GC allocation ≤64 B/frame; mask painting causes no GC spikes >1 KB; CPU frame time stays under budget.", "automated", "P1")

# ---------------- NAR 001..004
t("TC-NAR-001", "REQ-012, REQ-034", "STB-001..STB-061; SCR-STORY-01", "Narrative", "All story beats reachable in a debug script or playthrough.",
  "Display all 61 beats; check lines, speaker, portrait, skip, replay, return to caller.",
  "61 beats exist; each ≤2 lines; every beat skippable and replayable; reward beats grant reward before beat and never rely on watching; no text overflow at 150%.", "manual + automated", "P1")
t("TC-NAR-002", "REQ-034", "STB-001..STB-061; MB-1..4", "Narrative continuity", "Story script and Journal.",
  "Walk chapters in order; check each mystery box planted, recalled and answered in listed beats; check Echo notes do not spoil later answers.",
  "All four mystery boxes complete; no contradiction of world rules; no Echo note reveals a later-chapter answer early.", "manual", "P1")
t("TC-NAR-003", "REQ-013, REQ-034", "END-A/B/C; SCR-ENDING-01", "Endings", "Three save states: baseline, all Keepsakes/Marginalia.",
  "Complete A, B; complete C; check C locked copy on baseline; check all three ending texts and ‘not true ending’ framing.",
  "All three endings complete, warm and consistent with world rules; C only when conditions met; no shaming copy; no ending framed as the only right choice; ending stamps recorded.", "manual", "P1")
t("TC-NAR-004", "REQ-012, REQ-040, REQ-037", "All strings", "Narrative localization/ethics", "Build with string dump.",
  "Review every displayed string for guilt/shame/scolding/over-promising; check localization keys and no baked text; check privacy.",
  "No guilt, shame, fake urgency, guaranteed-retention/revenue claim or manipulative copy; every displayed string has a key; only logo contains baked lettering.", "manual + automated", "P1")

# ---------------- PT 001..003
t("TC-PT-001", "REQ-001, REQ-035", "Round 1 prototype; LVL-01-01, LVL-01-02, compressed LVL-02-01", "Prototype playtest", "Prototype build ready; 5 target players consented; moderator script.",
  "Run 30–40 min moderated session per §5; collect comprehension, enjoyment, fairness, continue intent, timings, hints, wrong actions, crashes.",
  "PASS thresholds: ≥4/5 understand each painting unaided; ≥4/5 explain hue+tone rule; ≥4/5 want more; median enjoyment ≥4; median fairness ≥4; zero crashes/P0. Current: HOLD.", "manual", "P0")
t("TC-PT-002", "REQ-020, REQ-012, REQ-017", "Round 2 vertical slice; Chapter 1 + LVL-02-01 + one memory world", "Vertical-slice playtest", "Vertical slice build; 5–8 players + at least 2 accessibility/low-skill testers.",
  "Run 60–75 min session; test chapter arc, repetition comfort, Echo discovery, studio purchase, story comprehension, sound-off/reduced-motion paths.",
  "≥4/5 enjoy chapter and want Chapter 2; median fairness ≥4; repetition comfort ≥4/5; no P0/P1 blockers; accessibility testers complete with the same content; fix list recorded.", "manual", "P1")
t("TC-PT-003", "REQ-001..REQ-040", "Failed-threshold fixes", "Re-test", "Any failed Gate 4 or Round 2 threshold.",
  "Apply design fix from Decision Log; re-test with at least 3 new or returning players; record before/after.",
  "Failed threshold now met by the re-test threshold or a documented DEC decision; no untested fix ships; evidence stored with build/date.", "manual", "P1")

# ---------------- RELEASE 001..004
t("TC-RELEASE-001", "REQ-038", "POL-001..POL-008; AST-STORE-001..006", "Release policy", "Release candidate build and store page draft.",
  "Review every POL row, its source/date and conservative value; verify Steam capsules, screenshots, trailer and descriptions match real gameplay and current limits.",
  "All POL rows current before submission; store assets exact sizes and truthful; no misleading screenshots; policy owner sign-off recorded; verify current platform policy.", "manual", "P1")
t("TC-RELEASE-002", "REQ-038", "Licence register; IP checklist", "Release legal", "Final asset/package list and credit names.",
  "Audit fonts, Unity packages, 3D/2D/audio assets and generated content against the licence register and IP clearance checklist.",
  "Every third-party item has a source, licence and proof; no unlicensed or copied asset; title/character/trademark search either cleared or HOLD-listed with owner and date before launch.", "manual", "P1")
t("TC-RELEASE-003", "REQ-037, REQ-039", "Runtime network calls; logs; save", "Privacy/offline", "Release build; packet capture and log inspection.",
  "Run the game offline and online; capture network traffic; inspect logs, save file and permissions; verify no ads/IAP/telemetry/notification SDK or endpoints.",
  "Zero runtime network calls or endpoints; no PII in save/logs; no ads/IAP/analytics/notification code paths; game fully playable with network disabled.", "automated + manual", "P0")
t("TC-RELEASE-004", "REQ-038", "Release build; full deliverable set", "Release gate", "Release candidate and final manifest.",
  "Run all validators, smoke list, save/perf/a11y suites, ethics audit check; confirm no TEMP-ASSET, no debug menu, no open P0/P1, all deliverables Written or N/A.",
  "All gate criteria met with evidence; otherwise release recorded HOLD with exact unmet items and owners. Current: HOLD — verification pending (no Unity build).", "manual", "P0")

AREA_ORDER = ["Menu/navigation", "Layout", "Layout/targets", "Popup stacking", "Settings", "Overlay layout", "Main Menu", "Input", "Localization layout", "Locked/completed states", "Core gameplay", "Colour Laboratory", "Double-wash", "Rift", "Hints", "Hints/assist", "Tutorial", "Memory world", "Deterministic replay", "Undo/reset", "Edge cases", "Endings", "Content validation", "Canonical replay", "Unlocks", "Chapter rewards", "Story binding", "Ending C unlock", "Journal", "Post-ending", "Build validator", "Release strip", "Economy", "Economy simulation", "Characters", "Animation", "Animation/buttons", "VFX", "Reduced motion", "Ambient loops", "Combo/reward", "Audio SFX", "Audio pitch/timing", "Music", "Audio mix", "Sound-off", "Audio quality", "Contrast", "Colourblind", "Non-colour signals", "Sound-off playthrough", "Text scaling", "Text scaling actions", "High contrast", "Keyboard only", "Gamepad only", "Hold-free input", "Screen reader", "Photosensitivity", "Accessible tutorial", "Localization workflow", "Save triggers", "Atomic write", "Corruption recovery", "Migration", "Lifecycle", "Storage failure", "Performance", "Performance budgets", "Soak", "Input/allocations", "Narrative", "Narrative continuity", "Narrative localization/ethics", "Prototype playtest", "Vertical-slice playtest", "Re-test", "Release policy", "Release legal", "Privacy/offline", "Release gate"]


def main():
    L = []
    L.append("# Test Notes, Playtest Protocol and Gate Status")
    L.append("")
    L.append("Owner: `modules/qa-and-playtesting.md`; Gate definitions and prototype pass thresholds are owned by `references/quality-gates-and-validation.md`; traceability is in `registers/traceability.csv`; requirements are in `registers/requirements.md`.")
    L.append("")
    L.append("## 1. Test approach and evidence status")
    L.append("")
    L.append("- **Test case count:** " + str(len(TC)) + " test cases (`TC-*`) covering UI/navigation, core rules, content validation, economy, characters, animation, audio, accessibility, save/lifecycle, performance, narrative, playtests and release. Each case lists linked requirement IDs, entity IDs, preconditions, steps, expected result, type and priority.")
    L.append("- **Automated (host, runnable now):** `python tools/validate_package.py`, `python tools/replay_paintings.py`, `python tools/simulate_economy.py`, `python tools/check_contrast.py`. Results are recorded in `tools/validation_result.txt`, `tools/economy_sim_results.json` and `data/contrast-results.json`. These are design-data checks, **not** Unity runtime tests.")
    L.append("- **Automated (Unity, HOLD):** EditMode domain tests for `SYS-004/005/009`, PlayMode smoke for scene flow, save migration fixtures, input replay and performance benchmarks. No Unity project or build exists yet, so no Unity test has been executed; nothing in this file claims a runtime test passed.")
    L.append("- **Manual (HOLD):** feel, audio balance, animation polish, tutorial clarity, visual accessibility, store assets, device compatibility and playtests.")
    L.append("- **Evidence rule:** every run log records build version, device class, OS/SteamOS, date, tester code (no personal data) and result artifact path. The evidence log in §8 is empty of runtime evidence by design and states HOLD.")
    L.append("")
    L.append("## 2. Test cases")
    L.append("")
    L.append("| TC ID | REQ ID(s) | Entity IDs | Area | Preconditions | Steps | Expected result | Type | Priority | Platform(s) |")
    L.append("|---|---|---|---|---|---|---|---|---|---|")
    for c in TC:
        typ = "both" if "+" in c["typ"] else c["typ"]
        L.append("| `" + "` | `".join([c["tc"], c["reqs"], c["ents"], c["area"], c["pre"], c["steps"], c["exp"], typ, c["prio"], c["plat"]]) + "` |")
    L.append("")
    L.append("### Coverage map")
    L.append("")
    L.append("| Area | Test IDs | Notes |")
    L.append("|---|---|---|")
    L.append("| Menu, navigation and UI | `TC-UI-001..014` | 24 screens, back stack, popups, debounce, layout matrix, settings, remap, locked states, pseudo-localization |")
    L.append("| Core gameplay, objects and tutorial | `TC-CORE-001..024` | Every layer, recipe, tone, double-wash, rift, hint, assist, tutorial, anchor/Echo/Thread, undo/reset, edge cases |")
    L.append("| Content, story and endings | `TC-CONT-001..010`, `TC-NAR-001..004` | 28 paintings, canonical replay, unlocks, bonuses, journal, Ending C, strip/validator, 61 beats, mystery boxes, three endings |")
    L.append("| Economy | `TC-ECO-001..006`, `TC-CONT-004` | All sources/sinks, idempotency, purchases, malformed saves, 30,000-run simulator |")
    L.append("| Characters, animation and audio | `TC-CHAR-001..004`, `TC-ANM-001..006`, `TC-AUD-001..006` | 88 animations, 40 SFX bases/78 variants, 15 music outputs, 8 haptics, sound-off, reduced motion |")
    L.append("| Accessibility | `TC-A11Y-001..015` | Contrast 27 pairs, colourblind, sound-off, reduced motion, 150% text, high contrast, keyboard, gamepad, hold-free, screen reader, photosensitivity, captions, tutorial, localisation |")
    L.append("| Save, performance and lifecycle | `TC-SAVE-001..006`, `TC-PERF-001..004` | Autosave triggers, kill mid-write, corruption/backup, migration, alt-tab/Deck suspend, storage failure, budgets, soak |")
    L.append("| Playtests and release | `TC-PT-001..003`, `TC-RELEASE-001..004` | Two playtest rounds, re-test rule, policy/store, licences/IP, offline privacy, release gate |")
    L.append("")
    L.append("**Simulators:** economy = 10,000 runs × 3 cohorts (`tools/simulate_economy.py`; PASS — 0 blocked story, 0 negative balances). Ad simulator = `N/A — no ads exist` (DEC-004). Retention/daily simulator = `N/A — no daily loop`.")
    L.append("")
    L.append("## 3. Test techniques and automation")
    L.append("")
    L.append("- **Techniques:** requirement-based cases; boundary analysis (vial counts 0/1/2/3/4, bay progress 599/600 ms, Chroma 0/cost/cap, 20-step undo, 3/5 wrong-action thresholds, Ending C 0/4 and 4/4 Keepsakes); state-transition tests for bay/painting/world flow; decision tables for pigment recipes, tones, double-wash and rift order; negative/error-path tests; exploratory charters (“break the Mix overlay”, “play 30 minutes muted on Deck”, “finish Ending C from a minimal save”, “read every screen at 150%”); compatibility matrix and 30-minute soak.")
    L.append("- **Automated:** host validators/replay/economy/contrast (runnable now); Unity EditMode for domain rules, PlayMode for flows, canonical replay runner in-engine, save migration fixtures, input replay, performance benchmarks. Test doubles for input and audio may be used; no test fakes a gameplay outcome.")
    L.append("- **Manual:** feel, audio balance, animation polish, tutorial clarity, visual accessibility, photosensitivity frame review, store assets, device compatibility and playtests.")
    L.append("- **Device matrix:** Windows PC minimum (GTX 1050 / Ryzen 3 1200 / 8 GB RAM / 1080p60), recommended (GTX 1660 / Ryzen 5 3600 / 16 GB), high (RTX 3060 / 1440p60); Steam Deck LCD and OLED (1280×800, SteamOS 3.x, gamepad); 5-resolution layout matrix from `screens-and-ui.md` §6. At least 3 physical device classes; both PC and Deck smoke required on every release candidate.")
    L.append("")
    L.append("## 4. Prototype scope, placeholder list and build plan")
    L.append("")
    L.append("**Smallest useful prototype (Gate 4):** Unity 6000.3.30f1 LTS / URP greybox build with three restoration units and placeholder art: `LVL-01-01` Harbor at Low Tide (clean, two-vial mix, mend, paint, enter simple memory diorama with Mend Anchor, Colour Anchor, optional Echo, Memory Focus and Thread), `LVL-01-02` The Unfinished Portrait (overpaint scrape + hidden clue), and a compressed `LVL-02-01` Orchard in First Frost (Pale/Deep third-vial tone; 2–3 bays are enough for the test). Include real rules, bay state machine, pigment validation, hints, undo, reset, pause, save/load, keyboard/mouse and gamepad, and a greybox 3D Elio capsule on Z=0 in front of a flat backdrop. Do not build final art, store, economy UI beyond a raw Chroma counter, localization pipeline, analytics or ending content.")
    L.append("")
    L.append("| Placeholder ID | Replaces | Prototype temporary stand-in | Replacement plan |")
    L.append("|---|---|---|---|")
    placeholders = [
        ("TEMP-ASSET-001", "Elio 3D model", "Capsule with apron-colour band on Z=0 plane", "Replace with AST-MESH-001 before vertical slice; final art before beta"),
        ("TEMP-ASSET-002", "Studio + memory backdrops", "Flat coloured quads with parallax placeholder rectangles", "Replace with AST-ENV-001..020 as chapter art lands"),
        ("TEMP-ASSET-003", "Damaged/restored paintings", "512×288 coloured blockout with labelled bays (runtime text on debug quad only)", "Replace with AST-ART-001..004 `-B/-R` before playtest 2"),
        ("TEMP-ASSET-004", "Bay masks and hit regions", "Debug polygon outlines with per-layer colour coding", "Keep until final masks per painting; masks are data, not shipping art"),
        ("TEMP-ASSET-005", "Pigment vials and hue cards", "Coloured cylinders + text labels", "Replace with AST-OBJ-001..016"),
        ("TEMP-ASSET-006", "Mix UI", "Unity default panels skinned with flat colours", "Replace with AST-UI-006/007/032/033 + tokens in screens-and-ui.md"),
        ("TEMP-ASSET-007", "Anchor markers / world props", "Billboard diamonds + cubes", "Replace with AST-UI-034/035 and AST-MESH-009"),
        ("TEMP-ASSET-008", "Portraits", "Initials on a parchment quad", "Replace with AST-CHAR-006..010"),
        ("TEMP-ASSET-009", "VFX", "Colour flashes / basic particle prefab (no >3 flashes/s)", "Replace with AST-VFX-001..012"),
        ("TEMP-ASSET-010", "Audio", "Simple soft sine/chime placeholders from generated tones", "Replace with SFX-GP/UI/CH and MUS outputs from asset-engine.md"),
        ("TEMP-ASSET-011", "Buttons/icons", "Text buttons and Unicode symbols", "Replace with AST-UI-001..037"),
        ("TEMP-ASSET-012", "Memory world floor/set", "Grey floor strip + 3 prop cubes", "Replace with chapter memory-world layers and props"),
    ]
    for p in placeholders:
        L.append("| `" + "` | `".join(p) + "` |")
    L.append("")
    L.append("**Placeholder rule:** prototype placeholders carry only these `TEMP-ASSET` IDs in the prototype scene and `test-notes.md`; they never enter `data/asset-register.csv` or `asset-engine.md`. Before beta every one must be replaced; `TC-CONT-010` fails a release build that references any `TEMP-ASSET`.")
    L.append("")
    L.append("## 5. Playtest protocol")
    L.append("")
    L.append("**Round 1 — Prototype (Gate 4), 5 target players.** Participants match the Player Needs Profile: cozy-puzzle/story players aged 10+ (minors with guardian consent and age-appropriate assent, adults with written consent), including at least 1 low-skill or accessibility tester. Sessions are 30–40 minutes, one-to-one, moderated; no personal data stored in notes; no recording of minors without guardian consent. Tasks: (1) first 30 seconds — find how to start a painting; (2) play tutorial `LVL-01-01` with think-aloud; (3) play `LVL-01-02` silently (observe overpaint discovery); (4) play the compressed `LVL-02-01` (observe Pale/Deep tone); (5) deliberately make one Clouded mix and open one Hint; (6) finish a painting and react to the summary; (7) open Settings, mute sound and complete one bay sound-off. Observe: task success, time to first meaningful action, hints used, Clouded mixes, wrong tools, confusion points, stopping behaviour, whether they can explain the hue+tone rule.")
    L.append("")
    L.append("**Round 1 pass test (from `references/quality-gates-and-validation.md`; thresholds ASM):**")
    L.append("")
    L.append("| Criterion | Pass threshold | Result |")
    L.append("|---|---|---|")
    L.append("| Understand the goal of each prototype painting unaided | At least 4 of 5 | `HOLD — awaiting prototype test results` (`OQ-009`) |")
    L.append("| Can explain unprompted that a hue = two base pigments and a tone adds a third vial | At least 4 of 5 | `HOLD` |")
    L.append("| Want to restore another painting | At least 4 of 5 | `HOLD` |")
    L.append("| Median enjoyment (1–5) | At least 4 | `HOLD` |")
    L.append("| Median perceived fairness (1–5) | At least 4 | `HOLD` |")
    L.append("| Crashes, P0 blockers | None | `HOLD` |")
    L.append("| Median time per prototype painting (ASM-016) | 6–13 minutes; no painting over 1.5× target without a recorded fix | `HOLD` |")
    L.append("")
    L.append("**Round 2 — Vertical slice, 5–8 players + at least 2 accessibility/low-skill testers.** 60–75 minute sessions after Chapters 1 and 2 are content-complete. Tasks: play Chapter 1 arc (or 4 paintings + one memory world each), buy one studio restoration, discover one optional Echo, complete `LVL-02-01`, optionally toggle reduced motion/sound off. Measures: chapter enjoyment (median ≥4), want-to-play Chapter 2 (≥4/5), repetition comfort (≥4/5), fairness (median ≥4), Echo discovery rate, time per painting vs target, tutorial clarity, accessibility task completion parity, P0/P1 count. Any failed threshold gets a design fix in the Decision Log and a re-test with at least 3 new or returning testers (`TC-PT-003`) before content scale-up.")
    L.append("")
    L.append("## 6. Gate 4 and Gate 6 status")
    L.append("")
    L.append("| Gate | Status | Evidence | What moves it forward |")
    L.append("|---|---|---|---|")
    L.append("| Gate 4 — Prototype | **`HOLD — awaiting prototype test results`** (`OQ-009`) | No prototype build or playtest has been run. Design protocol, pass thresholds, tasks, measures and placeholder list are complete in this file. | Build the greybox prototype per §4, run Round 1 with 5 target players, record results in §8 and `tools/` reports, then mark PASS / REVISE / HOLD / CANCEL. |")
    L.append("| Gate 6 — Release readiness | **`HOLD — verification pending`** (`OQ-010`) | No Unity project, build, automated Unity test run, device performance run, 30-minute soak, full accessibility pass, store assets, IP/trademark clearance or privacy policy publication exists. | Execute the milestones in `release-legal.md` §2.4, close `OQ-001..012`, run all P0/P1 suites, complete legal/rating/licence review, then re-audit Gate 6. |")
    L.append("")
    L.append("**No fabrication:** no component, playtest, build, policy, safety or performance claim in this package is marked verified unless a host tool actually ran. Host-side checks that ran on 2026-12-30 are listed in `PROGRESS.md` and `tools/validation_result.txt`.")
    L.append("")
    L.append("## 7. Regression smoke list (run on every build)")
    L.append("")
    L.append("| # | Test ID | Why P0 |")
    L.append("|---|---|---|")
    smoke = ["TC-UI-001", "TC-UI-003", "TC-UI-004", "TC-CORE-001", "TC-CORE-006", "TC-CORE-008", "TC-CORE-010", "TC-CORE-019", "TC-CORE-020", "TC-CORE-022", "TC-SAVE-001", "TC-SAVE-003", "TC-A11Y-004", "TC-CONT-010"]
    for i, sid in enumerate(smoke, start=1):
        L.append(f"| {i} | `{sid}` | Core flow, save safety, input rule, sound-off or release-strip blocker |")
    L.append("")
    L.append("## 8. Evidence log")
    L.append("")
    L.append("| Date | Build / commit | Device / OS | Test IDs | Result | Evidence file |")
    L.append("|---|---|---|---|---|---|")
    L.append("| 2026-12-30 | Design package (no Unity build) | Host Windows 10, Python 3 | `TC-CONT-001/002`, `TC-ECO-006`, `TC-A11Y-001`, package validator | Host design checks only; see `PROGRESS.md` and `tools/validation_result.txt` | `tools/validation_result.txt`, `data/economy-sim-results.json`, `data/contrast-results.json` |")
    L.append("| — | No build yet | — | `TC-PT-001..003`, `TC-SAVE-*`, `TC-PERF-*`, `TC-CORE-*` runtime, `TC-UI-*` runtime, `TC-A11Y-*` runtime, `TC-AUD-*`, `TC-ANM-*`, `TC-RELEASE-*` | **HOLD** — not executed | — |")
    L.append("")
    L.append("## 9. Acceptance checklist")
    L.append("")
    L.append("- [x] Every requirement (`REQ-001..040`) has priority, acceptance criterion and verification method and at least one linked test.")
    L.append("- [x] Coverage meets the Standard preset: core requirements and every ID family resolve in `registers/traceability.csv`.")
    L.append("- [x] Every applicable test area has actual test cases with steps and expected results (" + str(len(TC)) + " cases).")
    L.append("- [x] Simulators have explicit pass criteria and run counts: economy 10,000 × 3 cohorts PASS; ads N/A — no ads.")
    L.append("- [x] Playtest rounds, participants, tasks, measures, privacy and iteration rules are set.")
    L.append("- [x] Device matrix and evidence storage are defined.")
    L.append("- [x] Regression smoke list (14 P0 cases) exists.")
    L.append("- [x] Gate 4 and Gate 6 are honestly recorded `HOLD` with open questions, not claimed PASS.")
    L.append("")
    L.append("**Compliance note:** This file implements `modules/qa-and-playtesting.md` at Standard depth. Host-side checks executed for this package are design-data validation, canonical sample replay, economy simulation and contrast measurement only; no Unity runtime, feel, device or playtest evidence exists yet.")
    (DOCS / "test-notes.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    print("test-notes.md written:", len(L), "lines;", len(TC), "test cases")


if __name__ == "__main__":
    main()
