# Mechanics and Interaction

Owner: `modules/mechanics-and-interaction.md`. Feedback timings and the reward ladder live in `reward-map.md` and `references/game-feel-and-reward.md`; level sequence lives in `levels.md`; screen layouts live in `screens-and-ui.md`; colour recipes are canonical in `data/paintings.json` and summarised here.

## 1. Core loop and play layers

**Core loop:** choose a painting → diagnose its bays → stabilise damage → read the Memory Echo clue → mix the hue and tone → paint the bay → watch it restore → awaken the painting → step into the memory world → restore anchors, find the optional Echo, claim the Memory Thread → read the two-line beat → return to the studio for Chroma, seals and the next painting.

```text
STUDIO HUB ──► STUDIO WALL ──► PRE-PAINTING PREVIEW ──► RESTORATION EASEL
                                                             │
        ┌────────────────────────────────────────────────────┤
        │  per bay: clean grime → mend tear → scrape overpaint│
        │           → read Memory Echo clue                   │
        │           → mix hue + tone at Colour Laboratory     │
        │           → paint bay → bay restored                │
        └───────────────────────────┬────────────────────────┘
                                    ▼ all bays restored
                         PAINTING AWAKENS → STEP INTO PAINTING
                                    ▼
                    MEMORY WORLD: 2 required anchors + optional Echo
                                    ▼
                    MEMORY FOCUS → Memory Thread → 2-line story beat
                                    ▼
                 PAINTING RESTORED SUMMARY (Chroma, seals) ──► STUDIO HUB
```

| Layer | Time scale | Goal | Core action | Feedback / reward | Needs served | Psych rationale and evidence strength |
|---|---|---|---|---|---|---|
| Micro | 0.1–3 s | Pleasant, legible touch | Clean a stroke, drag a thread, drop a vial, stir, paint a stroke | Within 100 ms: brush cursor, dust, glass clink, stitch tension, colour fill, pentatonic step | Competence, calm | Clear cause-and-effect and tactile feedback support competence and flow (Research: self-determination; Heuristic: flow) |
| Bay | 20–90 s | Restore one bay | Diagnose layer → read clue → mix → paint | Bay-restore burst, check seal, rising chime, chain step | Competence, curiosity | Small closed goals with visible progress support goal-gradient motivation (Limited) |
| Painting | 8–18 min | Restore and enter one painting | Complete 3–9 bays, then anchors and Echo | Painting awakening, memory diorama, Memory Thread, 2-line beat, Chroma, seals | Curiosity, relatedness, ownership | Narrative transportation and visible ownership make the restoration meaningful (Heuristic) |
| Session | 25–40 min | Restore 2–3 paintings and close cleanly | Return to Studio, review Journal, buy a studio restoration if affordable | Studio visibly warmer; autosave; next-painting preview | Autonomy, ownership | Ownership and peak-end closure support a satisfying stop (Heuristic) |
| Chapter | 2–3 hours / 6 paintings | Complete a chapter and unlock its studio zone and mechanic | Combine chapter mechanics; witness a Wren/Maren beat | Chapter ribbon, chapter beat, new tools, new studio restorations | Competence, curiosity | Milestone structure fights the mid-game slump (Limited) |
| Whole game | 8–10 hours | Restore all 24 story paintings and choose an ending | Final painting, final memory, ending choice | One of three ending sequences and credits | Relatedness, closure | Autonomy in an earned choice supports a memorable ending (Limited/Heuristic: peak-end) |
| Daily | 1 day | N/A — no daily loop, streak, timer or notification; the game is a premium offline story (DEC-004) | — | — | — | — |
| Long-term | Weeks | Identity and collection | Complete Journal, Keepsakes and studio restorations | Full gallery, living studio, Ending C if earned | Ownership, completion | Visible ownership and collection support pride (Heuristic) |

**Second-by-second sequence:** hold tool on target → feedback begins within 100 ms → progress is drawn directly on the bay → the layer completes with a short sound and state change → the bay's next requirement appears.

**Minute-by-minute sequence:** a bay takes 20–90 s: 5–15 s cleaning, 5–15 s mending or scraping, 10–20 s reading the clue and mixing, 5–15 s painting, 0.5 s restore flourish. A painting of 5 bays plus its diorama takes 10–15 min.

**Session sequence:** 2–3 paintings → optional studio restoration → Journal check → summary → quit with autosave. There is no energy, lock-out or penalty for leaving.

**Natural stopping point:** `SCR-COMPLETE-01` after every painting. It shows the rest of the Chroma count-up, Restored seal, optional Attuned/Unaided seals, the Memory Thread, a short “next painting” preview and **Return to Studio** as the primary action. The Studio Hub and Journal are also safe stops.

## 2. Controls

Input intent is separated from device events (`SYS-002`). The game is fully playable with mouse + keyboard or XInput gamepad; every binding can be remapped from Settings. Touch is not a target platform.

| Control ID | Action | Touch input | Mouse / keyboard / controller equivalent | Tolerance (drag threshold, snap distance, hit-box px) | Feedback (animation, sound, haptic) | Edge case |
|---|---|---|---|---|---|---|
| `CTRL-01` | Move Elio in Studio or Memory World | N/A | A/D or ←/→, or click-to-move on floor; left stick | Walk speed 3.0 m/s; click-to-move arrival radius 0.25 m | ANM-CHAR-002, soft footstep and cloth rustle | Movement disabled while a popup owns focus; click-to-move ignores clicks on UI |
| `CTRL-02` | Interact / confirm | N/A | E, Enter or left click on prompt; gamepad A | Interact radius 2.2 m in world; prompt hit area at least 48×48 px | Context prompt contracts; SFX-UI-001 on confirm | Held input does not repeat confirm; 300 ms debounce on screen-changing actions |
| `CTRL-03` | Back / cancel | N/A | Esc or right click in world; gamepad B | Debounce 300 ms | SFX-UI-002, focus returns to prior element | Closes top popup first; in Restoration opens Pause, never discards progress |
| `CTRL-04` | Pause | N/A | Esc or P; gamepad Start | Immediate | Pause overlay 220 ms; music ducks 8 dB; ambient animators pause | Allowed in Studio, Restoration, Memory World and popups; not on Splash or Ending cinematics |
| `CTRL-05` | Select tool | N/A | 1–5 keys, mouse click on tool tray, gamepad LB/RB cycle, D-pad | Tool button 64×64 px; keyboard focus ring 4 px | Tool icon lifts, SFX-UI-005 on change, caption names tool | Selecting a tool never cancels progress; one tool active at a time |
| `CTRL-06` | Use active tool (general) | N/A | Hold left mouse button or Space; gamepad A held | Brush/clean radius 48 px at 1920×1080; auto-fill after 600 ms hold inside a bay | ANM-FX-001/002/003/006, matching SFX and HAP-001/002 | Releasing early keeps progress; input outside the canvas does nothing; hold-free toggle moves the same action to press once |
| `CTRL-07` | Inspect with Keeper's Loupe | N/A | Hold Q or right mouse button; gamepad LT | Loupe radius 96 px; clue marker snap 40 px | Loupe lens overlay, clue card slides in, SFX-GP-016 only if hint is open | Inspect works only in Restoration and Memory World; on a completed bay it reads the restored note, not a hint |
| `CTRL-08` | Mend a tear | N/A | Hold left mouse on the spool, drag the matching weave patch to an anchor, release; gamepad: focus spool with LB/RB, hold A, aim stick, release; hold-free toggle: press numbered patch (1–3) | Drag threshold 12 px; anchor snap 28 px; anchor hit area 56 px | Thread follows cursor, SFX-GP-003; snap ANM-GP-003, SFX-GP-004, HAP-002 | Wrong weave or wrong anchor: thread springs back, caption names the mismatch; releasing outside anchor cancels without penalty |
| `CTRL-09` | Scrape overpaint | N/A | Hold left mouse and drag along a marked overpaint stroke; gamepad hold A and move stick; hold-free toggle press A on highlighted stroke | Scrape brush radius 40 px; stroke arrow hit 48 px | ANM-GP-004/005, SFX-GP-005/006 | Painting outside a stroke does nothing; leaving the stroke mid-way keeps progress; each bay has 1–2 strokes |
| `CTRL-10` | Select pigment vials | N/A | Click a vial, or keys 1–6; gamepad D-pad/left stick focus + A; drag is optional | Vial hit area 72×72 px; focus ring 4 px | Vial lifts and pours: ANM-GP-006, SFX-GP-007/008 | Maximum 3 vials in the well; 4th selection is blocked with caption; duplicate pigment allowed only as the third tone modifier vial; selecting a filled slot removes that vial |
| `CTRL-11` | Mix / stir | N/A | `M` key, click Mix button, or gamepad X | Button 240×72 px; no hold required | ANM-GP-007, SFX-GP-009; result ANM-FX-005 + SFX-GP-010 or ANM-GP-008 + SFX-GP-011 | Pressing Mix with fewer than 2 vials shows “Choose two base pigments first.”; pressing during a mix is debounced until result resolves (320 ms) |
| `CTRL-12` | Paint a bay with the mixed hue | N/A | Hold left mouse inside the bay with the Round Brush; gamepad hold A; hold-free toggle press A | Brush radius 36 px; bay hit region is the authored polygon; auto-fill after 600 ms hold inside the bay | ANM-GP-009, SFX-GP-012/013; on completion ANM-GP-010 | If the bay is dirty, torn, overpainted or needs an undercoat first, painting is blocked with a plain-language caption; the mixed hue is not consumed on a blocked attempt |
| `CTRL-13` | Undo last restoration action | N/A | `Z` or `Ctrl+Z`; gamepad View/Back button | Undo stack depth 20 actions per painting | Target layer reverses in 200 ms; UI toast “Undone: <action>” | Undo never reverses a completed painting, Memory Thread, Chroma award, story beat or purchase; undo across bay boundaries is allowed until the painting awakens |
| `CTRL-14` | Reset bay | N/A | `R`; gamepad right-stick button | Immediate after 150 ms press feedback | Bay resets to cleaned/stable state; no cost; toast “Bay reset” | Does not reset other bays or hints; recipe cache remains if the bay previously held one |
| `CTRL-15` | Hint | N/A | `H` or click the Hint button; gamepad Y | Hint button 64×64 px; popup 220 ms | SFX-GP-016, ANM-GP-012, hint card shows Tier 1; “Show more” advances to Tier 2, then Tier 3 | Hint is always available, free and unlimited; on a fully restored painting it explains there is nothing left to restore |
| `CTRL-16` | Journal | N/A | `Tab` or `J`; gamepad View long-press is reserved — use D-pad Up from HUD | Journal opens 260 ms | ANM-GP-020, SFX-UI-003 | Journal pauses world input; opening a Memory Thread detail shows replayable story text |
| `CTRL-17` | Step into painting | N/A | E, Enter or click the Enter Painting button; gamepad A | Button 360×88 px, auto-focused after 500 ms if using gamepad | ANM-GP-014, SFX-GP-020, ANM-CHAR-013 | Only available when all bays are restored and the painting is in the Awakened state; confirmation is a single press, no hold |
| `CTRL-18` | Choose a dialogue or ending option | N/A | Mouse click; ↑/↓ + E/Enter; gamepad D-pad/stick + A; keys 1–3 | Option card 720×112 px; focus ring 4 px | Focus highlight, SFX-UI-005, selection locks after 300 ms debounce | Final choice requires an explicit confirm step on `SCR-CHOICE-01`; no default option is preselected on keyboard until the player moves focus |

**Global input rules:** 300 ms debounce on screen-changing navigation and confirmations; 150 ms debounce on tool/tab changes; every interactive element has a 48×48 px minimum visual and hit area; no action requires repeated fast tapping; hold-free toggle converts every hold gesture to press/release or press-once; focus is never trapped — Back returns to the previous focusable element.

**Hold-free toggle (Settings → Accessibility):** converts cleaning, scraping, painting, thread drag and vial pour into click-to-start / click-to-stop or click-to-place. It is also fully playable with one hand on keyboard or gamepad. It never alters outcomes, rewards or seals.

## 3. Rules

### 3.1 Objective
Restore every bay of the chosen painting, step into its memory world, restore the two required Memory Anchors, optionally find the Echo Anchor, claim the Memory Thread, and return to the studio. A bay is restored only when every required layer is complete and its paint matches the required target.

### 3.2 Win, lose and partial success
- **Painting win:** `AllRestored(P) := ∀b ∈ bays(P), Restored(b)`. When true, the painting enters `Awakened`; the player may enter its memory world. The Memory Thread is awarded at the Memory Focus inside the world, not at the last bay.
- **Lose condition:** **None.** There is no fail screen, timer, life, move limit, durability or spendable resource that blocks progress (`ASM-007`, DEC-009).
- **Partial-success seals (cosmetic, no Chroma effect):**
  - **Restored** — always awarded when the Memory Thread is claimed.
  - **Attuned** — awarded if the optional Echo Anchor was claimed in the same memory-world visit before claiming the Memory Thread. It can be earned later by re-entering the painting and claiming the Echo before the focus; no Chroma is lost or blocked by an earlier miss, and the +10 Chroma is awarded on the first claim.
  - **Unaided** — awarded if the player pressed the Hint button zero times on that painting since its first visit. Using hints never reduces Chroma or blocks any seal other than Unaided. “Gentle Guidance” accessibility mode (persistent next-step captions and halo) does **not** count as a hint, so blind/low-vision players are not penalised.
  - Boundary examples: 0 hints → Unaided ✓; 1 hint → Unaided ✗, Restored ✓; Echo claimed before focus → Attuned ✓; Echo missed then claimed on re-entry → Attuned ✓ (no duplicate Chroma); Echo never claimed → Attuned ✗.

### 3.3 Moves, time and resources
- No move limit and no timer. The only quantities are progress state, Chroma (`CUR-01`), collectible Memory Threads (`ITEM-01`), Keepsake Threads (`ITEM-02`) and hints-used count per painting.
- Colour Laboratory vials are unlimited and free to use. Clouded mixes consume nothing and rinse automatically.
- Undo has a 20-action stack per painting and is free. Reset Bay is free. Hints are free and unlimited.

### 3.4 Pigment grammar (exact)
Six base pigments (`PIG-01..06`): Ultramarine, Ochre, Carmine, Bone White, Lamp Black, Umber. Seven memory hues (`HUE-01..07`), each a fixed two-vial recipe:

| Hue ID | Name | Base recipe | Ratio | Hex | Icon | Pattern |
|---|---|---|---|---|---|---|
| `HUE-01` | Tide | Ultramarine + Bone White | 1:1 | #2F82B8 | wave | diagonal waves |
| `HUE-02` | Sun | Ochre + Bone White | 2:1 | #E3A72F | sun | rays |
| `HUE-03` | Rose | Carmine + Bone White | 1:1 | #C7506A | petal | dots |
| `HUE-04` | Leaf | Ultramarine + Ochre | 1:2 | #5E9B52 | leaf | chevrons |
| `HUE-05` | Violet | Ultramarine + Carmine | 1:1 | #7656A6 | star | diamonds |
| `HUE-06` | Dusk | Ultramarine + Lamp Black | 2:1 | #3A4668 | crescent | horizontal lines |
| `HUE-07` | Hearth | Umber + Bone White | 1:1 | #9A6A45 | hearthstone | crosshatch |

Tone modifiers (`TONE-01..03`): **Pure** uses only the two hue vials; **Pale** adds one extra vial of Bone White as the third vial; **Deep** adds one extra vial of Lamp Black as the third vial. A duplicate vial is legal only when it is that third modifier (so Tide Pale = Ultramarine + Bone White + Bone White; Dusk Deep = Ultramarine + Lamp Black + Lamp Black). Mix validation compares the vial multiset to the target multiset. A wrong multiset produces **Clouded** and auto-rinses.

**Double-wash** (Chapter 3 onward): a bay may define `undercoat` and `glaze`. The undercoat must be mixed, applied and fully painted first; the well then clears, and the glaze is mixed and painted over it. Applying the glaze first is blocked with “Paint the undercoat first.” Both coats have their own hue and tone.

### 3.5 State transitions

**Bay state (`SYS-004`)**

| State | Entry condition | Allowed player actions | Exit / event |
|---|---|---|---|
| `Sealed` | Painting starts | Loupe inspect; Soft Fan clean if `grime=true`; Linen Needle if `tear`; Palette Knife if `overpaint>0` | Grime complete → `Cleaned`; if `grime=false`, starts at `Cleaned` |
| `Cleaned` | Grime removed or none | Mend tear, scrape overpaint, inspect clue, open Colour Laboratory | All structural layers done → `Stable` |
| `Stable` | Tear mended and overpaint strokes scraped or absent | Inspect clue, mix paint, paint this bay | First paint applied: if `undercoat` exists → `UndercoatPainted`; else → `Painted` |
| `UndercoatPainted` | Required undercoat fully applied | Mix glaze, paint glaze, undo/reset | Glaze fully applied → `Painted`; undo → `Stable` |
| `Painted` | Final required paint matches target | Inspect restored note, undo/reset | `Restored` when all predicates hold; `Faded` if a lower-order upstream bay in the same rift group restores after this bay |
| `Restored` | `Restored(b)` true | Inspect; no further layer work | `Faded` if an upstream rift bay restores later |
| `Faded` | Downstream rift bay drained | Repaint with cached recipe (one press) or mix again; undo is disabled for this automatic fade | `Painted`/`Restored` after repaint; if `undercoat` required, the undercoat remains and only the glaze must be repainted |

`Restored(b) = CleanDone ∧ (¬tear ∨ Mended) ∧ (overpaint = ScrapedStrokes) ∧ (¬undercoat ∨ UndercoatPainted) ∧ FinalPaintMatches ∧ ¬DrainedByLaterUpstream`. Rift handling is described in §3.7.

**Painting state (`SYS-004`, `SYS-003`)**

| State | Entry condition | Player actions | Exit |
|---|---|---|---|
| `Locked` | Prerequisite not met | View on Studio Wall; see unlock hint | Prerequisite complete → `Available` |
| `Available` | Prerequisite met | Preview, open Restoration Easel | Entering easel → `Unrestored` |
| `Unrestored` | In easel; ≥1 bay not restored | All restoration actions | All bays restored → `Awakened`; leave → saved as `Unrestored` |
| `Awakened` | All bays restored | Enter Painting, leave, view gallery | Enter Painting → `MemoryWorldActive`; leave → saved as `Awakened` |
| `MemoryWorldActive` | Player stepped through | Move, anchors, Echo, Memory Focus, leave | Claim Memory Thread → `Completed`; leave early → saved as `Awakened` |
| `Completed` | Memory Thread claimed | View, replay memory world for journal, re-enter to claim missed Echo | Stays `Completed`; no Chroma paid twice |
| `BonusUnlocked` (Marginalia) | Chapter completed | Same as `Available` | Same as story path |

**Whole-game flow (`SYS-001`):** `Boot → Splash → Main Menu → Studio Hub → Studio Wall → Preview → Restoration Easel (↔ Colour Laboratory, Clue, Hint, Pause) → Awakened → Portal → Memory World (↔ Anchor, Story, Pause) → Complete → Studio Hub → … → Final Choice → Ending → Credits → Main Menu`. Any screen in a run reaches Pause, and Back follows the UI stack rules in `screens-and-ui.md`.

### 3.6 Chain and escalation rules
A cosmetic **restoration chain** increments by 1 each time a bay becomes `Restored`, capped at 6, and resets to 0 when the player leaves the painting, makes a Clouded mix, or triggers a wrong-weave return. Each chain step plays the next note of the D-major pentatonic ladder (D5, E5, F#5, A5, B5, D6) and uses the next colour-combo step, up to step 4; the ladder then stays at D6 with step 4 at reduced intensity until the painting awakens (step 5) or the chain resets. Chain level never changes Chroma or rewards. A 150–300 ms quiet dip precedes painting awakening and the Restored music sting.

### 3.7 Rift ordering (Chapter 4)
A rift group is an ordered chain of bays (for example `R3: B6 → B7 → B8 → B9`) drawn on the canvas as grey tendrils with amber arrows from source to tip. Restoring any order is allowed, but when a bay at order *n* restores, every already-restored bay in the same group at order *m > n* becomes `Faded`: its colour drains to grey and it must be repainted. The recipe stays pinned on the Clue Card, so repainting is a single hold-to-fill press (or one hold-free press); no re-mixing is required. A bay whose `undercoat` exists keeps the undercoat. When every bay in the group is `Restored` at once, the tendrils retract (`ANM-GP-018`, `SFX-GP-023`). No timer is involved. Colours withdrawn by a rift do **not** count as failed actions and do **not** reset the restoration chain.

### 3.8 Edge cases
- **Rapid taps / double clicks:** screen-changing buttons debounce 300 ms; Mix debounces until the 320 ms swirl resolves; Enter Painting accepts one press; ending choice locks 300 ms after confirmation.
- **Zero vials / one vial / four vials:** Mix with fewer than 2 shows a caption; a 4th vial is refused without clearing the well; a 3rd vial that is not a legal tone modifier produces a Clouded mix on Mix.
- **Duplicate vials:** only accepted as the third modifier vial; the well shows two identical bottles side by side.
- **Wrong tool:** clicking a bay with a tool that has no matching layer shows a short caption (“This bay needs the Soft Fan first.”) with no sound punishment and no state change.
- **Paint on an unstable bay:** blocked; no paint is consumed; the caption states the missing layer.
- **Undo after awakening:** the Undo stack clears at Awakening; the painting cannot regress once Awakened.
- **Leaving mid-painting:** Pause → Return to Studio or Return to Main Menu saves the exact bay states; re-entering restores cursor position and camera to the last bay worked.
- **Leaving the memory world before the focus:** no thread is awarded; re-entering resumes at the world entrance with restored anchors still restored and Echo still claimable; no Chroma is lost.
- **Pause during animation:** pause waits for a 0.5 s safe point in any non-interruptible VFX (awakening, thread ribbon, seal stamp) and then freezes; saving is allowed only in a stable state.
- **App background / focus loss:** world pauses, music mutes, save is flushed when stable; returning resumes on Pause overlay (never during a timed input — there are none).
- **Storage write failure:** shown via `SCR-ERROR-01` with Retry and Continue-without-saving; the session stays playable; automatic backup attempted.
- **No valid state / corrupted save:** load `.bak`; if both fail, show recovery dialog with New Story and Quit; preserve the corrupt file as `save.corrupt` for support (no personal data).
- **Restart / quit:** there is no destructive “restart painting”; Reset Bay is the local reset. Quit from Pause returns to the Main Menu with a save; the only confirmation dialogs are New Story over an existing save, and Quit to Desktop from the Main Menu.

## 4. Objects, obstacles, collectibles and helpers

No physics objects exist; physics columns are `N/A — state-based puzzle; no rigidbodies or collision simulation`.

| Object ID | Name | Category | First level | Behaviour and states | Physics values | Counter-play | Earning / use / limit | Psych rationale | Animation / sound IDs |
|---|---|---|---|---|---|---|---|---|---|
| `OBJ-001` | Grime layer | Bay layer | LVL-01-01 | `Present → PartlyCleaned → Cleaned`; opacity mask driven by Soft Fan radius | N/A — state-based | Soft Fan; hold-to-fill 600 ms | Unlimited; covers whole bay, no resource | Competence: visible immediate progress (Research: self-determination) | ANM-GP-001, ANM-FX-001, SFX-GP-001/002 |
| `OBJ-002` | Tear seam | Bay layer | LVL-01-03 | `Torn(weave) → Mending → Mended`; weave is Linen, Cross or Herringbone | N/A — state-based | Linen Needle + matching weave patch | Unlimited retries; wrong patch springs back | Competence and pattern recognition (Heuristic: flow) | ANM-GP-002/003, ANM-FX-002, SFX-GP-003/004 |
| `OBJ-003` | Overpaint layer | Bay layer | LVL-01-02 | `Covered(1–2 strokes) → PartlyScraped → Revealed` | N/A — state-based | Palette Knife along marked arrows | Unlimited; no resource | Curiosity: uncover hidden truth (Limited) | ANM-GP-004/005, ANM-FX-003, SFX-GP-005/006 |
| `OBJ-004` | Restoration bay | Paint target | LVL-01-01 | Sealed → Cleaned → Stable → UndercoatPainted → Painted → Restored ↔ Faded | N/A — polygon mask + state | Correct tool, clue, hue, tone and order | Unlimited; 3–9 bays per painting | Competence; clear sub-goal (Limited: goal gradient) | ANM-GP-009/010/011, ANM-FX-006/007, SFX-GP-012/013/014/015 |
| `OBJ-005` | Base pigment vial | Mixer input | LVL-01-01 | Idle → Selected → Poured → Rinsed; six pigments | N/A — state-based | Choose by hue clue and recipe chart | Unlimited; max 3 in well | Autonomy and experimentation (Heuristic) | ANM-GP-006, ANM-FX-004, SFX-GP-007/008 |
| `OBJ-006` | Memory hue target | Clue / output | LVL-01-01 | Hidden → Clued → Mixed → Applied; seven hues | N/A — state-based | Read icon, pattern, name and clue text | Unlimited; target pinned on Clue Card | Competence; non-colour readable (Research: self-determination) | Clue card slide; SFX-GP-010/016 |
| `OBJ-007` | Tone badge | Clue / modifier | LVL-02-01 | Hidden → Clued; Pure, Pale, Deep | N/A — state-based | Add third vial per badge icon | Unlimited | Mastery ramp (Heuristic: flow) | Badge stamp; SFX-GP-010 |
| `OBJ-008` | Mixing well | Mixer workspace | LVL-01-01 | Empty → 1 vial → 2 vials → 3 vials → Mixed / Clouded → Empty | N/A — state-based | Mix button; remove vial to retry | 3 slots; no cost | Safe experimentation (Research: autonomy) | ANM-GP-007/008, ANM-FX-005, SFX-GP-009/010/011 |
| `OBJ-009` | Colour Laboratory bench | Studio station | LVL-01-01 | Dormant (Ch1) → Awake → Restored via UP-05 | N/A — interactable | Interact to open SCR-MIX-01 | Always available in Restoration | Ownership and place attachment (Heuristic) | ANM-UI-003/004; SFX-UI-003/004 |
| `OBJ-010` | Restoration easel | Studio station | LVL-01-01 | Idle → In use → Awakened | N/A — interactable | Interact to open active painting | One painting at a time; unlimited switching | Ownership (Heuristic) | ANM-GP-013, SFX-GP-019 |
| `OBJ-011` | Painting / portal | Core object | LVL-01-01 | Locked → Available → Unrestored → Awakened → Completed; damaged/restored art | N/A — interactable | Browse Studio Wall; Enter Painting when Awakened | 24 story + 4 Marginalia | Curiosity; narrative transportation (Heuristic) | ANM-GP-012/013/014, SFX-GP-019/020 |
| `OBJ-012` | Mend Anchor | Memory-world anchor | LVL-01-01 | Dormant → In progress → Restored | N/A — interactable | Hold-drag thread to matching anchors (hold-free: press anchor) | 1 required per memory world | Competence; continuity with core loop (Heuristic) | ANM-GP-015, ANM-CHAR-005, SFX-GP-021 |
| `OBJ-013` | Colour Anchor | Memory-world anchor | LVL-01-01 | Dormant → In progress → Restored | N/A — interactable | Quick two-vial mix for the shown hue card, then apply | 1 required per memory world | Competence; transfer of learning (Limited) | ANM-GP-015, ANM-CHAR-006/007, SFX-GP-022 |
| `OBJ-014` | Echo Anchor | Optional collectible | LVL-01-01 | Hidden glimmer → Inspected → Claimed | N/A — interactable | Inspect with Loupe or interact; one tap | Once per painting (+10 Chroma); 4 are Keepsake Threads | Curiosity; optional mastery (Limited) | ANM-GP-016, ANM-FX-002, SFX-GP-018, HAP-008 |
| `OBJ-015` | Memory Focus / thread spool | Reward object | LVL-01-01 | Waiting (at least one required anchor left) → Ready (both anchors restored) → Claimed | N/A — interactable | Interact; after claim plays 2-line beat | Once per painting, 28 total | Relatedness and closure (Heuristic: peak-end) | ANM-GP-017, ANM-FX-008, SFX-GP-017, HAP-007 |
| `OBJ-016` | Rift tendril / chain | Chapter 4 constraint | LVL-04-01 | Active → Retracted; bays carry order 1..n | N/A — state-based | Restore upstream-to-downstream; repaint faded bays from cache | No cost; no timer | Mastery of ordering and consequence (Heuristic: flow) | ANM-GP-011/018, AST-VFX-009, SFX-GP-015/023 |
| `OBJ-017` | Studio Wall node | Navigation | Studio | Locked → Available → In Progress → Restored; seal pips | N/A — UI node | Select; locked nodes show prerequisite | 28 nodes | Ownership and progress visibility (Limited) | ANM-UI-011/012, SFX-UI-002/005 |
| `OBJ-018` | Studio restoration prop | Cosmetic progression | Studio | Unpurchased → Purchased → Visible in hub | N/A — UI purchase with Chroma | Buy from Studio Restorations panel; optional | 12 items, 40–150 Chroma each | Ownership and place attachment (Heuristic) | Ambient ENV loops; SFX-UI-008 on unlock |
| `OBJ-019` | Memory Journal | Collection UI | Studio | New entry badge → Read | N/A — UI | Open; view paintings, threads, Keepsakes, Echo notes, story replay | Permanent; no missable lore | Completion and reflection (Heuristic) | ANM-GP-020; SFX-UI-003/004 |
| `OBJ-020` | Keeper's painted door | Final story object | LVL-04-06 | Sealed → Open for choice → Ending selected | N/A — state-based | Interact to open SCR-CHOICE-01 | Once; three endings via choice/replay | Autonomy and closure (Limited) | ANM-CHAR-017; SFX-GP-019; MUS-008 |

## 5. Physics and determinism

**N/A — not a physics game.** There are no rigidbodies, colliders used for puzzle outcomes, joint chains or physics-driven animations. All restoration, mixing, rift-ordering, unlock and ending outcomes are deterministic state-machine rules (`SYS-004`, `SYS-005`, `SYS-009`) operating on stable IDs and integer state. Consequences:

- Bay masks are authored polygons plus 8-bit paint-coverage masks at 512×288 per painting; coverage improves by brush radius and auto-fill threshold, but **outcomes depend only on boolean state**, never on pixel accuracy. A player who paints 55% of a bay and holds 600 ms auto-completes it; the same input on any device yields the same state.
- Mix validation compares multisets of vial IDs, not RGB distance; there is no hardware colour dependency.
- Rift, unlock and economy rules use deterministic ordering and integer Chroma; no random outcomes.
- VFX variation uses a per-painting seeded counter (`seed = hash(paintingId) + bayIndex*31 + step`) so replay tests can reproduce particle counts, not gameplay state.
- Automated EditMode tests replay the 8 canonical sample paintings from `data/paintings.json` with the same state machine; PlayMode tests replay the three prototype paintings twice on two resolutions and require identical final state and seals.

## 6. Tutorial and onboarding

**Tutorial principles:** learn by doing; one new idea per bay or painting; explanatory captions of no more than 14 words; no timer and no fail; tutorial is ad-free (there are no ads at all); skippable at any time via Pause → Skip Tutorial; replayable from Settings → Replay Tutorial and from the Journal; a returning player with `tutorial_complete=true` never sees scripted tutorial steps again unless they choose replay.

### 6.1 Tutorial sequence — LVL-01-01 Harbor at Low Tide (12 steps)

| Step | Screen / target | Exact prompt (max 14 words per line, max two lines) | One idea taught | Safe practice moment | Exit condition |
|---|---|---|---|---|---|
| T1 | SCR-PREVIEW-01 → SCR-RESTORE-01, framing the canvas | “This painting is asleep under dust and damage.” / “Restore its bays to wake the memory inside.” | Goal of restoration | Elio can look around; no timer | Player presses Restore |
| T2 | Tool tray → Soft Fan → B1 Clouded sail | “Choose the Soft Fan, then hold on the dusty bay.” | Cleaning reveals what is hidden | Cleaning can be stopped anytime; progress persists | B1 cleaned |
| T3 | Keeper's Loupe on B1 | “Hold the Loupe over the cleaned bay to read its Memory Echo.” | Clue cards name the missing colour | Re-reading is free | Clue card opened |
| T4 | Clue card → Colour Laboratory button | “The wave icon means Tide. Open the Colour Laboratory.” | Icon + name + pattern carry meaning, not colour alone | Back returns without losing state | Colour Lab open |
| T5 | Pigment rack → Mixing well → Mix | “Add Ultramarine and Bone White, then press Mix.” | A hue uses two base pigments | Vials can be removed; Clouded mix rinses free | Tide mixed |
| T6 | B1 on canvas, Round Brush | “Select the Round Brush and hold on the bay to paint.” | Mixing becomes restoration | Hold 600 ms auto-fills; undo available | B1 Restored |
| T7 | Tool tray → Linen Needle → B2 Torn quay wall | “Torn canvas needs matching weave. Drag the square-grid patch to the seam.” | Tears need the matching canvas weave | Wrong patch springs back and explains | B2 mended and painted Hearth (prompt: “Now mix warm stone: Umber and Bone White”) |
| T8 | B3 Faded sun crest | “The sun crest needs Ochre and Bone White. Restore it.” | Transfer without hand-holding | Hints available but not auto-shown | B3 Restored; painting awakens |
| T9 | Awakened painting → Enter Painting button | “The painting is awake. Press Enter Painting to step inside.” | Restoration opens a memory world | Can leave and return; no loss | SCR-WORLD-01 entered |
| T10 | Memory world → Mend Anchor | “The rope bridge is torn. Hold and drag the linen thread across the break.” | Core mend skill transfers into the memory | Wrong anchor releases cleanly | Mend Anchor restored |
| T11 | Memory world → Colour Anchor | “The wave crest has faded. Mix Tide and paint it back.” | Core colour skill transfers into the world | Recipe shown; trial and error free | Colour Anchor restored; Memory Focus becomes Ready |
| T12 | Optional Echo → Memory Focus | “The glimmer is an optional Echo. Inspect it, then claim the Memory Thread.” | Optional curiosity is welcomed, not demanded | Echo can be skipped; Focus shows Ready | Memory Thread claimed; two-line beat; Complete summary explained (Restored, Attuned, Unaided) |

**Accessibility variants:** every prompt appears as a subtitle-style caption at 100–150% scale with a shape icon; tutorial hand/arrow has a static reduced-motion form; all prompts work with keyboard focus, gamepad focus and sound off; hold gestures obey hold-free mode; colour is never the only cue.

### 6.2 First ten content units — teaching cadence

| # | Level | New idea taught | Tutorial or guided step | Safe practice | Exit condition |
|---|---|---|---|---|---|
| 1 | LVL-01-01 Harbor at Low Tide | Clean, mix two-pigment hue, paint, enter memory, anchors, Echo | T1–T12 above | B1–B3, two required anchors, optional Echo | Memory Thread + summary |
| 2 | LVL-01-02 The Unfinished Portrait | Palette Knife scrapes overpaint; overpaint hides a clue | One prompt on B2 (“Hold and drag along the grey mark to scrape it.”) plus clue popup | B2 and B4 overpaint strokes | Portrait restored (not scripted after first overlay) |
| 3 | LVL-01-03 The Sleeping Wood | Linen Needle with weave matching | One prompt when first tear is tapped with wrong tool; Clue Card shows weave icon | B1 and B3 tears | Mosskin awakened |
| 4 | LVL-01-04 The City That Went Quiet | Herringbone weave; Violet = Ultramarine + Carmine; optional Keepsake | Clue card on B1 names “zigzag V rows”; no other popup | B1, B4, B5 | Chapter 1 midpoint; KT-01 findable |
| 5 | LVL-01-05 The Lighthouse Keeper's Daughter | Bleed clue: restoring neighbour reveals hidden hue | Caption on locked clue: “Restore the bay beside it first.” | Bay 2 → bay 4 chain | Lighthouse memory restored |
| 6 | LVL-01-06 The Keeper's First Door | Combined Chapter 1 tools; the Colourless edge; Tone Bench unlocks | One summary popup at end: “New at the Colour Laboratory: Pale and Deep.” | All five bays | Chapter 1 complete; LVL-02-01 and LVL-X-01 unlock |
| 7 | LVL-02-01 Orchard in First Frost | Pale adds Bone White; Deep adds Lamp Black (third vial) | Three-step guided overlay on B1, B2, B4 | B1–B5 | Chapter 2 tone mastered |
| 8 | LVL-02-02 The Rain-Written Letters | Bleed chain across three adjacent bays | One caption when a hidden clue is tapped: “Colour flows from its neighbours.” | B1 → B2 → B3 chain | Letters restored |
| 9 | LVL-02-03 The Dancer in the Blue Hour | Conflicting clue resolved by scraping overpaint first | Clue card shows both icons with “one is hiding”; no solution given | B2 overpaint then B2/B5 clues | Dancer restored |
| 10 | LVL-02-04 The Glasshouse at Noon | Three-vial mixes with a bleed clue under leaves | One prompt on first three-vial mix: “Three vials: the hue pair plus the tone vial.” | B3 bleed then B4/B5 mixes | Glasshouse restored; Chapter 2 midpoint |

## 7. Hints, undo and assist

### 7.1 Hints
- **Where:** HUD Hint button (always visible in Restoration and Memory World, never hidden behind a menu), `H` key, gamepad Y. In Memory World a hint points to the next required anchor or the Focus.
- **Cost:** none. Hints are free and unlimited. No rewarded ads, no hint packs, no currency sink.
- **Source:** hint text is generated directly from the authoritative bay target and state data in `data/paintings.json`; because the same data defines the target and validates the mix, a hint cannot disagree with the solution.
- **Three tiers on one card:**
  - **Tier 1 — Nudge:** names the next unfinished layer/bay, e.g. “This bay needs the Soft Fan first.” or “The canvas is torn. Match the weave pattern.”
  - **Tier 2 — Recipe:** names the hue, tone and exact vial recipe, e.g. “Tide Pale: Ultramarine + Bone White + Bone White (third vial is the Pale modifier).”
  - **Tier 3 — Guide:** highlights the exact next target on the canvas and lists the vials to select in order (for double-wash, shows undercoat then glaze; for rifts, shows source-to-tip order).
- **Tier logic by bay state:** dirty → Tier 1 names Soft Fan, Tier 2 names the bay and progress, Tier 3 highlights bay + tool. Torn → Tier 1 names Linen Needle, Tier 2 names the weave, Tier 3 highlights the correct weave patch and anchors. Overpaint → Tier 1 names Palette Knife, Tier 2 marks the remaining strokes, Tier 3 highlights each stroke in order. Stable/undercoat → Tier 1 names the next coat, Tier 2 gives hue + tone + recipe, Tier 3 highlights vials and target bay. Wrong rift order → Tier 1 says “Start at the arrow’s tail,” Tier 2 highlights the upstream source bay, Tier 3 outlines the full chain.
- **Effect on seals:** pressing Hint once marks the painting as hinted and removes only the cosmetic **Unaided** seal. Chroma and completion are unaffected. “Gentle Guidance” (accessibility setting) auto-shows Tier 1 captions and halo without counting as a hint.
- **Close:** Esc / B / Close; hint state does not persist as a modal.

### 7.2 Undo and Reset Bay
- **Undo (`CTRL-13`):** reverses the last discrete restoration action in the current painting: one clean stroke-completion, one scraped stroke, one thread snap, one paint fill, one vial change or one whole-bay restoration caused by the last action. Stack depth 20. If undoing a bay restoration, the painting returns from Awakened to Unrestored only if it had already awakened in the same session and the Awakening animation is not yet locked in a non-interruptible safe point; after leaving the easel the Awakened state is permanent. Undo never affects Chroma, hints-used count, seals already awarded, story beats, economy purchases or the Journal.
- **Reset Bay (`CTRL-14`):** resets one bay to its cleaned/stable state (grime not restored, structural work kept if already done; if the player wants the full bay back, Reset Bay after undo is not needed because cleaning is never required twice). Reset clears paint and undercoat, keeps cached recipe. Free, instant, no confirmation.
- **Leaving the painting** keeps every bay state; no “restart from scratch” exists.

### 7.3 Auto-assist
- After **3 wrong actions in the same bay** within one painting visit (a Clouded mix, a wrong weave patch, or a paint attempt blocked for the same reason), show a small dismissible card: “Need a nudge? [Show Nudge] [Keep Trying]”. The card appears once per bay per visit. **Show Nudge** uses the normal Hint path: it opens Tier 1, counts as a hint and hides only the cosmetic Unaided seal; Chroma is unchanged. **Keep Trying** dismisses the card for that bay for the rest of the visit. The card states: “Using a hint hides only the Unaided seal. Chroma is unchanged.”
- After **5 wrong actions in the same bay**, the bay caption strip surfaces the Tier 2-style recipe for 5 seconds. This is automatic environmental assist, not the Hint button: it never removes the Unaided seal and never changes Chroma. The Unaided seal means “I asked for hints”, not “I struggled silently” (DEC-012).
- Never nag; never offer a purchase; never show near-miss prompts on chance outcomes (there is no chance).

## 8. Failure and recovery

There is **no fail state and no lose screen**. The following rejection-and-recovery table defines every negative outcome:

| Situation | Feedback | State after | Recovery | Retry target |
|---|---|---|---|---|
| Clouded mix | ANM-GP-008, SFX-GP-011, HAP-006, caption “Clouded — rinse and try again.” | Well empty; vials unlimited; bay unchanged | Re-select vials; hint available | Immediate (< 1 s), same bay |
| Wrong weave patch / wrong anchor | Thread springs back, SFX-GP-003 soft drop, caption names the required weave pattern | Tear unchanged; no penalty | Select correct patch; press Hint if wanted | Immediate |
| Paint / glaze on unstable bay | Brush pauses at bay edge, SFX-UI-002 soft tap, caption “This bay needs mending first.” or “Paint the undercoat first.” | No paint consumed; state unchanged | Complete missing layer; cached target remains | Immediate |
| Scrape outside overpaint | No action or tiny dust puff | Unchanged | Drag along arrow stroke | Immediate |
| Downstream rift bay fades | ANM-GP-011, SFX-GP-015, caption “The current pulled this colour back. Repaint from the source.” | Bay `Faded`; recipe cached | Repaint upstream first, then one-press repaint downstream | One press |
| Leave mid-painting or mid-world | Save toast “Progress saved” | Saved in place | Re-enter from Studio Wall / Enter Painting | < 2 s load |
| Save write error | `SCR-ERROR-01` plain-language message, Retry / Continue without saving | Session stays playable; last good save intact | Retry; continue and save later | Immediate |

**Near-miss feedback:** only factual progress statements generated from state: “Bay 2 of 5 restored”, “Undercoat done — glaze next”, “1 anchor left before the Memory Focus”. No fabricated percentages, no chance-based near-miss, no paid continue.

## 9. Mechanic list and rationale

| Mechanic ID | Name | Description and rules | Introduced level | Mastery arc | Psych rationale (need, principle, evidence strength) | UX risk and mitigation |
|---|---|---|---|---|---|---|
| `MECH-001` | Diagnose and clean | Loupe reads Memory Echo clue after/when a bay is clean; Soft Fan removes grime via hold-drag or 600 ms auto-fill | LVL-01-01 | First: clean one bay; Practice: clean larger/multi-layer bays; Expert: reads the whole painting and works out bay order at a glance | Competence, curiosity; clear sensory feedback and small wins (Research: self-determination; Heuristic: flow) | Chore risk if every bay is all-grime; later paintings drop optional grime layers and add overpaint/tones (RSK-001) |
| `MECH-002` | Mend with matching weave | Choose Linen, Cross or Herringbone patch matching the tear icon/pattern; drag to seam anchors | LVL-01-03 | First: linen only; Practice: cross and herringbone; Expert: instant pattern match under double-wash load | Competence; pattern recognition and tactile satisfaction (Heuristic) | Frustration if pattern is unclear; each weave has icon + pattern + text name, snap generous 28 px |
| `MECH-003` | Scrape overpaint | Drag Palette Knife along 1–2 grey strokes; reveal clue and true colour | LVL-01-02 | First: one stroke; Practice: two strokes and conflicting clue; Expert: prioritises overpaint before other work | Curiosity and competence; information reveal (Limited: curiosity gap) | Could feel like erasing the painting; use warm gold flecks and clear “what was hidden” reward (RSK-002) |
| `MECH-004` | Mix memory hues | Select two of six base pigments matching one of seven fixed recipes; wrong mixes rinse free | LVL-01-01 | First: Tide (two vials); Practice: all seven hues; Expert: recalls recipes from icon/clue without the chart and chains them | Competence and autonomy; safe experimentation (Research: autonomy; Heuristic: mastery) | Pure memorisation or tedious menu; recipe chart always available on the Colour Lab, clues use icons + patterns, no timing (RSK-002) |
| `MECH-005` | Tone modifiers | Pale adds a third Bone White vial; Deep adds a third Lamp Black vial; Pure uses two | LVL-02-01 | First: recognise feather/droplet; Practice: three-vial mixes; Expert: reads hue+tone together at speed | Mastery; layered thinking (Heuristic: flow/sawtooth) | Overload if introduced earlier; dedicated tutorial painting LVL-02-01 with one cue at a time |
| `MECH-006` | Paint a bay | Hold Round Brush on a stable bay; 600 ms auto-fill; painting blocked until layer prerequisites met | LVL-01-01 | First: paint one bay; Practice: multi-layer bays; Expert: sequencing around rifts and glazes | Competence and ownership; immediate visible beauty (Heuristic: ownership) | Mask painting can feel fiddly; outcome is boolean and auto-fill is generous; hold-free mode available |
| `MECH-007` | Double-wash | Mix and paint undercoat, then mix and paint glaze; wrong order is blocked | LVL-03-01 | First: two-step single bay; Practice: mixed undercoat/glaze tones; Expert: plans undercoat while reading clues | Mastery and depth; “truth and how we tell it” thematic link (Limited: narrative transportation) | Extra steps multiply time; only 5–7 bays and some glazes reuse remembered recipes; prototype tests pacing before scaling |
| `MECH-008` | Rift ordering | Ordered bay chains; restoring upstream fades already-restored downstream bays, which repaint from cache in one press | LVL-04-01 | First: 2-bay chain; Practice: 3-bay chains; Expert: 4-bay chain inside the final 9-bay painting | Competence and planning (Heuristic: flow) | Could feel punishing; no cost, no timer, recipe cached, caption explains kindly; prototype/LVL-04-01 tests ease |
| `MECH-009` | Awaken and enter painting | Last bay awakens; press Enter Painting for a 1.4 s portal into the memory diorama | LVL-01-01 | Every painting; spectacle varies by chapter world and story | Relatedness, curiosity; reward for completion (Limited: narrative transportation; Heuristic: peak-end) | Portal could drag on replay; re-entry from the Awakened state is one press and can be skipped after first view |
| `MECH-010` | Memory Anchors and Echo | Two required anchors (Mend, Colour) + optional Echo + Memory Focus thread + two-line beat | LVL-01-01 | First: guided; Practice: search 2.5D diorama for the three markers; Expert: finds Echo before Focus and collects Keepsakes | Relatedness, curiosity, completion (Limited: narrative transportation; Heuristic: ownership) | Diorama repetition risk; 4 chapter sets with painting-specific overlays, 60–90 s per world, skippable story beats |
| `MECH-011` | Hints, Undo, Reset and Assist | Free 3-tier hints, 20-step undo, instant bay reset, auto-assist after 3/5 wrong actions | LVL-01-01 | Players self-serve; no resource management | Autonomy and competence; reduces shame/frustration (Research: self-determination) | Hint use as stigma; Unaided is cosmetic only, Chroma never reduced, Gentle Guidance never counts as hint |
| `MECH-012` | Chroma and studio restorations | Earn Chroma from first completions, Echoes and chapter bonuses; spend on 12 visible studio restorations and 10 cosmetic tool finishes | LVL-01-01 (hub) | Practice: buy first window/rug; Expert: completes gallery and atelier | Ownership and autonomy; visible progress (Heuristic: ownership; Limited: goal gradient) | Economy grind or soft lock; no repeatable farm needed, all sinks optional, simulator proves no negative balances or blocked completions |
| `MECH-013` | Final memory and choice | Restore LVL-04-06, witness Maren’s explanation, choose Ending A, B or earned Ending C | LVL-04-06 | Single culminating decision after all mastered mechanics | Autonomy, relatedness, closure (Limited/Heuristic: peak-end) | Ending could feel unearned or punish curiosity; all three endings are complete and warm; C rewards optional Keepsakes/Marginalia only, never payment |

## 10. Prototype acceptance criteria

- [ ] Core loop (clean → clue → mix → paint → bay restore → enter memory → anchors → Thread → summary) is playable end-to-end in the Gate 4 greybox for LVL-01-01.
- [ ] Overpaint (LVL-01-02) and Pale/Deep tones (compressed LVL-02-01) are playable with real rules and feedback.
- [ ] Win / no-fail / pause / exit / save / return paths work; no lose screen exists; Reset Bay, Undo and hints are free and unlimited.
- [ ] The one thing that must be fun — the tactile restoration "aha" and stepping into the painting — is the first thing tested.
- [ ] Every mechanic has a Psych Rationale and edge case recorded in this file.
- [ ] No unsupported feature (daily loop, ads, multiplayer, combat, physics, procedurally generated content) is included.
- [ ] Prototype gate result is recorded honestly in `test-notes.md`; current outcome is `HOLD — awaiting prototype test results`.

## Acceptance checklist (module)
- [x] Core loop and play layers are stated, with N/A reasons for Daily and any missing layer.
- [x] Every input has a control ID, device equivalents, tolerances and edge cases.
- [x] Rules include exact win/no-fail conditions, seals, pigment grammar, state transitions, chain rules, rift rules and edge cases.
- [x] Objects table covers every gameplay object, layer, anchor and collectible with Psych Rationale and real ANM/SFX IDs.
- [x] Physics/determinism is explicitly N/A with the deterministic state rules defined.
- [x] Tutorial plan covers the first 10 content units with exact prompts, one idea per step, skippable/replayable rules and accessibility variants.
- [x] Hints, undo, reset and auto-assist are free, bounded and do not block completion.
- [x] Failure/recovery covers every rejection state without a fail screen.
- [x] Every mechanic has an ID, mastery arc, Psych Rationale and UX risk.
- [x] Prototype acceptance criteria are concrete and align with Gate 4; current Gate 4 is HOLD.

**Compliance note:** This file implements `modules/mechanics-and-interaction.md`; reward timings and ladder values are cross-referenced to `reward-map.md` / `references/game-feel-and-reward.md` and not re-owned here. All numeric tolerances and totals are `ASM` until prototype/tuning evidence replaces them.
