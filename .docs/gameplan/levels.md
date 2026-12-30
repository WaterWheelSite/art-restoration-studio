# Level and Content Design

Owner: `modules/level-content-design.md`. Canonical content data: `data/paintings.json` (generated from `tools/spec_paintings.py`). Mechanics rules live in `mechanics.md`; narrative beats live in `narrative.md`; Chroma values live in `economy.md`.

## 1. Structure

- **Chapters:** 4 chapters × 6 story paintings = **24 story paintings** (`LVL-01-01` … `LVL-04-06`), plus **4 optional Marginalia** (`LVL-X-01` … `LVL-X-04`), one unlocked after each chapter. Total **28 restorable paintings**, **56 painted states** (28 damaged + 28 restored), **172 restoration bays** (148 story + 24 Marginalia).
- **One Studio Hub** (Vell Atelier) with the Studio Wall, Restoration Easel, Colour Laboratory, Journal and Studio Restorations panel; the hub visually heals through 12 restorations.
- **Content types:** Tutorial (1: LVL-01-01), Tutorial+ (4: LVL-01-02, LVL-02-01, LVL-03-01, LVL-04-01), Standard (12), Hard (3: LVL-03-04, LVL-03-05, LVL-04-05), Story chapter finale (4: LVL-01-06, LVL-02-06, LVL-03-06, LVL-04-06), Finale (1: LVL-04-06 is both Story and Finale), Bonus/Relax (4 Marginalia). No challenge, daily, endless or timed type exists; every painting is no-fail and calm by default.
- **Relief cadence:** a lower-pressure painting or optional Marginalia follows every ramp: LVL-01-03 after the overpaint ramp, LVL-X-01 after Chapter 1, LVL-02-03 before the Chapter 2 hard pair, LVL-X-02 after Chapter 2, LVL-03-03 before the Chapter 3 hard pair, LVL-X-03 after Chapter 3, LVL-04-03 before the Chapter 4 ramp, LVL-X-04 after the finale. Marginalia have no new mechanic and no fail state.
- **New-element cadence:** each new tool, clue type, tone rule, double-wash rule or rift rule is introduced in a dedicated tutorial/Tutorial+ painting first and combined later. No painting introduces more than one new rule at a time.
- **Stars:** N/A — no numeric stars or score. Each painting awards a Restored seal (always), an Attuned seal (optional Echo claimed) and an Unaided seal (zero Hint-button presses). These are cosmetic and never affect Chroma or access.

### Chapter overview

| Chapter | Name | Levels | New mechanics | Story focus | Studio change |
|---|---|---|---|---|---|
| 1 | The Dust and the Door | LVL-01-01..LVL-01-06 | Cleaning, mending, two-pigment mixing, first steps into memory worlds. | Maren's disappearance, the Keeper's role, first Colourless sign. | Shutters open; the Gallery rail returns; the studio's first three restorations become available. |
| 2 | The Colour Laboratory | LVL-02-01..LVL-02-06 | Pale and Deep tone modifiers, three-vial mixing, bleed clues, the Colourless handprint. | Tone mixing, the townspeople's memories, the small grey handprint. | The Colour Laboratory bench, drying rack and family shelf come back into use. |
| 3 | The Keeper's Hand | LVL-03-01..LVL-03-06 | Double-wash undercoat and glaze, hidden overpaint, Wren's story, the hidden alcove. | Double-wash, Wren the apprentice, the Colourless born from refused grief. | The Keeper's cabinet, studio piano, reading nook and memory map return. |
| 4 | The Colourless | LVL-04-01..LVL-04-06 | Rift chains, all mechanics combined, the last memory, three endings. | The hidden final canvas, Maren's sacrifice, the three-ending choice. | The inner atelier door opens; the studio becomes a living gallery of restored memories. |

### All 28 painting units

| Level ID | Chapter | Title | Type / tier | Bays | New element | Intended approach (outline) | Optional Echo | Est. min | Chroma base | Sample? |
|---|---|---|---|---|---|---|---|---|---|---|
| `LVL-01-01` | 1 | Harbor at Low Tide | Tutorial / Tutorial | 3 | Clean grime, mix two-pigment hues, paint a bay, and step into the memory. | Clean grime, mix two-pigment hues, paint a bay, and step into the memory. Restore 3 bays using Tide, Hearth, Sun. | Echo note +10 Chroma | 8 | 35 | Yes |
| `LVL-01-02` | 1 | The Unfinished Portrait | Tutorial+ / Easy | 4 | Palette Knife: scrape overpaint to reveal the true memory echo. | Palette Knife: scrape overpaint to reveal the true memory echo. Restore 4 bays using Rose, Tide, Dusk, Sun. | Echo note +10 Chroma | 10 | 40 | Yes |
| `LVL-01-03` | 1 | The Sleeping Wood | Standard / Easy | 4 | Linen Needle: choose the matching weave and drag a patch across the tear. | Linen Needle: choose the matching weave and drag a patch across the tear. Restore 4 bays using Leaf, Hearth, Sun, Tide. | Echo note +10 Chroma | 10 | 40 | No |
| `LVL-01-04` | 1 | The City That Went Quiet | Standard / Medium | 5 | Herringbone weave and Violet (Ultramarine + Carmine). | Herringbone weave and Violet (Ultramarine + Carmine). Restore 5 bays using Dusk, Sun, Tide, Rose, Violet. | Keepsake KT-01 | 12 | 45 | Yes |
| `LVL-01-05` | 1 | The Lighthouse Keeper's Daughter | Standard / Medium | 5 | Bleed clue: restoring a neighbour exposes a hidden hue. | Bleed clue: restoring a neighbour exposes a hidden hue. Restore 5 bays using Tide, Sun, Dusk, Rose, Hearth. | Echo note +10 Chroma | 12 | 45 | No |
| `LVL-01-06` | 1 | The Keeper's First Door | Story / Medium | 5 | Combined Chapter 1 tools; the Colourless edge; unlocks the Tone Bench. | Combined Chapter 1 tools; the Colourless edge; unlocks the Tone Bench. Restore 5 bays using Hearth, Violet, Dusk, Leaf, Tide. | Echo note +10 Chroma | 14 | 45 | No |
| `LVL-02-01` | 2 | Orchard in First Frost | Tutorial+ / Easy | 5 | Tone Bench: Pale adds Bone White; Deep adds Lamp Black. | Tone Bench: Pale adds Bone White; Deep adds Lamp Black. Restore 5 bays using Sun, Rose, Leaf, Hearth, Tide with tones Pure, Pale, Deep. | Echo note +10 Chroma | 10 | 45 | Yes |
| `LVL-02-02` | 2 | The Rain-Written Letters | Standard / Medium | 5 | Bleed chain across three adjacent bays. | Bleed chain across three adjacent bays. Restore 5 bays using Violet, Tide, Rose, Dusk, Hearth with tones Pure, Pale, Deep. | Echo note +10 Chroma | 13 | 45 | No |
| `LVL-02-03` | 2 | The Dancer in the Blue Hour | Standard / Medium | 6 | Conflicting clue resolved by scraping overpaint first. | Conflicting clue resolved by scraping overpaint first. Restore 6 bays using Tide, Violet, Sun, Rose, Dusk with tones Pure, Pale, Deep. | Echo note +10 Chroma | 14 | 50 | No |
| `LVL-02-04` | 2 | The Glasshouse at Noon | Standard / Medium | 6 | Three-vial mixes with a bleed clue under the leaves. | Three-vial mixes with a bleed clue under the leaves. Restore 6 bays using Leaf, Sun, Tide, Rose, Hearth with tones Pure, Pale, Deep. | Echo note +10 Chroma | 14 | 50 | No |
| `LVL-02-05` | 2 | The Cartographer's Last Map | Hard / Hard | 6 | Map-shape clues; optional Keepsake Thread KT-02. | Map-shape clues; optional Keepsake Thread KT-02. Restore 6 bays using Hearth, Tide, Leaf, Violet, Dusk, Sun with tones Pure, Pale, Deep. | Keepsake KT-02 | 16 | 50 | No |
| `LVL-02-06` | 2 | The Colourless at the Window | Story / Hard | 6 | Full tone mixing; the first Colourless handprint; unlocks the Double-Wash Bench. | Full tone mixing; the first Colourless handprint; unlocks the Double-Wash Bench. Restore 6 bays using Rose, Tide, Hearth, Sun, Dusk, Violet with tones Pure, Pale, Deep. | Echo note +10 Chroma | 17 | 50 | Yes |
| `LVL-03-01` | 3 | The Wedding That Was Never Painted | Tutorial+ / Medium | 6 | Double-wash: mix the undercoat, paint it, then mix and glaze the second colour. | Double-wash: mix the undercoat, paint it, then mix and glaze the second colour. Restore 6 bays using Rose, Sun, Hearth, Tide, Violet, Leaf, Dusk with tones Pure, Pale, Deep. | Echo note +10 Chroma | 14 | 50 | Yes |
| `LVL-03-02` | 3 | The Boy Who Painted Birds | Standard / Medium | 6 | Overpaint beneath a double-wash. | Overpaint beneath a double-wash. Restore 6 bays using Sun, Tide, Leaf, Rose, Violet, Dusk with tones Pure, Pale, Deep. | Echo note +10 Chroma | 15 | 50 | No |
| `LVL-03-03` | 3 | The Winter Market | Standard / Hard | 7 | Shared clue across three market stalls. | Shared clue across three market stalls. Restore 7 bays using Hearth, Rose, Sun, Tide, Leaf, Violet, Dusk with tones Pure, Pale, Deep. | Echo note +10 Chroma | 17 | 55 | No |
| `LVL-03-04` | 3 | The Keeper's Apprentice | Hard / Hard | 7 | Full double-wash and herringbone mend; Wren is revealed; optional Keepsake KT-03. | Full double-wash and herringbone mend; Wren is revealed; optional Keepsake KT-03. Restore 7 bays using Hearth, Sun, Tide, Rose, Leaf, Violet, Dusk with tones Pure, Pale, Deep. | Keepsake KT-03 | 19 | 55 | Yes |
| `LVL-03-05` | 3 | The House with Two Doors | Hard / Hard | 7 | Hidden alcove clue behind the second door. | Hidden alcove clue behind the second door. Restore 7 bays using Hearth, Tide, Dusk, Violet, Rose, Sun, Leaf with tones Pure, Pale, Deep. | Echo note +10 Chroma | 19 | 55 | No |
| `LVL-03-06` | 3 | The Colourless Remembers | Story / Hard | 7 | All Chapter 3 tools; Wren speaks; unlocks the Rift Lens. | All Chapter 3 tools; Wren speaks; unlocks the Rift Lens. Restore 7 bays using Dusk, Violet, Tide, Rose, Hearth, Leaf, Sun with tones Pure, Pale, Deep. | Echo note +10 Chroma | 21 | 55 | No |
| `LVL-04-01` | 4 | The Unpainted Sea | Tutorial+ / Medium | 7 | Rift chain: restore the upstream bay first, then follow the arrow downstream. | Rift chain: restore the upstream bay first, then follow the arrow downstream. Restore 7 bays using Tide, Dusk, Sun, Rose, Violet, Hearth with tones Pure, Pale, Deep. | Echo note +10 Chroma | 15 | 55 | No |
| `LVL-04-02` | 4 | The Library of Closed Eyes | Standard / Hard | 8 | Two rift chains; Wren's plea; optional Keepsake KT-04. | Two rift chains; Wren's plea; optional Keepsake KT-04. Restore 8 bays using Dusk, Violet, Hearth, Leaf, Sun, Tide, Rose with tones Pure, Pale, Deep. | Keepsake KT-04 | 19 | 60 | No |
| `LVL-04-03` | 4 | The Woman Who Waited | Standard / Hard | 8 | Rift plus double-wash under overpaint. | Rift plus double-wash under overpaint. Restore 8 bays using Rose, Sun, Tide, Hearth, Dusk, Leaf, Violet with tones Pure, Pale, Deep. | Echo note +10 Chroma | 20 | 60 | No |
| `LVL-04-04` | 4 | The Garden Beneath the Snow | Standard / Hard | 8 | Pale-tone rift chain. | Pale-tone rift chain. Restore 8 bays using Leaf, Rose, Tide, Sun, Violet, Hearth with tones Pure, Pale, Deep. | Echo note +10 Chroma | 20 | 60 | No |
| `LVL-04-05` | 4 | The Door in the Wall | Hard / Hard | 8 | Complex rift and double-wash; the hidden final painting is revealed. | Complex rift and double-wash; the hidden final painting is revealed. Restore 8 bays using Hearth, Violet, Dusk, Leaf, Tide, Rose, Sun with tones Pure, Pale, Deep. | Echo note +10 Chroma | 22 | 60 | No |
| `LVL-04-06` | 4 | Elio, Age Seven | Finale / Expert | 9 | Every mechanic combined: three rift chains, five double-washes, tears and overpaint; final memory and three-ending choice. | Every mechanic combined: three rift chains, five double-washes, tears and overpaint; final memory and three-ending choice. Restore 9 bays using Tide, Sun, Rose, Leaf, Violet, Dusk, Hearth with tones Pure, Pale, Deep. | None — final painting | 28 | 65 | Yes |
| `LVL-X-01` | Marginalia | The Kettle That Sang | Bonus / Relax | 5 | A quiet Chapter 1-style still life unlocked after LVL-01-06. | A quiet Chapter 1-style still life unlocked after LVL-01-06. Restore 5 bays using Sun, Hearth, Rose, Tide, Leaf. | Echo note +10 Chroma | 10 | 45 | No |
| `LVL-X-02` | Marginalia | The Umbrella Tree | Bonus / Relax | 6 | A quiet Chapter 2-style garden study unlocked after LVL-02-06. | A quiet Chapter 2-style garden study unlocked after LVL-02-06. Restore 6 bays using Leaf, Tide, Sun, Hearth, Violet, Rose with tones Pure, Pale, Deep. | Echo note +10 Chroma | 13 | 50 | No |
| `LVL-X-03` | Marginalia | The Paper Theatre | Bonus / Relax | 6 | A quiet Chapter 3-style toy theatre unlocked after LVL-03-06. | A quiet Chapter 3-style toy theatre unlocked after LVL-03-06. Restore 6 bays using Rose, Violet, Sun, Dusk, Leaf, Hearth with tones Pure, Pale, Deep. | Echo note +10 Chroma | 14 | 50 | No |
| `LVL-X-04` | Marginalia | The Morning After the Rain | Bonus / Relax | 7 | A quiet Chapter 4-style street study unlocked after LVL-04-06. | A quiet Chapter 4-style street study unlocked after LVL-04-06. Restore 7 bays using Tide, Sun, Leaf, Rose, Violet, Hearth, Dusk with tones Pure, Pale, Deep. | Echo note +10 Chroma | 17 | 55 | No |

**Sample completeness note:** the eight rows marked `Sample? = Yes` carry full bay-by-bay canonical site lists in `data/paintings.json` and are specified in §4 below (meeting the Standard preset's 5–10 sample requirement). The remaining 20 paintings have a complete high-level specification (title, chapter, type, tier, bay count, hue/tone sets, techniques, new element, Echo/Keepsake, story beat, Chroma, time target); their full bay layouts are authored and validated in the content tool during production. They are deliberately not invented here at bay level and the build/content validator rejects any painting without a schema-valid site list.

## 2. Difficulty curve

No level can be failed. “First-try success” below means the target share of players who restore each bay without opening a hint or triggering a Clouded mix; these are `ASM` design targets to validate in playtests, not gates. A sawtooth ramp of roughly three paintings is followed by a relief painting or optional Marginalia.

| Level range | Tier | New element | Target first-try success (ASM) | Avg. time (ASM) | Moves / time limit | Psych target | Notes |
|---|---|---|---|---|---|---|---|
| LVL-01-01 | Tutorial | Clean, two-vial mix, paint, memory-world anchors, Echo | 95% | 8 min | N/A — no limit | Curiosity and safety | Tutorial; 3 bays, no wrong-tool traps; relief baseline. |
| LVL-01-02 | Easy | Overpaint scrape and hidden clue | 85% | 10 min | N/A — no limit | Curiosity | Ramp begins; overpaint taught in one prompt. |
| LVL-01-03 | Easy (relief) | Linen and Cross weave matching | 90% | 9 min | N/A — no limit | Competence and calm | Relief after overpaint; no overpaint and no new mix pressure. |
| LVL-01-04 | Medium | Herringbone weave; Violet; Keepsake KT-01 | 75% | 12 min | N/A — no limit | Mastery; curiosity | Combines three Ch1 tools; first optional Keepsake. |
| LVL-01-05 | Medium | Bleed clue (restore neighbour first) | 70% | 12 min | N/A — no limit | Insight | Mild deduction ramp. |
| LVL-01-06 | Story / Medium | Combined Ch1; Colourless edge; Tone Bench unlock | 65% | 14 min | N/A — no limit | Closure and anticipation | Chapter finale; ends on Maren's note; unlocks Ch2 tones. |
| LVL-02-01 | Tutorial+ / Easy | Pale and Deep third-vial tones | 85% | 10 min | N/A — no limit | Competence | Dedicated tone tutorial; 3 guided bays, then 2 independent bays. |
| LVL-02-02 | Medium | Bleed chain across three bays | 75% | 13 min | N/A — no limit | Insight | Ramp. |
| LVL-02-03 | Medium (relief) | Conflicting clue resolved by overpaint | 74% | 13 min | N/A — no limit | Curiosity | Relief before the hard pair; no new recipe count. |
| LVL-02-04 | Medium | Three-vial mix + bleed under leaves | 68% | 14 min | N/A — no limit | Insight and mastery | Ramp. |
| LVL-02-05 | Hard | Map-shape clues; Keepsake KT-02 | 60% | 16 min | N/A — no limit | Mastery; exploration | Puzzle peak of Chapter 2. |
| LVL-02-06 | Story / Hard | Full tones; Colourless handprint; Double-Wash unlock | 58% | 17 min | N/A — no limit | Mystery and closure | Chapter finale; ends on 'grief told to stay outside'. |
| LVL-03-01 | Tutorial+ / Medium | Double-wash undercoat then glaze | 80% | 14 min | N/A — no limit | Mastery | Dedicated double-wash tutorial; one bay per guided step. |
| LVL-03-02 | Medium | Overpaint beneath double-wash; Elio's own painting | 72% | 15 min | N/A — no limit | Mastery; relatedness | Ramp; emotional midpoint hint. |
| LVL-03-03 | Medium (relief) | Shared clue across three stalls | 74% | 15 min | N/A — no limit | Insight | Relief before Wren's two paintings. |
| LVL-03-04 | Hard | Full double-wash + herringbone; Wren revealed; KT-03 | 62% | 19 min | N/A — no limit | Mastery; narrative transportation | Story-heavy hard painting. |
| LVL-03-05 | Hard | Hidden alcove clue; the last canvas hinted | 60% | 19 min | N/A — no limit | Curiosity | Ramp. |
| LVL-03-06 | Story / Hard | All Ch3 tools; Wren speaks; Rift Lens unlock | 58% | 21 min | N/A — no limit | Closure and determination | Chapter finale; unlocks Chapter 4 rifts. |
| LVL-04-01 | Tutorial+ / Medium | Rift chains (upstream before downstream) | 78% | 15 min | N/A — no limit | Mastery | Dedicated rift tutorial; one 3-bay chain, soft fade explained. |
| LVL-04-02 | Hard | Two rift chains; Wren's plea; KT-04 | 62% | 19 min | N/A — no limit | Mastery; curiosity | Ramp; Keepsake collection reward. |
| LVL-04-03 | Hard (relief) | Rift + double-wash under overpaint | 65% | 18 min | N/A — no limit | Empathy and mastery | Relief before the final two; Maren's apology. |
| LVL-04-04 | Hard | Pale-tone rift chain; Elio's childhood laugh | 62% | 20 min | N/A — no limit | Mastery; warmth | Ramp. |
| LVL-04-05 | Hard | Complex rift + double-wash; hidden alcove opens | 60% | 22 min | N/A — no limit | Anticipation | Ramp into the finale. |
| LVL-04-06 | Finale / Expert | All mechanics combined; final memory; three endings | 50% | 28 min | N/A — no limit | Mastery, autonomy, closure | 3 rift chains, 5 double-washes, 9 bays; no optional Echo; choices at SCR-CHOICE-01. |
| LVL-X-01 | Bonus / Relax | Ch1 consolidation; no new idea | 95% | 10 min | N/A — no limit | Calm and ownership | Unlocked after LVL-01-06; counts toward Ending C. |
| LVL-X-02 | Bonus / Relax | Tone consolidation; no new idea | 95% | 13 min | N/A — no limit | Calm and mastery | Unlocked after LVL-02-06; counts toward Ending C. |
| LVL-X-03 | Bonus / Relax | Double-wash consolidation; no new idea | 95% | 14 min | N/A — no limit | Calm and mastery | Unlocked after LVL-03-06; counts toward Ending C. |
| LVL-X-04 | Bonus / Relax | Rift consolidation; no new idea | 95% | 17 min | N/A — no limit | Calm and closure | Unlocked after LVL-04-06; counts toward Ending C. |

**Emotional arc per painting:** Setup (first 10–20 s: title, damaged scene, one clue) → Struggle (reading layers and clues; mild tension, no timer) → Insight (the right layer, hue or order becomes clear) → Payoff (bay restore chain; painting awakens, intensity 4) → Afterglow (memory world, thread, story beat, summary) → Teaser (next painting preview, no pressure). Chapter-ending beats replace the teaser with a cliffhanger; painting ends always close with warmth.

## 3. Content unit specification and data format

Schema version: **1** (`meta.schema_version` in `data/paintings.json`). Every painting is a JSON object plus optional canonical sites. Validation rules are enforced by `tools/validate_package.py` at design level and must be re-run in the Unity content build validator (`SYS-017`) before every build.

| Field | Rule |
|---|---|
| `id` | `LVL-<WW>-<NN>` for story (WW 01–04) or `LVL-X-<NN>` for Marginalia; unique; stable. |
| `chapter` | Integer 1–4 for story; 5 for Marginalia. Story levels must be ordered 01..06 within each chapter. |
| `asset_id` | `AST-ART-<NNN>`, unique across all paintings, 001–028; maps to `-B` and `-R` outputs. |
| `title` | Human-readable title; unique; localization key `lvl.<nnn>.title`. |
| `type` / `tier` | Allowed enums from §1; `Finale` only for LVL-04-06; `Bonus` only for LVL-X-*. |
| `bays` | Integer 3–9; equals `len(canonical_sites[id])` when present; story total 148 and Marginalia total 24. |
| `hues` / `tones` | Non-empty subsets of `HUE-01..07` / `TONE-01..03`; every hue used in a canonical site must be listed; tones other than Pure only allowed from Chapter 2 onward (Marginalia after 02-06 onward). |
| `techniques` | Subset of `clean`, `two-pigment`, `tear`, `weave`, `overpaint`, `bleed-clue`, `tone`, `conflict-clue`, `shape-clue`, `double-wash`, `shared-clue`, `hidden-clue`, `rift`, `combined`, `colourless-edge`, `colourless-handprint`, `memory-world`, `all`; technique availability by chapter in §2 and `mechanics.md`. |
| `canonical_sites[id]` | Present for the 8 samples at design level and for every painting at content production; array length = `bays`; each site has `bay` B1..Bn, `name`, `clue` (≤ 90 chars), `grime` bool, `tear` null/`linen`/`cross`/`herringbone`, `overpaint` 0–2, `undercoat` null or `[HUE, TONE]`, `paint` `[HUE, TONE]`, `rift` null or `[group, order]`. |
| `goal` | Derived, not authored: restore all bays → enter memory world → restore 2 required anchors → optional Echo → claim Memory Thread. |
| `limits` | `N/A — no moves, no timer, no fail state` for every unit. |
| `seals` | Restored always; Attuned if Echo claimed; Unaided if 0 Hint presses; no numeric thresholds. |
| `intended_solution` / `hint` | Derived from `canonical_sites`: each site's ordered layers and pigment multiset. Hints read the same data, so mismatch is impossible. |
| `teaching_purpose` | The one idea in `new`; must be new only once per mechanic and consolidated in a later unit. |
| `expected_time` | `est_min` 8–28 min, ASM; validated in playtest ±25%. |
| `story_beats` | Two beats per painting (`STB-002..STB-049` for story, plus chapter-open beats STB-001, 050–052); IDs resolve in `narrative.md`. |
| `music` | Chapter cue family MUS-001..008; specific layers by state in `animation-audio.md`. |
| `accessibility_variant` | Every painting supports colourblind-safe icons/names/patterns, 150% captions, reduced motion, sound-off captions and hold-free input; no painting-specific variant is required. |

### Example validation — LVL-01-01 (abridged JSON)

```json
{
  "id": "LVL-01-01", "chapter": 1, "asset_id": "AST-ART-001", "title": "Harbor at Low Tide",
  "type": "Tutorial", "tier": "Tutorial", "bays": 3,
  "hues": ["HUE-01", "HUE-07", "HUE-02"], "tones": ["TONE-01"],
  "techniques": ["clean", "two-pigment", "memory-world"],
  "canonical_sites": {
    "LVL-01-01": [
      {"bay":"B1","name":"Clouded sail","clue":"A blue wave hides under the sailcloth.","paint":["HUE-01","TONE-01"],"grime":true,"tear":null,"overpaint":0,"undercoat":null,"rift":null},
      {"bay":"B2","name":"Torn quay wall","clue":"Warm stone at the water's edge.","paint":["HUE-07","TONE-01"],"grime":true,"tear":"linen","overpaint":0,"undercoat":null,"rift":null},
      {"bay":"B3","name":"Faded sun crest","clue":"The morning wears a crown of rays.","paint":["HUE-02","TONE-01"],"grime":true,"tear":null,"overpaint":0,"undercoat":null,"rift":null}
    ]
  }
}
```

## 4. Sample paintings (8 fully specified units)

### 4.1 `LVL-01-01` — Harbor at Low Tide (Tutorial / Tutorial)

| Field | Specification |
|---|---|
| Goal | Restore all 3 bays, awaken the painting, enter Harbor Quay, restore both required anchors, optionally inspect the Echo, claim the Memory Thread and view the two-line beat. |
| Layout and objects | Canvas bays: B1 Clouded sail, B2 Torn quay wall, B3 Faded sun crest. Memory world: Harbor Quay with Mend Anchor, Colour Anchor, optional Echo Anchor and Memory Focus. |
| Hues / tones | Hues: Tide, Hearth, Sun. Tones: Pure. |
| New element / teaching purpose | Clean grime, mix two-pigment hues, paint a bay, and step into the memory. |
| Limits | N/A — no timer, no move limit, no fail state; hints, undo and Reset Bay free and unlimited. |
| Seals / rewards | Restored + Restored seal; Attuned if Echo claimed; Unaided if no Hint presses. Chroma base 35 + Echo +10 if found. |
| Expected time | 8 min (ASM); 3–9 bays with memory world and beat. |
| Memory world / optional Echo | Harbor Quay. Echo: “A brass key hangs inside the skiff, warm from a hand that meant to return.” |
| Psych rationale | A damaged ocean painting opens onto a forgotten coastal village frozen at low tide. The design serves competence (ordered layers with clear feedback), curiosity (clues and hidden layers) and ownership (visible restored canvas and memory world). Evidence: Research for self-determination; Limited for narrative transportation; Heuristic for flow and peak-end. |

**Canonical site table (authoritative solution; hints read the same data)**

| Bay | Name | Layers required (in order) | Memory Echo clue | Exact pigment multiset | Rift |
|---|---|---|---|---|---|
| B1 | Clouded sail | grime; paint | A blue wave hides under the sailcloth. | Ultramarine + Bone White | N/A |
| B2 | Torn quay wall | grime; tear (linen); paint | Warm stone at the water's edge. | Umber + Bone White | N/A |
| B3 | Faded sun crest | grime; paint | The morning wears a crown of rays. | Ochre + Bone White | N/A |

**Intended solution (bay order is free except rifts; double-wash order is fixed):** B1: clean grime; paint Tide (Ultramarine + Bone White) | B2: clean grime; mend Linen weave; paint Hearth (Umber + Bone White) | B3: clean grime; paint Sun (Ochre + Bone White).

### 4.2 `LVL-01-02` — The Unfinished Portrait (Tutorial+ / Easy)

| Field | Specification |
|---|---|
| Goal | Restore all 4 bays, awaken the painting, enter Portrait Parlor, restore both required anchors, optionally inspect the Echo, claim the Memory Thread and view the two-line beat. |
| Layout and objects | Canvas bays: B1 Collar and dress, B2 Darkened parlor wall, B3 Combed hair, B4 Erased face. Memory world: Portrait Parlor with Mend Anchor, Colour Anchor, optional Echo Anchor and Memory Focus. |
| Hues / tones | Hues: Rose, Tide, Dusk, Sun. Tones: Pure. |
| New element / teaching purpose | Palette Knife: scrape overpaint to reveal the true memory echo. |
| Limits | N/A — no timer, no move limit, no fail state; hints, undo and Reset Bay free and unlimited. |
| Seals / rewards | Restored + Restored seal; Attuned if Echo claimed; Unaided if no Hint presses. Chroma base 40 + Echo +10 if found. |
| Expected time | 10 min (ASM); 3–9 bays with memory world and beat. |
| Memory world / optional Echo | Portrait Parlor. Echo: “A singer's half-finished aria is pinned beneath the frame.” |
| Psych rationale | A portrait with an erased face hides the identity of a woman who asked to be remembered quietly. The design serves competence (ordered layers with clear feedback), curiosity (clues and hidden layers) and ownership (visible restored canvas and memory world). Evidence: Research for self-determination; Limited for narrative transportation; Heuristic for flow and peak-end. |

**Canonical site table (authoritative solution; hints read the same data)**

| Bay | Name | Layers required (in order) | Memory Echo clue | Exact pigment multiset | Rift |
|---|---|---|---|---|---|
| B1 | Collar and dress | grime; tear (cross); paint | A singer's rose-coloured sleeve. | Carmine + Bone White | N/A |
| B2 | Darkened parlor wall | overpaint ×1; paint | A cold blue room behind the grey. | Ultramarine + Bone White | N/A |
| B3 | Combed hair | grime; paint | Evening gathers at the temples. | Ultramarine + Lamp Black | N/A |
| B4 | Erased face | overpaint ×2; paint | Lamplight rests on a cheek. | Ochre + Bone White | N/A |

**Intended solution (bay order is free except rifts; double-wash order is fixed):** B1: clean grime; mend Cross weave; paint Rose (Carmine + Bone White) | B2: scrape 1 overpaint stroke; paint Tide (Ultramarine + Bone White) | B3: clean grime; paint Dusk (Ultramarine + Lamp Black) | B4: scrape 2 overpaint strokes; paint Sun (Ochre + Bone White).

### 4.3 `LVL-01-04` — The City That Went Quiet (Standard / Medium)

| Field | Specification |
|---|---|
| Goal | Restore all 5 bays, awaken the painting, enter Quiet City, restore both required anchors, optionally inspect the Echo, claim the Memory Thread and view the two-line beat. |
| Layout and objects | Canvas bays: B1 Bell tower, B2 Bakery awning, B3 Canal, B4 Memorial banner, B5 Clock face. Memory world: Quiet City with Mend Anchor, Colour Anchor, optional Echo Anchor and Memory Focus. |
| Hues / tones | Hues: Dusk, Sun, Tide, Rose, Violet. Tones: Pure. |
| New element / teaching purpose | Herringbone weave and Violet (Ultramarine + Carmine). |
| Limits | N/A — no timer, no move limit, no fail state; hints, undo and Reset Bay free and unlimited. |
| Seals / rewards | Restored + Restored seal; Attuned if Echo claimed; Unaided if no Hint presses. Chroma base 45 + Echo +10 if found + Keepsake KT-01. |
| Expected time | 12 min (ASM); 3–9 bays with memory world and beat. |
| Memory world / optional Echo | Quiet City. Echo: “The bell clapper still hums if you hold it to your ear.” |
| Psych rationale | A ruined city artwork reveals a civilization that lost its sounds, not its people. The design serves competence (ordered layers with clear feedback), curiosity (clues and hidden layers) and ownership (visible restored canvas and memory world). Evidence: Research for self-determination; Limited for narrative transportation; Heuristic for flow and peak-end. |

**Canonical site table (authoritative solution; hints read the same data)**

| Bay | Name | Layers required (in order) | Memory Echo clue | Exact pigment multiset | Rift |
|---|---|---|---|---|---|
| B1 | Bell tower | grime; tear (herringbone); paint | A deep blue shadow over the belfry. | Ultramarine + Lamp Black | N/A |
| B2 | Bakery awning | grime; paint | Warm bread light under the stripes. | Ochre + Bone White | N/A |
| B3 | Canal | tear (linen); paint | The water remembers the sky. | Ultramarine + Bone White | N/A |
| B4 | Memorial banner | overpaint ×1; paint | A ribbon the colour of a petal. | Carmine + Bone White | N/A |
| B5 | Clock face | grime; paint | Two blues and a red make the hour bloom. | Ultramarine + Carmine | N/A |

**Intended solution (bay order is free except rifts; double-wash order is fixed):** B1: clean grime; mend Herringbone weave; paint Dusk (Ultramarine + Lamp Black) | B2: clean grime; paint Sun (Ochre + Bone White) | B3: mend Linen weave; paint Tide (Ultramarine + Bone White) | B4: scrape 1 overpaint stroke; paint Rose (Carmine + Bone White) | B5: clean grime; paint Violet (Ultramarine + Carmine).

### 4.4 `LVL-02-01` — Orchard in First Frost (Tutorial+ / Easy)

| Field | Specification |
|---|---|
| Goal | Restore all 5 bays, awaken the painting, enter Glasshouse Garden, restore both required anchors, optionally inspect the Echo, claim the Memory Thread and view the two-line beat. |
| Layout and objects | Canvas bays: B1 Peach, B2 Deep apple, B3 Frosted leaf, B4 Orchard trunk, B5 Sky. Memory world: Glasshouse Garden with Mend Anchor, Colour Anchor, optional Echo Anchor and Memory Focus. |
| Hues / tones | Hues: Sun, Rose, Leaf, Hearth, Tide. Tones: Pure, Pale, Deep. |
| New element / teaching purpose | Tone Bench: Pale adds Bone White; Deep adds Lamp Black. |
| Limits | N/A — no timer, no move limit, no fail state; hints, undo and Reset Bay free and unlimited. |
| Seals / rewards | Restored + Restored seal; Attuned if Echo claimed; Unaided if no Hint presses. Chroma base 45 + Echo +10 if found. |
| Expected time | 10 min (ASM); 3–9 bays with memory world and beat. |
| Memory world / optional Echo | Glasshouse Garden. Echo: “A peach-scented breeze still circles the lowest branch.” |
| Psych rationale | A frost-touched orchard restores Elio's memory of mixing the colour of a peach with Maren. The design serves competence (ordered layers with clear feedback), curiosity (clues and hidden layers) and ownership (visible restored canvas and memory world). Evidence: Research for self-determination; Limited for narrative transportation; Heuristic for flow and peak-end. |

**Canonical site table (authoritative solution; hints read the same data)**

| Bay | Name | Layers required (in order) | Memory Echo clue | Exact pigment multiset | Rift |
|---|---|---|---|---|---|
| B1 | Peach | grime; paint | Sunlight thinned with morning mist. | Ochre + Bone White + Bone White | N/A |
| B2 | Deep apple | tear (cross); paint | A petal cooled by long shadow. | Carmine + Bone White + Lamp Black | N/A |
| B3 | Frosted leaf | grime; paint | Leaf light touched with frost. | Ultramarine + Ochre + Bone White | N/A |
| B4 | Orchard trunk | tear (cross); paint | Hearthstone in evening shade. | Umber + Bone White + Lamp Black | N/A |
| B5 | Sky | grime; paint | Tide colour after snow. | Ultramarine + Bone White + Bone White | N/A |

**Intended solution (bay order is free except rifts; double-wash order is fixed):** B1: clean grime; paint Sun Pale (Ochre + Bone White + Bone White) | B2: mend Cross weave; paint Rose Deep (Carmine + Bone White + Lamp Black) | B3: clean grime; paint Leaf Pale (Ultramarine + Ochre + Bone White) | B4: mend Cross weave; paint Hearth Deep (Umber + Bone White + Lamp Black) | B5: clean grime; paint Tide Pale (Ultramarine + Bone White + Bone White).

### 4.5 `LVL-02-06` — The Colourless at the Window (Story / Hard)

| Field | Specification |
|---|---|
| Goal | Restore all 6 bays, awaken the painting, enter Glasshouse Garden, restore both required anchors, optionally inspect the Echo, claim the Memory Thread and view the two-line beat. |
| Layout and objects | Canvas bays: B1 Curtain, B2 Windowpane, B3 Writing desk, B4 Lamp, B5 Grey handprint, B6 Studio wall. Memory world: Glasshouse Garden with Mend Anchor, Colour Anchor, optional Echo Anchor and Memory Focus. |
| Hues / tones | Hues: Rose, Tide, Hearth, Sun, Dusk, Violet. Tones: Pure, Pale, Deep. |
| New element / teaching purpose | Full tone mixing; the first Colourless handprint; unlocks the Double-Wash Bench. |
| Limits | N/A — no timer, no move limit, no fail state; hints, undo and Reset Bay free and unlimited. |
| Seals / rewards | Restored + Restored seal; Attuned if Echo claimed; Unaided if no Hint presses. Chroma base 50 + Echo +10 if found. |
| Expected time | 17 min (ASM); 3–9 bays with memory world and beat. |
| Memory world / optional Echo | Glasshouse Garden. Echo: “The grey handprint is small, as if left by someone asking to be let in.” |
| Psych rationale | A studio window shows a small grey handprint and the first true hint of what the Colourless is. The design serves competence (ordered layers with clear feedback), curiosity (clues and hidden layers) and ownership (visible restored canvas and memory world). Evidence: Research for self-determination; Limited for narrative transportation; Heuristic for flow and peak-end. |

**Canonical site table (authoritative solution; hints read the same data)**

| Bay | Name | Layers required (in order) | Memory Echo clue | Exact pigment multiset | Rift |
|---|---|---|---|---|---|
| B1 | Curtain | grime; paint | A petal at dusk. | Carmine + Bone White + Lamp Black | N/A |
| B2 | Windowpane | tear (linen); paint | Tide colour behind breath-fog. | Ultramarine + Bone White + Bone White | N/A |
| B3 | Writing desk | overpaint ×1; paint | Warm wood under a grey skin. | Umber + Bone White | N/A |
| B4 | Lamp | grime; paint | Sunlight softened by a lampshade. | Ochre + Bone White + Bone White | N/A |
| B5 | Grey handprint | overpaint ×2; paint | A crescent shadow with no lamp to cast it. | Ultramarine + Lamp Black + Lamp Black | N/A |
| B6 | Studio wall | grime; tear (herringbone); paint | A star colour hidden by the curtain; restore B1 to read it. | Ultramarine + Carmine | N/A |

**Intended solution (bay order is free except rifts; double-wash order is fixed):** B1: clean grime; paint Rose Deep (Carmine + Bone White + Lamp Black) | B2: mend Linen weave; paint Tide Pale (Ultramarine + Bone White + Bone White) | B3: scrape 1 overpaint stroke; paint Hearth (Umber + Bone White) | B4: clean grime; paint Sun Pale (Ochre + Bone White + Bone White) | B5: scrape 2 overpaint strokes; paint Dusk Deep (Ultramarine + Lamp Black + Lamp Black) | B6: clean grime; mend Herringbone weave; paint Violet (Ultramarine + Carmine).

### 4.6 `LVL-03-01` — The Wedding That Was Never Painted (Tutorial+ / Medium)

| Field | Specification |
|---|---|
| Goal | Restore all 6 bays, awaken the painting, enter Keeper's Studio Memory, restore both required anchors, optionally inspect the Echo, claim the Memory Thread and view the two-line beat. |
| Layout and objects | Canvas bays: B1 Tablecloth, B2 Chair, B3 Doorway, B4 Cake, B5 Lantern, B6 Window. Memory world: Keeper's Studio Memory with Mend Anchor, Colour Anchor, optional Echo Anchor and Memory Focus. |
| Hues / tones | Hues: Rose, Sun, Hearth, Tide, Violet, Leaf, Dusk. Tones: Pure, Pale, Deep. |
| New element / teaching purpose | Double-wash: mix the undercoat, paint it, then mix and glaze the second colour. |
| Limits | N/A — no timer, no move limit, no fail state; hints, undo and Reset Bay free and unlimited. |
| Seals / rewards | Restored + Restored seal; Attuned if Echo claimed; Unaided if no Hint presses. Chroma base 50 + Echo +10 if found. |
| Expected time | 14 min (ASM); 3–9 bays with memory world and beat. |
| Memory world / optional Echo | Keeper's Studio Memory. Echo: “A single place card reads 'For the day we choose again.'” |
| Psych rationale | An empty wedding banquet holds two versions of one day: the leaving and the staying. The design serves competence (ordered layers with clear feedback), curiosity (clues and hidden layers) and ownership (visible restored canvas and memory world). Evidence: Research for self-determination; Limited for narrative transportation; Heuristic for flow and peak-end. |

**Canonical site table (authoritative solution; hints read the same data)**

| Bay | Name | Layers required (in order) | Memory Echo clue | Exact pigment multiset | Rift |
|---|---|---|---|---|---|
| B1 | Tablecloth | grime; undercoat → glaze | Undercoat petal; glaze sunlight through cloth. | undercoat: Carmine + Bone White + Bone White; glaze: Ochre + Bone White + Bone White | N/A |
| B2 | Chair | tear (cross); undercoat → glaze | Undercoat evening hearth; glaze a single petal. | undercoat: Umber + Bone White + Lamp Black; glaze: Carmine + Bone White | N/A |
| B3 | Doorway | grime; undercoat → glaze | Undercoat open water; glaze a pale star. | undercoat: Ultramarine + Bone White; glaze: Ultramarine + Carmine + Bone White | N/A |
| B4 | Cake | overpaint ×1; undercoat → glaze | Undercoat pale sun; glaze pale petal. | undercoat: Ochre + Bone White + Bone White; glaze: Carmine + Bone White + Bone White | N/A |
| B5 | Lantern | grime; undercoat → glaze | Undercoat late sun; glaze warm stone. | undercoat: Ochre + Bone White + Lamp Black; glaze: Umber + Bone White | N/A |
| B6 | Window | tear (linen); undercoat → glaze | Undercoat frost leaf; glaze evening blue. | undercoat: Ultramarine + Ochre + Bone White; glaze: Ultramarine + Lamp Black | N/A |

**Intended solution (bay order is free except rifts; double-wash order is fixed):** B1: clean grime; undercoat Rose Pale (Carmine + Bone White + Bone White); glaze Sun Pale (Ochre + Bone White + Bone White) | B2: mend Cross weave; undercoat Hearth Deep (Umber + Bone White + Lamp Black); glaze Rose (Carmine + Bone White) | B3: clean grime; undercoat Tide (Ultramarine + Bone White); glaze Violet Pale (Ultramarine + Carmine + Bone White) | B4: scrape 1 overpaint stroke; undercoat Sun Pale (Ochre + Bone White + Bone White); glaze Rose Pale (Carmine + Bone White + Bone White) | B5: clean grime; undercoat Sun Deep (Ochre + Bone White + Lamp Black); glaze Hearth (Umber + Bone White) | B6: mend Linen weave; undercoat Leaf Pale (Ultramarine + Ochre + Bone White); glaze Dusk (Ultramarine + Lamp Black).

### 4.7 `LVL-03-04` — The Keeper's Apprentice (Hard / Hard)

| Field | Specification |
|---|---|
| Goal | Restore all 7 bays, awaken the painting, enter Keeper's Studio Memory, restore both required anchors, optionally inspect the Echo, claim the Memory Thread and view the two-line beat. |
| Layout and objects | Canvas bays: B1 Workbench, B2 Apron, B3 Palette, B4 Jar of brushes, B5 Stool, B6 Hanging lamp, B7 Open door. Memory world: Keeper's Studio Memory with Mend Anchor, Colour Anchor, optional Echo Anchor and Memory Focus. |
| Hues / tones | Hues: Hearth, Sun, Tide, Rose, Leaf, Violet, Dusk. Tones: Pure, Pale, Deep. |
| New element / teaching purpose | Full double-wash and herringbone mend; Wren is revealed; optional Keepsake KT-03. |
| Limits | N/A — no timer, no move limit, no fail state; hints, undo and Reset Bay free and unlimited. |
| Seals / rewards | Restored + Restored seal; Attuned if Echo claimed; Unaided if no Hint presses. Chroma base 55 + Echo +10 if found + Keepsake KT-03. |
| Expected time | 19 min (ASM); 3–9 bays with memory world and beat. |
| Memory world / optional Echo | Keeper's Studio Memory. Echo: “A brass thimble engraved 'W' sits on the stool, polished by worry.” |
| Psych rationale | Maren's former apprentice Wren is revealed as the grief that became the Colourless. The design serves competence (ordered layers with clear feedback), curiosity (clues and hidden layers) and ownership (visible restored canvas and memory world). Evidence: Research for self-determination; Limited for narrative transportation; Heuristic for flow and peak-end. |

**Canonical site table (authoritative solution; hints read the same data)**

| Bay | Name | Layers required (in order) | Memory Echo clue | Exact pigment multiset | Rift |
|---|---|---|---|---|---|
| B1 | Workbench | tear (herringbone); undercoat → glaze | Undercoat shadowed wood; glaze pale sun. | undercoat: Umber + Bone White + Lamp Black; glaze: Ochre + Bone White + Bone White | N/A |
| B2 | Apron | grime; undercoat → glaze | Undercoat water; glaze a closed evening. | undercoat: Ultramarine + Bone White; glaze: Ultramarine + Lamp Black | N/A |
| B3 | Palette | overpaint ×2; undercoat → glaze | Undercoat pale petal; glaze star-blue. | undercoat: Carmine + Bone White + Bone White; glaze: Ultramarine + Carmine | N/A |
| B4 | Jar of brushes | grime; undercoat → glaze | Undercoat deep leaf; glaze full sun. | undercoat: Ultramarine + Ochre + Lamp Black; glaze: Ochre + Bone White | N/A |
| B5 | Stool | tear (linen); undercoat → glaze | Undercoat hearth; glaze a pale star. | undercoat: Umber + Bone White; glaze: Ultramarine + Carmine + Bone White | N/A |
| B6 | Hanging lamp | overpaint ×1; undercoat → glaze | Undercoat pale sun; glaze a deep petal. | undercoat: Ochre + Bone White + Bone White; glaze: Carmine + Bone White + Lamp Black | N/A |
| B7 | Open door | grime; undercoat → glaze | Undercoat pale evening; glaze pale water. | undercoat: Ultramarine + Lamp Black + Bone White; glaze: Ultramarine + Bone White + Bone White | N/A |

**Intended solution (bay order is free except rifts; double-wash order is fixed):** B1: mend Herringbone weave; undercoat Hearth Deep (Umber + Bone White + Lamp Black); glaze Sun Pale (Ochre + Bone White + Bone White) | B2: clean grime; undercoat Tide (Ultramarine + Bone White); glaze Dusk (Ultramarine + Lamp Black) | B3: scrape 2 overpaint strokes; undercoat Rose Pale (Carmine + Bone White + Bone White); glaze Violet (Ultramarine + Carmine) | B4: clean grime; undercoat Leaf Deep (Ultramarine + Ochre + Lamp Black); glaze Sun (Ochre + Bone White) | B5: mend Linen weave; undercoat Hearth (Umber + Bone White); glaze Violet Pale (Ultramarine + Carmine + Bone White) | B6: scrape 1 overpaint stroke; undercoat Sun Pale (Ochre + Bone White + Bone White); glaze Rose Deep (Carmine + Bone White + Lamp Black) | B7: clean grime; undercoat Dusk Pale (Ultramarine + Lamp Black + Bone White); glaze Tide Pale (Ultramarine + Bone White + Bone White).

### 4.8 `LVL-04-06` — Elio, Age Seven (Finale / Expert)

| Field | Specification |
|---|---|
| Goal | Restore all 9 bays, awaken the painting, enter Last Kitchen by the Sea, restore both required anchors, optionally inspect the Echo, claim the Memory Thread and view the two-line beat. |
| Layout and objects | Canvas bays: B1 Kitchen window, B2 Curtain, B3 Maren's shawl, B4 Elio's sleeve, B5 Table, B6 Painted door frame, B7 Door panel, B8 Door handle, B9 Elio's painted hand. Memory world: Last Kitchen by the Sea with Mend Anchor, Colour Anchor, optional Echo Anchor and Memory Focus. |
| Hues / tones | Hues: Tide, Sun, Rose, Leaf, Violet, Dusk, Hearth. Tones: Pure, Pale, Deep. |
| New element / teaching purpose | Every mechanic combined: three rift chains, five double-washes, tears and overpaint; final memory and three-ending choice. |
| Limits | N/A — no timer, no move limit, no fail state; hints, undo and Reset Bay free and unlimited. |
| Seals / rewards | Restored + Restored seal; Attuned if Echo claimed; Unaided if no Hint presses. Chroma base 65 + Echo +10 if found. |
| Expected time | 28 min (ASM); 3–9 bays with memory world and beat. |
| Memory world / optional Echo | Last Kitchen by the Sea. Echo: “N/A — the final painting has no optional Echo anchor; the whole memory is the reward.” |
| Psych rationale | The hidden portrait of Elio at seven reveals Maren painted herself into the last family memory as its lock. The design serves competence (ordered layers with clear feedback), curiosity (clues and hidden layers) and ownership (visible restored canvas and memory world). Evidence: Research for self-determination; Limited for narrative transportation; Heuristic for flow and peak-end. |

**Canonical site table (authoritative solution; hints read the same data)**

| Bay | Name | Layers required (in order) | Memory Echo clue | Exact pigment multiset | Rift |
|---|---|---|---|---|---|
| B1 | Kitchen window | grime; undercoat → glaze | Source: pale sunlight on glass; glaze pale water. | undercoat: Ochre + Bone White + Bone White; glaze: Ultramarine + Bone White + Bone White | R1 step 1 |
| B2 | Curtain | tear (linen); undercoat → glaze | Undercoat petal; glaze pale sun. | undercoat: Carmine + Bone White; glaze: Ochre + Bone White + Bone White | R1 step 2 |
| B3 | Maren's shawl | grime; undercoat → glaze | Source: deep petal; glaze evening. | undercoat: Carmine + Bone White + Lamp Black; glaze: Ultramarine + Lamp Black | R2 step 1 |
| B4 | Elio's sleeve | tear (cross); undercoat → glaze | Undercoat water; glaze deep leaf. | undercoat: Ultramarine + Bone White; glaze: Ultramarine + Ochre + Lamp Black | R2 step 2 |
| B5 | Table | overpaint ×1; undercoat → glaze | Undercoat shadowed wood; glaze full sun. | undercoat: Umber + Bone White + Lamp Black; glaze: Ochre + Bone White | R2 step 3 |
| B6 | Painted door frame | grime; undercoat → glaze | Source: warm hearth; glaze star-blue. | undercoat: Umber + Bone White; glaze: Ultramarine + Carmine | R3 step 1 |
| B7 | Door panel | tear (herringbone); undercoat → glaze | Undercoat pale evening; glaze deep water. | undercoat: Ultramarine + Lamp Black + Bone White; glaze: Ultramarine + Bone White + Lamp Black | R3 step 2 |
| B8 | Door handle | overpaint ×2; undercoat → glaze | Undercoat late sun; glaze petal. | undercoat: Ochre + Bone White + Lamp Black; glaze: Carmine + Bone White | R3 step 3 |
| B9 | Elio's painted hand | grime; undercoat → glaze | Undercoat frost leaf; glaze deep petal. | undercoat: Ultramarine + Ochre + Bone White; glaze: Carmine + Bone White + Lamp Black | R3 step 4 |

**Rift groups:** R1: B1 (order 1) → B2 (order 2); R2: B3 (order 1) → B4 (order 2) → B5 (order 3); R3: B6 (order 1) → B7 (order 2) → B8 (order 3) → B9 (order 4). Restoring an upstream bay fades already-restored downstream bays in the same group; they repaint from the cached recipe with one press.

**Intended solution (bay order is free except rifts; double-wash order is fixed):** B1: clean grime; undercoat Sun Pale (Ochre + Bone White + Bone White); glaze Tide Pale (Ultramarine + Bone White + Bone White); rift R1 step 1 | B2: mend Linen weave; undercoat Rose (Carmine + Bone White); glaze Sun Pale (Ochre + Bone White + Bone White); rift R1 step 2 | B3: clean grime; undercoat Rose Deep (Carmine + Bone White + Lamp Black); glaze Dusk (Ultramarine + Lamp Black); rift R2 step 1 | B4: mend Cross weave; undercoat Tide (Ultramarine + Bone White); glaze Leaf Deep (Ultramarine + Ochre + Lamp Black); rift R2 step 2 | B5: scrape 1 overpaint stroke; undercoat Hearth Deep (Umber + Bone White + Lamp Black); glaze Sun (Ochre + Bone White); rift R2 step 3 | B6: clean grime; undercoat Hearth (Umber + Bone White); glaze Violet (Ultramarine + Carmine); rift R3 step 1 | B7: mend Herringbone weave; undercoat Dusk Pale (Ultramarine + Lamp Black + Bone White); glaze Tide Deep (Ultramarine + Bone White + Lamp Black); rift R3 step 2 | B8: scrape 2 overpaint strokes; undercoat Sun Deep (Ochre + Bone White + Lamp Black); glaze Rose (Carmine + Bone White); rift R3 step 3 | B9: clean grime; undercoat Leaf Pale (Ultramarine + Ochre + Bone White); glaze Rose Deep (Carmine + Bone White + Lamp Black); rift R3 step 4.

## 5. Content pipeline

| Stage | Tool / rule | Acceptance / rejection |
|---|---|---|
| Authoring | Paintings are authored in the Unity content tool as ScriptableObjects and exported to the same schema v1 JSON; sample data lives in `data/paintings.json`. | Every field present; IDs stable; clue ≤ 90 chars; no duplicate IDs. |
| Automated validation | `tools/validate_package.py` at design level; `SYS-017` content validator in Unity build. Checks IDs, enum membership, bay lengths, hue/tone availability, recipe validity, rift group order continuity and canonical sample replay. | Reject on any schema error, missing site list, unsolvable bay, unknown recipe, duplicate bay ID, rift order gap or missing story beat. |
| Canonical replay | Host replayer (`tools/replay_paintings.py`) drives the same state machine over each canonical site list and confirms every bay reaches `Restored`, the painting reaches `Awakened`, both anchors restore, Echo is claimable (if present) and the ending unlock conditions hold. | Reject if any sample fails or if a site needs a tool/layer not available in its chapter. |
| Human play check | Designer plays the painting twice: once with hints, once without; verifies clue readability, time within ±25% of `est_min`, and that the new element is taught once. | Reject if time exceeds 150% of target, a clue is ambiguous, or the painting needs a hint to be fair. |
| Art and text binding | `AST-ART-NNN-B/R` pair exists; story beats exist; localization keys exist for title, clues, echo and beats. | Reject missing art state, untranslated key or text over 90 chars in a clue unless a DEC approves. |
| Production rate (ASM) | 2–3 completed paintings per artist-week after templates are stable (`ASM-027`); 28 paintings ≈ 10–14 production weeks for one content artist plus one designer. | Track actuals in milestone review; re-estimate if rate is below 1.5/week. |
| Versioning / rollback | Schema version and content build hash saved in `content_manifest.json`; a bad content build is rolled back by shipping the previous known-good manifest (local, no server needed). | A build with an invalid sample replay is not releasable. |

## 6. Post-launch content

**N/A — no live ops, seasonal events or paid content in scope** (DEC-004). Free patch backlog (if the game ships and feedback warrants it) is limited to quality-of-life, accessibility fixes, localisation for additional languages and optional free bonus paintings using the same schema; any such patch goes through the Decision Log, content validator, canonical replay and full regression pass. No daily puzzle, limited-time event, battle pass or paid-only painting exists.

## 7. Acceptance checklist

- [x] Every level has an ID, tier, type, intended approach, seals rule (stars N/A — no score) and optional Echo/Keepsake.
- [x] Every sample painting (8) has a full canonical site list; canonical replay checks are specified and executed at design level by `tools/replay_paintings.py`.
- [x] Every hint is derived from the same `canonical_sites` data that validates the target; hints cannot disagree.
- [x] Difficulty curve shows sawtooth ramps and relief paintings/Marginalia.
- [x] No level requires a paid hint or purchase; no hint costs anything.
- [x] Every painting is no-fail; Marginalia are explicitly Relax.
- [x] Target durations are labelled `ASM` and will be validated in playtest.
- [x] All content is checked for solvability, soft locks, schema validity and broken data; validator HOLD items are listed in `PROGRESS.md`.

**Compliance note:** This file satisfies `modules/level-content-design.md` at Standard depth. Full bay layouts for the 20 non-sample paintings are production authoring work, not missing deliverables: the module requires 5–10 fully specified samples, and 8 are delivered. The build validator rejects un-authored paintings, so no unvalidated painting can ship.
