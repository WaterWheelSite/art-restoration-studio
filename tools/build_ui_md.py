"""Build screens-and-ui.md with all 24 screen specifications, tokens and Unity UI plan."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / ".docs" / "gameplan"
CONTRAST = json.loads((DOCS / "data" / "contrast-results.json").read_text(encoding="utf-8"))

S = []

def screen(**kw):
    S.append(kw)

screen(id="SCR-SPLASH-01", name="Splash / boot", purpose="Show studio mark while Boot loads settings, save and localisation.",
       reqs="REQ-021, REQ-023", pre="Application start.",
       layout="Full-screen 1920×1080 warm ink background; centered painted studio-window splash; 64 px amber loading bar below; version text bottom-right 22 px.",
       elements="`AST-UI-025` splash, `AST-UI-024` logo lockup, `AST-UI-031` progress fill, `AST-FONT-001/002`; loading label 28 px.",
       states="Loading (bar animates), Ready (auto-advance after 1.2 s or any input after 0.8 s), Error (save read issue → `SCR-ERROR-01`).",
       actions="Any confirm/click after 0.8 s → `SCR-MENU-01`; no purchase, consent or ad path.",
       anim="`ANM-UI-001` screen fade-in 320 ms; `ANM-UI-014` progress fill. No camera motion.",
       sounds="`MUS-001-A` fades in at 1500 ms; no SFX required.",
       back="Back is ignored on splash; Alt+F4 follows OS close; save is not written here.",
       edge="Slow disk delays Ready up to 8 s then shows `SCR-ERROR-01`; focus loss pauses fade; reduced motion uses static splash and text; no flashing.",
       a11y="Splash is decorative; loading state is announced as “Loading Art Restoration Studio”; text scale 100–150%; no interaction required.", analytics="N/A — no telemetry.")
screen(id="SCR-MENU-01", name="Main Menu", purpose="Entry point: continue, start, settings, credits, quit; shows honest progress.",
       reqs="REQ-021, REQ-022, REQ-039", pre="Boot complete.",
       layout="Studio far/mid layers (`AST-ENV-001/002`) with painted backdrop; left-aligned panel from x=96 to x=760, y=180–900; title lockup top-left; Continue is largest (420×96) with last painting title + Chroma chip; New Story, Settings, Credits, Quit below; version + “Offline single-player” bottom-right; no analytics/ads/consent.",
       elements="`AST-UI-024`, `AST-UI-001` primary, `AST-UI-002` secondary, `AST-UI-003` icon, `AST-UI-004` theme card, `AST-UI-036` chip, `AST-OBJ-*` decorative, 3D Elio idle at right.",
       states="No save: Continue hidden, New Story primary. Save exists: Continue primary with last painting and Chroma. Settings open overlay; confirm dialog for overwrite/quit.",
       actions="Continue → `SCR-STUDIO-01` (resume at Studio Hub); New Story → `SCR-CONFIRM-01` if save exists, else intro beat `STB-001` → `SCR-STUDIO-01`; Settings → `SCR-SETTINGS-01`; Credits → `SCR-CREDITS-01`; Quit → `SCR-CONFIRM-01`.",
       anim="`ANM-UI-001` fade-in; `ANM-CHAR-001` Elio idle; `ANM-ENV-001..004` ambient loops (pause when Settings open); button states `ANM-UI-005..009`.",
       sounds="`MUS-001-A` loop, `SFX-UI-001/002`; duck 6 dB when confirm opens.",
       back="Esc/Back on clean menu opens quit confirmation; if a popup is open, closes popup first.",
       edge="Rapid Continue clicks debounced 300 ms; no save → Continue disabled with caption “No story yet”; 16:10 and 21:9 center panel, no clipping; focus loss pauses ambient and ducks audio.",
       a11y="Initial focus on Continue (or New Story); tab order Continue → New Story → Settings → Credits → Quit; visible 4 px focus ring; screen-reader labels include “Continue — Chapter 2, The Rain-Written Letters”; reduced motion stops ambient drift and Elio idle sway.", analytics="N/A — no telemetry.")
screen(id="SCR-STUDIO-01", name="Studio Hub — Vell Atelier", purpose="Side-scrolling home base: choose paintings, restore the room, review the Journal, feel ownership.",
       reqs="REQ-001, REQ-016, REQ-018, REQ-019, REQ-020", pre="New Story started or Continue.",
       layout="1920×1080 side view: 4 studio parallax layers, 3D Elio on Z=0 plane at x=420 on entry; interactable hotspots with floating labels: Studio Wall (x=1080, y=420), Restoration Easel (x=780), Colour Laboratory bench (x=1420), Journal table (x=260), Studio Restorations board (x=1560); top-left small Chroma chip + chapter ribbon; bottom-center contextual prompt; no minimap.",
       elements="`AST-ENV-001..004` layers, `AST-ENV-021..032` restoration overlays, `AST-MESH-001` Elio, `AST-MESH-006..008` props, `AST-MESH-010` frames, `AST-UI-036` Chroma chip, `AST-UI-004` chapter ribbon, `AST-UI-034` hotspot markers.",
       states="Studio tier 0–4 by chapter progress + individual UP overlays; hotspots shown always with marker, hidden labels until within 2.2 m; no interactive state while dialogue popup open.",
       actions="Move Elio (A/D, stick, click floor); Interact E/A: Easel → active painting or `SCR-WALL-01` if none; Studio Wall → `SCR-WALL-01`; Colour Lab → `SCR-WALL-01` with Colour Lab focus or open last painting's mix; Journal → `SCR-JOURNAL-01`; Restorations board → `SCR-STUDIO-01` slide-over panel; Pause → `SCR-PAUSE-01`.",
       anim="`ANM-CHAR-001/002` idle/walk; `ANM-ENV-001..004` ambient; `ANM-UI-003` slide-over panel; UP overlay alpha fade 500 ms.",
       sounds="`MUS-001-A` (+ `MUS-001-B` if UP-09 owned); `SFX-UI-001/002`; soft brush-tap footsteps.",
       back="Esc/Start opens Pause; click-to-move cancelled by Esc or movement key.",
       edge="Hotspot overlap at x=780/1080 resolved by nearest marker within 1.2 m; popup pauses movement; rapid hotspot toggles debounce 300 ms; 16:10 crop keeps all hotspots within safe frame.",
       a11y="Keyboard: hotkeys W (Wall), E (Easel), C (Colour Lab), J (Journal), U (Upgrades) work from hub; focus markers have screen-reader labels; reduced motion disables ambient parallax and idle sway; high contrast adds 3 px marker outline.", analytics="N/A — no telemetry.")
screen(id="SCR-WALL-01", name="Studio Wall / painting select", purpose="Browse 28 paintings by chapter, see sealed/unlocked/in-progress/restored status and choose what to restore.",
       reqs="REQ-014, REQ-019, REQ-022", pre="From Studio Hub or Easel when no painting active.",
       layout="Full overlay on parchment panel (96 px margins): top chapter tabs (Chapter 1–4 + Marginalia) with lock state; left 2/3 grid of 4×2 painting nodes (240×180) with frame, thumbnail, title, bay progress and seal pips; right 1/3 detail card (420×640) with selected painting info, Chroma value, seals, primary button “Open Preview” / “Open Restoration”; bottom Back button.",
       elements="`AST-UI-006` panel, `AST-UI-004` tabs, `AST-UI-009` painting frame, `AST-ART-NNN-B/R` thumbnails, `AST-UI-028..030` seals, `AST-UI-001/002/003` buttons.",
       states="Locked (lock glyph + prerequisite), Available (amber marker), In Progress (bay x/y + progress bar), Awakened/Restored, Completed with seals; chapter tab locked until prior chapter's sixth Memory Thread claimed; Marginalia tab appears after Chapter 1 completes; nodes outside current chapter dimmed with lock.",
       actions="Tab click/Q-E → switch chapter; click/gamepad focus + A → select node preview; Open Preview → `SCR-PREVIEW-01`; Enter Painter (if Restored/Awakened) → `SCR-RESTORE-01`; Back → `SCR-STUDIO-01`.",
       anim="`ANM-UI-003` panel open; `ANM-UI-012` tab switch; `ANM-UI-011` locked node wiggle; `ANM-UI-014` progress fill; node hover lift 2 px.",
       sounds="`MUS-001-A`; `SFX-UI-005` tab; `SFX-UI-002` locked node; `SFX-UI-001` select/open.",
       back="Back closes to Studio Hub; tab state remembered; Esc inside detail returns focus to selected node.",
       edge="28 nodes never all on one page: grid paginates 8 per chapter tab (Marginalia 4); long translated titles wrap 2 lines and ellipsize at 2 lines with full title in detail; double click debounced 300 ms; locked tap never opens preview.",
       a11y="Nodes are focusable grid with roving tabindex and arrow-key navigation; each label includes chapter, title, status, seals; locked caption is text, not icon-only; reduced motion removes hover lift and wiggle.", analytics="N/A — no telemetry.")
screen(id="SCR-PREVIEW-01", name="Pre-painting preview", purpose="Set expectation honestly before restoring: damaged painting, memory echo, goal, new element, clues, time estimate and seals.",
       reqs="REQ-005, REQ-014, REQ-015, REQ-009", pre="Node selected on Studio Wall.",
       layout="Left 55%: damaged canvas in gallery frame, 16:9, with a small “damaged” label and bay-count badge; right 45%: title + chapter, 2-line A story beat, “What you will do” 1–2 line summary, icons for new tool/hue/tone, expected time (ASM estimate range), seals explanation, optional Echo indicator “Optional Echo: ?”; bottom buttons Restore (primary), Back (secondary).",
       elements="`AST-ART-NNN-B`, `AST-UI-009` frame, `AST-OBJ-017..021` tool icons, `AST-OBJ-007..013` hue cards, `AST-UI-028..030` seals, `AST-UI-001/002`, fonts.",
       states="First visit (full preview + beat), Revisit (summary + Resume progress), Restored (Show Journal / Re-enter memory), Locked unreachable.",
       actions="Restore / Resume → `SCR-RESTORE-01`; Back → `SCR-WALL-01`; Clue icons have tooltip explaining icon+pattern+name; no purchase or ad.",
       anim="`ANM-UI-001` fade-in; optional 600 ms static glow on the painting frame; no auto-advance.",
       sounds="`MUS-001-A`; `SFX-UI-001/002`; chapter music fades in after entering easel.",
       back="Back returns to Studio Wall; A beat can be skipped without leaving preview.",
       edge="Long titles wrap to 2 lines; time estimate shows “about 8–10 min” not precise false precision; revisits do not replay the A beat automatically; reduced motion removes glow.",
       a11y="All icons paired with text labels; estimated time read aloud; 150% text reflows panel vertically with scroll; focus starts on Restore.", analytics="N/A — no telemetry.")
screen(id="SCR-RESTORE-01", name="Restoration Easel — gameplay", purpose="Core canvas view: inspect, clean, mend, scrape, mix, paint, undo, hint and awaken one painting.",
       reqs="REQ-001..REQ-011, REQ-015, REQ-016, REQ-020", pre="Selected an available painting.",
       layout="Top HUD (y=0–88): Back/Pause icon left, title center, bay progress “3/5” + chain pips center-right, Hint button right, Chroma chip hidden (not needed here); canvas fills center 1500×844 (16:9) inside `AST-UI-009` frame at x=210–1710, y=112–956; bottom-left tool tray 5×(72×72) with active tool highlight; bottom-center caption strip; bottom-right loupe + undo + reset icon buttons; bottom bar contextual prompt. Mix opens `SCR-MIX-01` overlay.",
       elements="`AST-ART-NNN-B/R`, bay masks (runtime), `AST-OBJ-001..027` tool/vial/clue icons, `AST-UI-003` icon buttons, `AST-UI-028..030` seals, `AST-UI-031` progress fill, `AST-UI-001/002/003`, cursor assets `AST-OBJ-026/027`.",
       states="Painting Unrestored (bays active), Awaiting Mix (well holds result), Mix overlay open, Clue popup open, Hint popup open, Paused, Awakened (Enter Painting button visible bottom-center), Completed (replay read-only).",
       actions="1–5 tool select; Hold LMB/Space/A use tool; Q/RMB/LT Loupe; E on clue marker; M/RMB? no — M opens Mix only when Round Brush active or Colour Lab button clicked; Z undo; R reset bay; H hint; Enter Painting → `SCR-TRAVEL-01`; Back → Pause.",
       anim="`ANM-GP-001..013`, `ANM-FX-001..008`, `ANM-CHAR-004..010` cameo strip at lower-left (optional), `ANM-GP-019` tutorial prompts, `ANM-GP-012` hint halo, `ANM-UI-003/004` overlays.",
       sounds="Chapter music `MUS-002..005-A`; SFX-GP-001..019; `SFX-GP-016` hint; music ducks 6 dB under popups; 150–300 ms quiet dip before awakening.",
       back="Esc/B/RMB Back opens Pause, never discards; if Mix/Clue/Hint open, closes top overlay first.",
       edge="Input outside canvas ignored; rapid tool switch debounced 150 ms; hold gesture interrupted by focus loss cancels safely; pointer leaving window releases hold; bay already restored cannot be painted again; Mix overlay remembers selected vials when closed and reopened during same bay; 16:10 scales canvas with letterbox at sides, never crops clues.",
       a11y="Full keyboard and gamepad; hold-free mode; focus rings; clue text captions; every bay state also shown by outline glyph + text; reduced motion removes shake/particle motion; high contrast thickens bay outlines to 5 px; photosensitivity caps embedded flash at 3/s; captions toggle adds sound descriptions.", analytics="N/A — no telemetry.")
screen(id="SCR-MIX-01", name="Colour Laboratory mixing overlay", purpose="Mix 2 or 3 pigment vials to match the bay’s Memory Echo hue and tone; show recipe chart and result honestly.",
       reqs="REQ-005, REQ-006, REQ-007, REQ-010, REQ-026", pre="In Restoration with Round Brush selected or Colour Lab button used.",
       layout="Centered 1280×820 parchment popup over dimmed easel: left column pigment rack 2×3 vials (96×96) with names; centre ceramic well with 3 slots (128×128 each), Stir/Mix button (240×72) below, Rinse/Reset small button; right column Clue Card (target hue icon, pattern strip, tone badge, clue text, coat label “Undercoat”/“Glaze”), collapsible Recipe Chart toggle showing all seven two-vial recipes and tone rules; bottom result card area; Close button top-right.",
       elements="`AST-UI-007` popup, `AST-OBJ-001..016` vials/hue cards/tone badges, `AST-UI-032` well, `AST-UI-033` slots, `AST-UI-001/002/003`, `AST-UI-010` clue card, `AST-UI-031`.",
       states="Empty (0 vials), One vial, Two vials (Mix enabled), Three vials (tone), Mixed result (hue + tone card, Apply/Paint button), Clouded (sage puff, caption, auto-empty after 300 ms), Locked bay (caption explains missing layer, can still browse).",
       actions="Click vials or keys 1–6 add/remove; M or Mix button stirs; result → paint or return; Recipe Chart toggle; Close/Back → returns to `SCR-RESTORE-01` without losing painting state; Apply/Close keeps well result until bay restored or rinsed.",
       anim="`ANM-GP-006/007/008`, `ANM-FX-004/005`, `ANM-UI-003/004`; recipe chart expand 180 ms.",
       sounds="`SFX-GP-007..011`; chapter music ducks 8 dB; no harsh failure buzzer.",
       back="Back closes overlay and returns to easel; well result is preserved for this bay; Mix in progress waits ≤320 ms then closes cleanly.",
       edge="4th vial refused with caption; duplicate third vial only accepted per tone rule; pressing Mix with <2 vials shows caption; rapid clicks debounced; key 1–6 conflicts only while overlay owns focus; 150% text makes right column scrollable; colourblind mode always shows icon, pattern and name.",
       a11y="Vials labelled “Ultramarine — square”; result read “Tide Pale — correct. Ultramarine plus Bone White plus Bone White.”; keyboard tab order rack → well → Mix → result → Close; reduced motion shows colour crossfade only; recipe chart is text; no colour-only requirement.", analytics="N/A — no telemetry.")
screen(id="SCR-CLUE-01", name="Memory Echo clue card popup", purpose="Show what a cleaned bay remembers: hue icon/name/pattern, tone badge, coat order, rift arrow and short clue text.",
       reqs="REQ-002, REQ-005, REQ-010, REQ-026", pre="Player uses Loupe/inspects a bay or taps a clue marker.",
       layout="Right-side card 560×480 anchored at x=1260, y=180 over canvas; top row hue card (96×96) + name (36 px) + pattern strip; tone badge (64×64) with name; middle clue text 28 px (≤90 chars) two lines; bottom layer-order chips (Clean / Mend / Scrape / Undercoat → Glaze / Rift R1 step 2); close icon.",
       elements="`AST-UI-010` clue card, `AST-OBJ-007..016` hue cards and tone badges, `AST-OBJ-022..025` weave icons, `AST-UI-035` rift arrow, fonts.",
       states="Locked clue (caption “Restore the bay beside it first.”), Revealed clue, Restored note (shows echo text instead of target), Hidden until clean.",
       actions="Close → easel; “Open Colour Laboratory” button → `SCR-MIX-01`; clicking hue card opens Recipe Chart reference; no hint consumption.",
       anim="`ANM-UI-003/004` slide/fade; no looping motion.",
       sounds="`SFX-UI-003/004`; `SFX-GP-006` when revealed by overpaint; no sting for locked clue.",
       back="Back closes card; card remains available again via Loupe.",
       edge="Very long clue text wraps up to 3 lines and card grows 64 px; sound-off readable; reduced motion fade only; does not obscure the target bay if the bay is within 560 px — card docks left instead.",
       a11y="Card content is exposed as a labelled region; icon name and pattern text included; focus returns to Loupe control on close; high contrast border 4 px.", analytics="N/A — no telemetry.")
screen(id="SCR-HINT-01", name="Hint popup", purpose="Give free, unlimited, three-tier help generated from the authoritative target data.",
       reqs="REQ-010, REQ-015, REQ-011", pre="Hint pressed in Restoration or Memory World.",
       layout="Centered 720×560 popup: header “Hint” + tier pips 1/2/3; tier title; 2–3 lines of specific guidance 28 px; optional icon of target tool/hue; footer note “Using a hint hides only the Unaided seal. Chroma is unchanged.”; buttons “Show More” (secondary, hidden at Tier 3), “Got It” (primary), Close icon.",
       elements="`AST-UI-011` hint card, `AST-OBJ-017..021` tools, `AST-UI-001/002/003`, fonts.",
       states="Tier 1 Nudge, Tier 2 Recipe, Tier 3 Guide, No-work-left (“Every bay is restored. Step into the painting.”), Memory-world variant (next anchor/Focus).",
       actions="Show More → next tier; Got It → returns to previous screen; Esc/Back closes; pressing H again reopens at last tier.",
       anim="`ANM-UI-003/004`; `ANM-GP-012` halo on target while popup open.",
       sounds="`SFX-GP-016` per tier advance; music ducks 6 dB.",
       back="Back closes popup; does not count as a second hint.",
       edge="If target state changes while open (player solves it), popup auto-refreshes to next required action or closes with “Done — well restored.”; rapid Show More debounced 200 ms; 150% text scrolls within card.",
       a11y="Focus moves to Show More/Got It; tier text is read; hint icon has text label; captions and screen-reader support; no time limit.", analytics="N/A — no telemetry.")
screen(id="SCR-PAUSE-01", name="Pause overlay", purpose="Safe pause with resume, settings, tutorial replay, save-and-return options.",
       reqs="REQ-011, REQ-022, REQ-025", pre="Esc/Start in Studio, Restoration or Memory World.",
       layout="Dimmed world behind; centered 520×640 parchment panel; title “Paused”; buttons Resume (primary), Settings, Replay Tutorial, Return to Studio, Return to Main Menu, Quit to Desktop (secondary); status line “Progress saved automatically.”",
       elements="`AST-UI-007` popup, `AST-UI-001/002`, fonts, lock icon.",
       states="Default; Save-in-progress (button labels disabled with spinner ≤250 ms); Save error → `SCR-ERROR-01`.",
       actions="Resume → close; Settings → `SCR-SETTINGS-01`; Replay Tutorial → confirmation then tutorial overlay on current painting; Return to Studio / Main Menu → save then destination; Quit to Desktop → save then quit confirmation.",
       anim="`ANM-UI-003` 220 ms; world animators and VFX pause; ambient freezes; no motion behind panel beyond dim.",
       sounds="Music ducks 8 dB and pauses; `SFX-UI-003`; UI sounds only.",
       back="Esc/B resumes; focus starts on Resume.",
       edge="Pause during non-interruptible awakening/portal waits for 0.5 s safe point, then freezes; rapid return-to-studio clicks debounced; if save fails, shows retry and never silently loses progress.",
       a11y="Full keyboard/gamepad; focus trap within popup; labels clear; reduced motion no dim transition; screen-reader reads “Paused” and autosave status.", analytics="N/A — no telemetry.")
screen(id="SCR-SETTINGS-01", name="Settings", purpose="One place for audio, input, accessibility, tutorial replay and save reset; no analytics or ad settings exist.",
       reqs="REQ-024, REQ-026..REQ-031, REQ-040", pre="From Main Menu or Pause.",
       layout="Full parchment panel: left category tabs Audio, Controls, Accessibility, Gameplay, Save; right content column 960 px wide with 32 px row spacing; footer Back and Apply (changes apply immediately, no Apply needed except remap confirm).",
       elements="`AST-UI-006` panel, `AST-UI-004` tabs, `AST-UI-005` toggles, `AST-UI-001/002/003`, sliders (runtime), `AST-UI-014..023` icons, fonts.",
       states="Default values; modified; remap-listening; conflict warning; reset-save hold state; language English only (no selector at launch).",
       actions="Sliders Music/SFX 0–100%; toggles Sound Mute, Reduced Motion, High Contrast, Hold-free, Gentle Guidance, Captions, Screen Shake, Haptics; text scale 100/125/150%; control remap rows; Replay Tutorial; Reset Save (hold 1.5 s + confirm). Back → previous screen.",
       anim="`ANM-UI-012` tabs; `ANM-UI-013` toggles; `ANM-UI-014` sliders; reduced-motion preview applies live.",
       sounds="Live preview of Music/SFX slider values; `SFX-UI-006/007`; no audio when Mute on.",
       back="Esc/B saves settings and returns; unsaved remap listening cancels cleanly.",
       edge="Conflicting key bindings prompt swap or cancel, never silent overwrite; text 150% scrolls; reset save requires hold + confirmation; settings persist immediately; no network or consent screens exist.",
       a11y="Every control has label, value text and focus ring; slider adjust with arrows; toggles announce on/off; hold-free toggle works with keyboard; screen-reader labels; high-contrast preview available in place.", analytics="N/A — no telemetry.")
screen(id="SCR-JOURNAL-01", name="Memory Journal — index", purpose="Review restored paintings, Memory Threads, Keepsakes, story log and ending stamps.",
       reqs="REQ-019, REQ-012, REQ-013", pre="From Studio Hub (Journal) or Complete summary.",
       layout="Open journal page: left page = chapter-grouped list of 28 painting entries with thumbnail, title, status and seals; right page = selected entry preview with restored art and summary; top tabs Paintings, Threads, Keepsakes, Story, Endings; footer counts “Threads 12/28 · Keepsakes 1/4 · Endings 0/3” and Back.",
       elements="`AST-UI-012` journal page, `AST-UI-004` tabs, `AST-ART-NNN-R` thumbnails, `AST-UI-028..030` seals, `KT-01..04` icons (`AST-OBJ-025` spool + text), fonts.",
       states="Empty early state (“Restore a painting to begin your journal.”), populated, filtered tab, ending stamp locked/unlocked; never locked behind payment.",
       actions="Tabs switch; select entry → `SCR-THREAD-01`; Replay beat? inside detail; Back → Studio Hub or previous screen.",
       anim="`ANM-GP-020` 260 ms open; `ANM-UI-012` tab; `ANM-UI-019` list scroll; no particle loops.",
       sounds="`MUS-001-A`; `SFX-UI-003/004/005`.",
       back="Back returns to Studio Hub; remembered selected tab.",
       edge="Empty list shows guidance not error; 150% text turns two-page layout into single scrollable column; long titles wrap; rapid tab switches debounce 150 ms.",
       a11y="Grid navigable by arrows; every entry label includes title, chapter, seals; counts also text; reduced motion no page-turn; high contrast outlines; no colour-only status.", analytics="N/A — no telemetry.")
screen(id="SCR-THREAD-01", name="Memory Thread detail", purpose="Read a painting’s restored art, thread note, optional Echo, story beat replay and Keepsake reflection.",
       reqs="REQ-012, REQ-013, REQ-019", pre="Entry selected in Journal.",
       layout="Single journal page: top restored image 720×405 with title + chapter; below tabs “Memory”, “Story Beat”, “Echo Note”, “Keepsake” where applicable; body text 28 px; buttons “Replay Story Beat” (plays `SCR-STORY-01`), “Re-enter Memory World” (if completed and Echo still available, → `SCR-WORLD-01`), Back.",
       elements="`AST-UI-012`, `AST-ART-NNN-R`, `AST-UI-028..030` seals, `AST-OBJ-025` spool, character portrait if in beat, fonts.",
       states="Locked entry unreachable; Restored without Echo; Attuned with Echo note; Keepsake collected showing reflection beat STB-058..061; not completed yet (no entry).",
       actions="Replay Story Beat; Re-enter Memory World (only if Echo missing and painting Completed); Back → `SCR-JOURNAL-01`.",
       anim="`ANM-UI-001` 200 ms; no ambient loops; story beat uses `SCR-STORY-01` slide.",
       sounds="`MUS-001-A` bed; `SFX-UI-001/002`.",
       back="Back returns to Journal with entry selected.",
       edge="Re-enter button hidden when Echo already found (to avoid a pointless trip) but memory world remains replayable from Restore screen if desired; Echo note missing → tab hidden; 150% scrolls.",
       a11y="Body text 28 px at 100%, scales to 150% without clipping; skippable beat; captions of character sounds; keyboard focus order image → tabs → body → buttons.", analytics="N/A — no telemetry.")
screen(id="SCR-TRAVEL-01", name="Step into painting — threshold card", purpose="One-press entry into a memory world with clear title, required anchors and optional Echo; prevents accidental portals without nagging.",
       reqs="REQ-009, REQ-022", pre="Painting is Awakened or Completed with missing Echo.",
       layout="Full-bleed painting artwork (`AST-ART-NNN-R`) darkened 35% at edges; center-bottom title card: painting title + diorama name (e.g., “Harbor Quay”); line “2 anchors hold this memory open. 1 optional Echo may be hidden.”; primary button “Step In” (Enter/A), secondary “Not Yet” (Esc/B); no timer.",
       elements="`AST-ART-NNN-R`, `AST-UI-013` card, `AST-UI-001/002`, `AST-UI-034` anchor marker icons, fonts.",
       states="First entrance (full title reveal 600 ms), Re-entry (static, shorter), Echo already found (line shows “Echo found.”), final painting variant (title “Elio, Age Seven — Last Memory”).",
       actions="Step In → `SCR-WORLD-01` (portal anim first time); Not Yet / Back → `SCR-RESTORE-01`.",
       anim="`ANM-UI-001` fade 320 ms; `ANM-CHAR-013`/`ANM-GP-014` only after Step In; text pulses never.",
       sounds="Chapter music low bed; `SFX-UI-001` on Step In; portal `SFX-GP-020` begins on next screen transition.",
       back="Back = Not Yet; no confirmation; no data changes.",
       edge="Accessible via keyboard/gamepad; focus starts on Step In after 400 ms (or stays on Not Yet for reduced-motion immediate); painting title long wraps; no auto-advance.",
       a11y="Card text read; anchors and Echo count as text; reduced motion uses fade; high contrast card border.", analytics="N/A — no telemetry.")
screen(id="SCR-WORLD-01", name="Memory World — side-scrolling diorama", purpose="Walk the restored memory, find two required anchors and optional Echo, then claim the Memory Focus thread.",
       reqs="REQ-009, REQ-016, REQ-020", pre="Stepped into an Awakened painting.",
       layout="1920×1080 side view with 4 layers of the chapter's memory world; Elio 3D on Z=0 plane; camera follows horizontally within bounds; HUD top-left painting title + “Anchors 0/2” + optional Echo “?”; top-right Hint + Pause; markers for Mend Anchor, Colour Anchor, Echo (only when near or Loupe used), Memory Focus (locked until 2/2; then glowing); left-edge exit gate “Return to Easel”; bottom prompt strip; no timer.",
       elements="`AST-ENV-005..020`, `AST-MESH-001` Elio, `AST-MESH-009` anchor props, `AST-MESH-011` door for LVL-04-06, `AST-UI-034` markers, `AST-UI-003` buttons, `AST-UI-036/037` tutorial arrows if first time.",
       states="Anchors 0/2, 1/2, 2/2 (Focus ready); Echo hidden/near/found; story beat playing (world input paused); re-entry with anchors retained; final world variant.",
       actions="Move A/D/arrows/stick or click-to-move; Interact E/A at anchor → `SCR-ANCHOR-01`; Loupe Q/RMB/LT reveals Echo glimmer within 8 m; Hint H/Y; Focus interact → Memory Thread claim → story beat `SCR-STORY-01`; Exit gate → `SCR-RESTORE-01`; Pause → `SCR-PAUSE-01`.",
       anim="`ANM-CHAR-001/002`; `ANM-ENV-005..020` ambient loops; `ANM-GP-015/016/017`; `ANM-CHAR-020/021` Nia/Mosskin wave/peek; camera follow max 2.5 m/s.",
       sounds="`MUS-007-A` (+ `MUS-007-B` near anchors); `SFX-GP-018/021/022/023`; character signature cues; ambience included in music layers (no separate loop).",
       back="Back opens Pause; exit gate returns to easel with anchors saved.",
       edge="Leaving before Focus saves anchor states; Echo claim before/after Focus handled; rapid Focus presses before ready show caption “Two anchors still hold this memory open.”; camera clamps at world bounds; 16:10 extends vertical view, no marker clipped; no fall/death/out-of-bounds (invisible soft wall + auto-return 0.5 s).",
       a11y="Markers appear at screen edge pointing toward next required anchor in Gentle Guidance; captions; reduced motion stops ambient drift and camera easing; high contrast outlines anchors and focus; keyboard/gamepad full; sound-off cues via captions and marker pulse.", analytics="N/A — no telemetry.")
screen(id="SCR-ANCHOR-01", name="Memory Anchor interaction overlay", purpose="Reuse the core mend or colour skill on an in-world object; optional Echo inspect; no fail.",
       reqs="REQ-009, REQ-010, REQ-016", pre="Interact with Mend Anchor, Colour Anchor or Echo Anchor in Memory World.",
       layout="Canvas focus area center 1100×620 framed by subtle vignette; title “Mend the bridge” / “Restore the wave crest” / “Inspect the Echo”; for Mend: thread spool left + 2–3 anchor points + weave icon; for Colour: two-vial quick mix with target hue card and Mix button; for Echo: note card only; Close/Cancel below.",
       elements="`AST-MESH-009` props, `AST-OBJ-022..025` weave/spool, `AST-OBJ-001..013` vials/hue cards, `AST-UI-032/033`, `AST-UI-001/002/003`, `AST-UI-010` note card.",
       states="Idle, In progress, Complete (700 ms restore VFX then returns to world with marker teal), Wrong patch/vial (soft spring-back/Clouded), Echo claimed.",
       actions="Mend: hold-drag patch to anchors (hold-free: press patch then anchor); Colour: select two vials + Mix (two-vial anchor target only; recipe shown on card); Echo: Inspect → claim +10 Chroma + note; Close → back to `SCR-WORLD-01` with no penalty.",
       anim="`ANM-GP-002/003/006/007/015/016`; `ANM-CHAR-005..007`; `ANM-FX-001..005`; reduced-motion static variants.",
       sounds="`SFX-GP-003/004`, `SFX-GP-007..011`, `SFX-GP-018/021/022`, `SFX-GP-017` on Focus; music ducks 6 dB.",
       back="Esc/B cancels and returns to world; completed anchor stays restored; no confirmation.",
       edge="Wrong vial Clouded rinse free; wrong patch returns; closing mid-drag cancels safely; anchor already restored opens read-only “Restored” state; Echo already claimed opens note read-only without Chroma.",
       a11y="Same hold-free and keyboard/gamepad rules; target card text; captions; high contrast outlines; reduced-motion instant completion feedback; focus ring on anchors/vials.", analytics="N/A — no telemetry.")
screen(id="SCR-COMPLETE-01", name="Painting Restored summary", purpose="Warm closure: seals, Chroma count-up, Memory Thread, next-painting preview and clean stop.",
       reqs="REQ-008, REQ-009, REQ-011, REQ-017", pre="Memory Thread claimed at Memory Focus; returns here after story beat.",
       layout="Full parchment panel: left 40% restored painting in frame + Memory Thread ribbon; right 60%: “Painting Restored” title, three seal slots (Restored always, Attuned with condition text, Unaided with note “No hints used” or “Hints used — no Chroma lost”), Chroma count-up row with base + Echo + chapter bonus if any, autosave line “Progress saved”; next painting preview card (no timer); bottom buttons Return to Studio (primary), View in Journal, Replay Memory (if Echo missing).",
       elements="`AST-ART-NNN-R`, `AST-UI-009`, `AST-UI-028..030` seals, `AST-UI-036` chip, `AST-UI-004` chapter ribbon, `AST-UI-001/002/003`, `AST-UI-015` thread ribbon.",
       states="Newly completed (count-up, seal stamp), Attuned, Unaided, chapter-end adds `DM-019` ribbon + next chapter preview, re-view (static, no duplicate Chroma), final painting variant goes to `SCR-CHOICE-01` after Continue.",
       actions="Return to Studio → `SCR-STUDIO-01`; View in Journal → `SCR-JOURNAL-01`; Replay Memory → `SCR-WORLD-01` (only if Echo missing); Continue after final painting → `SCR-CHOICE-01`.",
       anim="`ANM-UI-015` seal stamp 420 ms; `ANM-UI-016` Chroma count-up 600 ms; `ANM-GP-017`/`AST-VFX-008` thread ribbon; `ANM-UI-004` fade; chapter uses ribbon 1600 ms; no auto-redirect.",
       sounds="`MUS-006-A` one-shot; `SFX-UI-008`, `SFX-UI-009`; chapter `SFX-UI-010`; music returns to Studio bed after Return to Studio.",
       back="Back equals Return to Studio (autosaved); unless final painting, then Continue to choice is explicit and Back returns to Studio.",
       edge="Rapid Return clicks debounced 300 ms; Chroma never counts twice on revisit; 150% text stacks seals vertically and scrolls; chapter bonus line only if earned; honest seal conditions always shown, never hidden.",
       a11y="Seals have text names and conditions; count-up is skippable/instant with full value in label; reduced motion shows final values and static seals; screen-reader announces total Chroma and seals; keyboard focus starts Return to Studio after 1 s, not stolen earlier.", analytics="N/A — no telemetry.")
screen(id="SCR-STORY-01", name="Story Beat overlay", purpose="Deliver a skippable two-line story beat with the speaking character’s portrait.",
       reqs="REQ-012, REQ-034", pre="Beat triggered at preview, memory-world Memory Focus, chapter transition or Journal replay.",
       layout="Bottom narrative card 1360×280 at y=760: portrait 224×224 left, speaker name 28 px amber, two lines 32 px cream on deep translucent ink panel, Skip button top-right of card, Continue arrow bottom-right; world dimmed only at edges and input paused.",
       elements="`AST-CHAR-006..010` dialogue portraits, `AST-UI-007` frame or translucent panel, fonts `AST-FONT-002`, optional `AST-VFX-011` low-opacity motes.",
       states="Speaking line 1, line 2, complete (Continue); skipped (returns to caller with beat marked seen); replay (same, no rewards).",
       actions="Continue / click / A advances 2 lines or closes; Skip closes; Esc/Back equals Skip; no auto-advance.",
       anim="`ANM-UI-003` card slide 220 ms; portrait `ANM-CHAR-012`-like subtle 900 ms breathing can be procedural; reduced motion static card/portrait.",
       sounds="Character signature cue if any (`SFX-CH-001..003`), music duck 6 dB; no voice-over; text carries meaning.",
       back="Back = Skip; never blocks progress; reward already granted before beat for Memory Focus, preview beat has no reward.",
       edge="Long translated text up to 35% expansion wraps inside 2 lines unless language requires more (requires DEC if launching that language); rapid Continue debounced 250 ms; Skip on the last line closes; captions not needed beyond text itself.",
       a11y="All story text 32 px at 100% and scales 150% with card height growth; Skip and Continue keyboard/gamepad focusable; portraits decorative with alt text; reduced motion no slide/motes.", analytics="N/A — no telemetry.")
screen(id="SCR-CHOICE-01", name="Final Choice", purpose="Present the three-ending decision with honest conditions and explicit confirm; the player’s central act of agency.",
       reqs="REQ-013, REQ-034, REQ-006", pre="Completed LVL-04-06 Memory Focus and final memory beat.",
       layout="Three vertical cards (each 520×760) on dark studio background: END-A Bring Maren Home, END-B Keep the Door Painted, END-C Paint a Shared Door; each card has title, 2-line summary, availability line; C shows “Shared Door unlocked” or exact unmet conditions (“2 Keepsakes still hidden”; “1 Marginalia still un-restored”); bottom Cancel/Back and Confirm buttons; no default preselected card.",
       elements="`AST-UI-013` choice card, `AST-CHAR-008` Maren portrait, `AST-ART-024-R` backdrop, `AST-UI-028` stamp, `AST-UI-001/002`, fonts.",
       states="Options available; C locked with conditions (not disabled-looking as failure, a calm “Not yet painted”); selected; confirm dialog “This ending will be saved as your choice; you can replay from the Journal.” with Confirm/Cancel.",
       actions="Select card (click/arrows) → Confirm → save `ending_choice` and seen flag → `SCR-ENDING-01`; Cancel → `SCR-CHOICE-01`; Back returns to Studio Hub? No — before choosing, a “Not Yet” button returns to Studio Hub with final painting Completed so the player can collect missing Keepsakes and return later.",
       anim="`ANM-UI-003` card reveal 220 ms; selected lift 6 px + amber border; reduced motion static border only.",
       sounds="`MUS-008-A` bed; `SFX-UI-005/001/002`; confirm duck 6 dB.",
       back="Back exits to Studio Hub (“Not Yet”) without choosing; once confirmed, cannot cancel and plays ending. Player may revisit choice via ending replay from Journal.",
       edge="Confirm selection locks 300 ms then transitions; double click safe; C conditions computed live from save; no random default; 150% text cards scroll inside, titles wrap.",
       a11y="Cards are radio-group with full text labels; unmet conditions read as text; keyboard/gamepad full; focus ring; reduced motion no lift; high contrast card outline 4 px; screen-reader announces availability of each ending.", analytics="N/A — no telemetry.")
screen(id="SCR-ENDING-01", name="Ending sequence", purpose="Play the chosen ending as 3–4 text-and-illustration cards, mark ending seen, then lead to credits.",
       reqs="REQ-013, REQ-034", pre="Confirmed choice on SCR-CHOICE-01.",
       layout="Full-bleed painted ending illustration (`AST-ART-024-R` variants by ending; C adds Wren apron colour), title card top-center, story text cards 2 lines 36 px in lower third; Continue button advances; Skip Ending jumps to final card then Credits; ending stamp toast bottom-left.",
       elements="`AST-ART-024-R`, `AST-UI-013` cards, `AST-CHAR-006..010` portraits, `AST-UI-024` logo for final card, `MUS-008-A/B`, fonts.",
       states="Ending A cards 1–3, Ending B cards 1–3, Ending C cards 1–4 (includes Wren's colour return), Epilogue card, complete.",
       actions="Continue/click/A advances; Skip Ending → final card; final Continue → `SCR-CREDITS-01`; no branching mid-ending.",
       anim="`ANM-UI-001` fade 500 ms per card; slow ambient motes for COL-06 unless reduced motion; ending sequence 8–12 s plus player-paced reading; no full-screen flash.",
       sounds="`MUS-008-A` (and `MUS-008-B` for C), resolves to 2 s quiet tail; no voice-over.",
       back="Back is disabled during ending; Skip Ending is the only skip; after the final card Back returns to Credits.",
       edge="If player quits mid-ending, ending is already marked seen only after final card; on next load, Studio shows ending seen and choice can be replayed from Journal; rapid Continue debounced 250 ms.",
       a11y="Text on solid 85% ink panel for contrast; 36 px scales 150%; skip always visible; reduced motion static cards; captions not needed; focus on Continue; reading time unlimited.", analytics="N/A — no telemetry.")
screen(id="SCR-CREDITS-01", name="Credits", purpose="Show credits, licences and a quiet thank-you; return to Main Menu.",
       reqs="REQ-023, REQ-040", pre="Ending complete or selected from Main Menu.",
       layout="Deep ink background with slow thread motif corners; single centered column 960 px wide, 28 px text: roles, team placeholders replaced by real names at production, fonts and licences, “Made for everyone who kept a memory safe. Thank you for restoring with us.”; Back to Main Menu button fixed bottom-center; no auto-scroll if reduced motion, otherwise slow scroll 30 px/s.",
       elements="`AST-UI-024` logo, `AST-UI-006` panel, fonts, `AST-UI-001` button.",
       states="Scrolling, static, end (button focused).",
       actions="Scroll up/down; Back/Continue → `SCR-MENU-01`; no purchase, rating prompt or ad.",
       anim="Auto-scroll only when reduced motion off; `ANM-UI-019` manual scroll; no particles in motion.",
       sounds="`MUS-008-A` quiet bed 40 s then fade; no SFX except button.",
       back="Back or Continue returns to Main Menu; credits can be skipped at any time.",
       edge="Credits never lock input; closing resets scroll next open; placeholder staff names replaced before release (OQ-007); licences list matches release-legal licence register.",
       a11y="Reduced motion static text with manual scroll; keyboard focus on Back; 150% text manual scroll; all names readable aloud.", analytics="N/A — no telemetry.")
screen(id="SCR-CONFIRM-01", name="Confirmation dialog", purpose="Confirm destructive or screen-exiting choices: overwrite save, reset save, quit to desktop.",
       reqs="REQ-022, REQ-023", pre="Called by Main Menu, Pause or Settings.",
       layout="Centered 640×360 popup: title, 1–2 line plain-language question, Cancel (primary focus/default) and Confirm (secondary-danger style) buttons; no purchase.",
       elements="`AST-UI-007` popup, `AST-UI-001/002`, lock icon, fonts.",
       states="New Story over save; Reset Save; Quit to Desktop; holds until resolved.",
       actions="Cancel/Back → closes with no change; Confirm → performs named action; keyboard/gamepad explicit.",
       anim="`ANM-UI-003` 220 ms; `ANM-UI-004` close; no shake.",
       sounds="`SFX-UI-003/004`, `SFX-UI-002` on cancel.",
       back="Back = Cancel; Esc always cancels.",
       edge="Double Confirm debounced 300 ms; only one dialog at once; destructive confirm never default focused; if save fails, dialog remains with error caption.",
       a11y="Role=alertdialog, title and body announced; focus trapped on Cancel/Confirm; danger color paired with text; reduced motion fade.", analytics="N/A — no telemetry.")
screen(id="SCR-ERROR-01", name="Save error / recovery popup", purpose="Plain-language recovery when save write/read fails; no raw error codes.",
       reqs="REQ-023, REQ-037", pre="Save write/read or storage failure detected.",
       layout="Centered 720×420 popup: icon, title “We could not save your progress”, plain-language body “Your last good save is safe. You can try again or keep playing without saving for now.”; buttons Retry (primary), Continue Without Saving, Quit; details toggle (non-personal build info only).",
       elements="`AST-UI-007` popup, `AST-UI-001/002/003`, save icon, fonts.",
       states="Write failure, read/corruption failure with backup loaded, retry in progress, recovered (auto-close with toast).",
       actions="Retry → repeats save; Continue Without Saving → dismisses until next save event; Quit → closes game (last good save remains); Back → Continue Without Saving after confirming.",
       anim="`ANM-UI-003` 220 ms; no shake; spinner only on retry.",
       sounds="`SFX-UI-003`; no alarm or negative buzzer.",
       back="Back selects Continue Without Saving, never Quit.",
       edge="Corrupt main + valid backup → load backup, rename corrupt file `save.corrupt`, show “We restored your backup” toast; no PII in details; repeated failures debounced 500 ms.",
       a11y="Alertdialog live region; plain language; focus on Retry; details collapsed by default; reduced motion static.", analytics="N/A — no telemetry.")
screen(id="SCR-LOAD-01", name="Loading / transition overlay", purpose="Cover scene loading cleanly between Studio, Restoration and Memory World with title, tip and progress.",
       reqs="REQ-022, REQ-030", pre="Any scene load over 400 ms.",
       layout="Deep ink overlay with small studio motif; centered painting title + destination name; progress bar; rotating helpful tip (“Hold the Loupe over a clean bay to read its Memory Echo.”); fades out when load ready.",
       elements="`AST-UI-031` progress, `AST-UI-024` small logo, fonts, `AST-UI-009` if painting preview.",
       states="Loading, near-ready (progress ≥ 100%, wait for scene activation), complete fade-out; error → `SCR-ERROR-01`.",
       actions="No actions; loads are local and ≤2 s; there is no skip control.",
       anim="`ANM-UI-014` progress fill; fade 240 ms; reduced motion static bar with percentage text.",
       sounds="Music crossfades during loading; no SFX.",
       back="Ignored; Alt+F4 follows OS.",
       edge="If load exceeds 5 s show “Still loading…” and keep animation; if load fails show retry popup; transition overlay never carries ads or tips that mimic rewards.",
       a11y="Loading announced politely; percentage text; reduced motion static; high contrast bar; tips are plain text and not time-limited.", analytics="N/A — no telemetry.")

R = []

def main():
    R.append("# UI, Screens and Design System")
    R.append("")
    R.append("Owner: `modules/ui-and-screens.md`. Visual depth for 2D UI is the soft-depth system owned here and in `art-assets.md`; motion IDs live in `animation-audio.md`; measurable accessibility rules live in `accessibility-localization.md`; reward colours live in `reward-map.md`. The game uses **no ads, IAP, consent, rate prompt, daily reward, shop, battle pass or notification settings**, so those screens are `N/A — no such feature` (see §1).")
    R.append("")
    R.append("## 1. Screen map and flow")
    R.append("")
    R.append("| Screen ID | Screen | Purpose | REQ IDs | Primary actions | Back behaviour |")
    R.append("|---|---|---|---|---|---|")
    for s in S:
        primary = s["actions"].split(";")[0]
        R.append(f"| `{s['id']}` | {s['name']} | {s['purpose']} | {s['reqs']} | {primary} | {s['back']} |")
    R.append("")
    R.append("**Screens explicitly N/A (no such feature):** Pre-level? covered by `SCR-PREVIEW-01`; Level Select covered by `SCR-WALL-01`; Win/Lose — no fail state, completion is `SCR-COMPLETE-01`; Shop — no IAP, studio restorations are a Studio panel; Collection Album — `SCR-JOURNAL-01`; Daily Reward / Daily Puzzle — no daily loop; Privacy/Consent/Consent Management — no telemetry or ads; Rate prompt — no in-game rating prompt; Offline/Error popup — `SCR-ERROR-01` (local save only); Ad offer popups — none; Parent Gate — no purchases or external links; Purchase/Restore — none; Notification Settings — none; Language screen — English only at launch (Settings shows language read-only); Web tab focus — not a web build; Android back button — not an Android build.")
    R.append("")
    R.append("```mermaid")
    R.append("flowchart TD")
    R.append("  SPL[SCR-SPLASH-01] --> MENU[SCR-MENU-01]")
    R.append("  MENU -->|Continue / New Story| STUDIO[SCR-STUDIO-01]")
    R.append("  MENU --> SET[SCR-SETTINGS-01]")
    R.append("  MENU --> CRED[SCR-CREDITS-01]")
    R.append("  MENU --> CONF[SCR-CONFIRM-01]")
    R.append("  STUDIO --> WALL[SCR-WALL-01]")
    R.append("  STUDIO --> JOUR[SCR-JOURNAL-01]")
    R.append("  STUDIO --> PAUSE[SCR-PAUSE-01]")
    R.append("  WALL --> PREV[SCR-PREVIEW-01]")
    R.append("  PREV --> REST[SCR-RESTORE-01]")
    R.append("  REST --> MIX[SCR-MIX-01]")
    R.append("  REST --> CLUE[SCR-CLUE-01]")
    R.append("  REST --> HINT[SCR-HINT-01]")
    R.append("  REST --> PAUSE")
    R.append("  REST -->|all bays restored| TRAVEL[SCR-TRAVEL-01]")
    R.append("  TRAVEL --> WORLD[SCR-WORLD-01]")
    R.append("  WORLD --> ANCH[SCR-ANCHOR-01]")
    R.append("  WORLD --> STORY[SCR-STORY-01]")
    R.append("  STORY --> COMPLETE[SCR-COMPLETE-01]")
    R.append("  COMPLETE --> STUDIO")
    R.append("  COMPLETE --> JOUR")
    R.append("  JOUR --> THREAD[SCR-THREAD-01]")
    R.append("  JOUR --> STORY")
    R.append("  COMPLETE -->|final painting| CHOICE[SCR-CHOICE-01]")
    R.append("  CHOICE --> END[SCR-ENDING-01]")
    R.append("  END --> CRED")
    R.append("  CRED --> MENU")
    R.append("  PAUSE --> SET")
    R.append("  LOAD[SCR-LOAD-01] -. covers scene loads .-> STUDIO")
    R.append("  LOAD -.-> REST")
    R.append("  LOAD -.-> WORLD")
    R.append("  ERROR[SCR-ERROR-01] -. recovery .-> PAUSE")
    R.append("```")
    R.append("")
    R.append("**Navigation, back and lifecycle rules**")
    R.append("")
    R.append("- **Back stack:** Back closes the top popup/overlay first (Hint → Clue → Mix → Pause), then returns to the parent screen. In gameplay Back opens Pause and never discards progress. `SCR-CHOICE-01` Back means “Not Yet” and returns to Studio Hub without choosing.")
    R.append("- **Debounce:** screen-changing actions 300 ms; tool/tab switches 150 ms; Mix 320 ms; final-choice confirmation 300 ms.")
    R.append("- **Focus loss / alt-tab:** on any focus loss, gameplay input is released safely, world pauses, music ducks/mutes, ambient animators stop, and a Pause overlay is shown on return; no timed mechanic exists to punish focus loss. Steam overlay focus follows the same path.")
    R.append("- **Quit / home:** Pause → Return to Studio / Return to Main Menu saves first; Quit to Desktop from Pause or Main Menu uses `SCR-CONFIRM-01`. New Story over an existing save and Reset Save use `SCR-CONFIRM-01`.")
    R.append("- **No purchase, consent, parent-gate, ad or notification paths exist.** There are no deep links. Privacy notice is a static store page outside the game (`release-legal.md`).")
    R.append("")
    R.append("## 2. Screen specifications (24 screens)")
    R.append("")
    for i, s in enumerate(S, start=1):
        R.append(f"### 2.{i} `{s['id']}` — {s['name']}")
        R.append("")
        R.append("| Field | Content |")
        R.append("|---|---|")
        R.append(f"| Screen ID / purpose | `{s['id']}` — {s['purpose']} |")
        R.append(f"| Requirement IDs | {s['reqs']} |")
        R.append(f"| Preconditions | {s['pre']} |")
        R.append(f"| Layout | {s['layout']} |")
        R.append(f"| Elements | {s['elements']} |")
        R.append(f"| States | {s['states']} |")
        R.append(f"| Actions | {s['actions']} |")
        R.append(f"| Animations in / out | {s['anim']} |")
        R.append(f"| Sounds | {s['sounds']} |")
        R.append(f"| Back behaviour | {s['back']} |")
        R.append(f"| Edge cases | {s['edge']} |")
        R.append(f"| Accessibility | {s['a11y']} |")
        R.append(f"| Analytics | {s['analytics']} |")
        R.append("")
    R.append("## 3. Visual identity and 2.5D look")
    R.append("")
    R.append("- **Five reference adjectives:** tactile, luminous, painterly, handcrafted, wistful.")
    R.append("- **Mood-board in six word-pictures:** (1) a sunlit studio window with a dusty easel and a single glowing canvas; (2) a painter's thumb wiping pigment from a brass palette; (3) a coastal village seen through a painted frame with the tide mid-motion; (4) a glass colour laboratory with rows of amber, blue and ivory bottles catching light; (5) a warm kitchen door with wet paint and two fingerprints; (6) a grey shoreline where one folded paper boat keeps its colour.")
    R.append("- **Shape language:** rounded rectangles, oval seals, torn paper edges, brush-stroke arrows, stitched thread lines, arched door-frames. No sharp aggressive corners or gambling/casino motifs.")
    R.append("- **Line weights:** 3 px ink #1C2430 outline on 2D UI at 1080p; 4 px on popups and seals; painted backdrops soften to 2–4 px ink contour only on foreground props. 3D characters use painted material shading, not toon outlines in-engine.")
    R.append("- **Lighting:** fixed top-left 45-degree key light in every 2D UI asset and painted backdrop; 3D characters and hero props use a matching warm key plus a cool teal rim. Contact shadows sit under every 3D character and prop.")
    R.append("- **2.5D representation:** hybrid — 3D characters and selected props on the X–Y play plane in front of painted 2D parallax layers; 2D soft-depth UI overlay. Detailed 2.5D look rules, layer parallax and asset budgets are in `art-assets.md`.")
    R.append("- **World visual progression:** each chapter changes the Studio Hub palette and props (Ch1 warm dust and first daylight; Ch2 laboratory glass and greens; Ch3 amber desk lamps, thread and violet; Ch4 deep twilight blues, gold door light and a full living gallery). Restoring paintings visibly adds frames, thread spools and small animated details.")
    R.append("- **Content to avoid:** photorealism, gore, horror, weapons, horror-grey jump scares, gambling/slot/casino visuals, fake urgency, harsh red failure flashes, neon saturation, text baked into art.")
    R.append("")
    R.append("## 4. Colour tokens (measured)")
    R.append("")
    R.append("| Token | Hex | Use |")
    R.append("|---|---|---|")
    tok = [
        ("Primary / ink", "#1C2430", "Outlines, primary dark text, deep panels"),
        ("Secondary / teal", "#2C7A78", "Accents, selected labels, chips"),
        ("Teal dark", "#1F5B5A", "Link/label text on surface, chip fills"),
        ("Accent / amber", "#D99B3D", "Primary button fill, focus accents, selected highlight"),
        ("Amber pressed", "#B77B28", "Pressed primary button fill (label #10151C)"),
        ("Coral", "#C96A52", "Small warm accent, optional Echo marker border"),
        ("Background deep", "#16202B", "HUD backplates, ending/credits background"),
        ("Background mid", "#243545", "Secondary dark panels"),
        ("Parchment", "#F3E7D3", "App/page background"),
        ("Surface", "#F7EEDF", "Panels, cards, inputs"),
        ("Surface raised", "#FFF8EC", "Popup faces, logo-safe highlights"),
        ("Text primary", "#1E2733", "Body and headings on light surfaces"),
        ("Text secondary", "#4F5D6C", "Captions, metadata, secondary copy"),
        ("Success", "#2F6B3A", "Success text and check glyphs"),
        ("Warning", "#7A4E0F", "Warning text; paired with icon/shape"),
        ("Error", "#A63A4E", "Error text; paired with cross icon and plain caption"),
        ("Disabled surface", "#D8CDBD", "Disabled button background"),
        ("Disabled text", "#4F5359", "Disabled label"),
        ("Focus ring", "#2F7FD1", "4 px keyboard/gamepad focus ring"),
        ("Selected", "#D99B3D", "Selected card/tab lift and amber top edge"),
        ("Pressed", "#B77B28", "Primary button pressed fill; ink #10151C label"),
        ("Button pressed text", "#10151C", "Label on pressed primary button"),
        ("Memory hues", "Tide #2670A3 · Sun #E3A72F · Rose #B63F5C · Leaf #5E9B52 · Violet #7656A6 · Dusk #3A4668 · Hearth #8F603E", "Gameplay hue cards only; always paired with icon + name + pattern"),
    ]
    for t in tok:
        R.append(f"| {t[0]} | `{t[1]}` | {t[2]} |")
    R.append("")
    R.append("**Measured contrast (`data/contrast-results.json`):** 27 pairs checked with the WCAG 2.2 relative-luminance formula; **27 PASS, 0 FAIL**. Lowest text pair: `surface on tide` at 4.65:1 (cream symbol on Tide hue card); lowest non-text UI pair: `focus on surface` at 3.59:1 (threshold 3:1). Key values: text primary on surface 13.10:1; primary button label on amber 6.48:1; pressed button label 5.13:1; disabled label 4.93:1; cream on deep HUD 14.31:1; error text 5.47:1; secondary text 5.86:1. Hue symbol rule: dark ink #1C2430 is used on Sun, Leaf and Amber cards; cream #F7EEDF is used on Tide, Rose, Violet, Dusk and Hearth; every hue also carries icon, name and pattern, so no hue depends on colour alone.")
    R.append("")
    R.append("## 5. Typography")
    R.append("")
    R.append("| Role | Font | Licence | Fallback | Size / line height at 1080p | Use |")
    R.append("|---|---|---|---|---|---|")
    R.append("| Display / titles | Fraunces 600–700 | SIL Open Font License 1.1 (`AST-FONT-001`) | Georgia, serif | 72/84 title, 44/54 heading, 36/46 chapter | Splash, screen titles, painting names, ending titles |")
    R.append("| Body / UI | Atkinson Hyperlegible 400/700 | SIL Open Font License 1.1 (`AST-FONT-002`) | Verdana, Arial, sans-serif | 28/38 body, 22/30 caption, 28/36 button, 36/44 numbers | Dialogue, clues, buttons, settings, Journal, captions |")
    R.append("")
    R.append("- **Minimum body size:** 24 px at 1080p; captions never below 22 px; text scale options 100% / 125% / 150%; at 150% body becomes 42 px and every panel must reflow or scroll without losing actions (TC-A11Y-005/006).")
    R.append("- **Rules:** no text baked into images except the approved logo lockup; all other strings use localization keys under `ui.*`, `lvl.*`, `story.*`, `hint.*`, `tutorial.*`; 35% expansion reserve for future localisation even though launch is English only; numbers use locale-aware formatting (English at launch); no outline on body text on light surfaces; on dark HUD panels text has an 85% ink backing plate.")
    R.append("")
    R.append("## 6. Layout and resolution")
    R.append("")
    R.append("- **Reference resolution:** 1920×1080 landscape; CanvasScaler Scale With Screen Size 1920×1080, match 0.5; safe-area root with 64 px horizontal / 48 px vertical margins inside 16:9.")
    R.append("- **Supported aspect ratios:** 16:9 (1920×1080, 2560×1440, 3840×2160), 16:10 (1280×800 Steam Deck, 1920×1200), 21:9 (2560×1080, 3440×1440). 4:3 is not supported; minimum window 1280×720.")
    R.append("- **Grid and spacing:** 8 px base; tokens 8, 16, 24, 32, 48, 64, 96; 32 px panel padding; 24 px gap between cards; 16 px between stacked buttons; 48 px minimum interactive target (PC pointer targets may be 48 px visual, hit padding extends to 56 px where space allows).")
    R.append("- **Layout test matrix:** 1280×720 (16:9 minimum), 1280×800 (Steam Deck 16:10), 1920×1080 (reference), 2560×1080 (21:9 ultrawide), 3840×2160 (4K, 200% UI scale), plus text 150% on 1280×720 and pseudo-localized +35% strings at 1920×1080.")
    R.append("")
    R.append("## 7. Components")
    R.append("")
    R.append("| Component | Asset ID | States | Size at 1080p | Depth token | Key animation / sound |")
    R.append("|---|---|---|---|---|---|")
    comps = [
        ("Primary button", "`AST-UI-001`", "default, hover, focused, pressed, disabled", "min 320×72, 9-slice 48 px", "Elevation 2: 6 px bevel, shadow (0,-8,12,30%), radius 18 px", "`ANM-UI-005..010`; `SFX-UI-001/002`"),
        ("Secondary button", "`AST-UI-002`", "default, hover, focused, pressed, disabled", "min 280×64, 9-slice 44 px", "Elevation 1: 6 px bevel, shadow (0,-6,10,25%)", "`ANM-UI-005..010`; `SFX-UI-001/002`"),
        ("Icon button", "`AST-UI-003`", "default, hover, focused, pressed, disabled", "72×72 visual, 64 px icon, hit 80×80", "Elevation 1: 6 px bevel", "`ANM-UI-005..010`; `SFX-UI-001/002`"),
        ("Tab", "`AST-UI-004`", "default, hover, focused, selected, locked", "220×56 min, 9-slice 40 px", "Elevation 1, 4 px bevel", "`ANM-UI-012`; `SFX-UI-005`"),
        ("Toggle", "`AST-UI-005`", "on, off, focused, disabled", "96×48, knob 40 px", "Elevation 1, recessed track", "`ANM-UI-013`; `SFX-UI-006/007`"),
        ("Paper panel", "`AST-UI-006`", "default", "fills parent, 48 px 9-slice", "Elevation 1: 8 px bevel, shadow (0,-12,20,30%)", "`ANM-UI-003/004`"),
        ("Popup frame", "`AST-UI-007`", "default", "fills parent, 56 px 9-slice", "Elevation 2: 10 px bevel, shadow (0,-14,24,40%)", "`ANM-UI-003/004`"),
        ("Toast", "`AST-UI-008`", "info, success, error", "auto width × 64, 9-slice 48 px", "Elevation 3: 8 px bevel, shadow (0,-18,28,45%)", "`ANM-UI-017`; `SFX-UI-003`"),
        ("Painting frame", "`AST-UI-009`", "damaged, restored, selected, locked", "canvas + 96 px border, 9-slice", "Elevation 1", "selected lift 4 px; `ANM-UI-011` locked wiggle"),
        ("Clue card", "`AST-UI-010`", "hidden, revealed, restored note", "560×480, 9-slice 40 px", "Elevation 2", "`ANM-UI-003/004`; `SFX-UI-003`"),
        ("Hint card", "`AST-UI-011`", "tier 1, tier 2, tier 3", "720×560, 9-slice 40 px", "Elevation 2", "`ANM-UI-003/004`; `SFX-GP-016`"),
        ("Journal page", "`AST-UI-012`", "empty, populated, selected entry", "fills panel, 9-slice 48 px", "Elevation 1", "`ANM-GP-020`; `SFX-UI-003`"),
        ("Choice card", "`AST-UI-013`", "available, selected, locked (C), confirmed", "520×760, 9-slice 56 px", "Elevation 2", "selected lift 6 px + amber border 4 px; `SFX-UI-005`"),
        ("Progress bar", "`AST-UI-031`", "empty, filling, complete", "max 480×24, 9-slice 24 px", "recessed track + raised fill", "`ANM-UI-014`"),
        ("Pigment well & slots", "`AST-UI-032`, `AST-UI-033`", "empty, 1/2/3 vials, mixed, clouded", "well 208×208, slot 128×128", "Elevation 1", "`ANM-GP-006..008`; `SFX-GP-007..011`"),
        ("Seal badge", "`AST-UI-028..030`", "locked preview, earned", "128×128, 64 px small", "Elevation 1", "`ANM-UI-015`; `SFX-UI-008`"),
        ("Chroma chip", "`AST-UI-036`", "idle, counting, insufficient (never purchase)", "min 160×48", "Elevation 1", "`ANM-UI-016`; `SFX-UI-009`"),
        ("Dialogue card", "translucent 85% ink plate + `AST-CHAR-006..010`", "line 1, line 2, complete, skipped", "1360×280", "Elevation 3 over dimmed world", "`ANM-UI-003/004`; character cue"),
    ]
    for c in comps:
        R.append("| " + " | ".join(c) + " |")
    R.append("")
    R.append("**Depth build note for 9-slice UI:** every panel/button uses 3 layers — soft olive-ink drop shadow (offset 0,-8 to 0,-18 px, blur 12–28 px, 30–45%), body gradient (surface raised #FFF8EC to surface #F7EEDF or amber #D99B3D to #C98C2F), and 6–10 px raised bevel with #FFF9EE top-left highlight and #B9A68D bottom-right shade inside a 3–4 px #1C2430 outline. Pressed buttons shift the body down by the 6 px bevel and shorten the shadow by 6 px. Elevation levels: 0 world/canvas, 1 panels/cards, 2 popups, 3 toasts/dialogue. No flat unshaded final rectangle is permitted.")
    R.append("")
    R.append("## 8. Icon and asset inventory")
    R.append("")
    R.append("The full asset contract, per-asset import settings and every output prompt live in `data/asset-register.csv` and `asset-engine.md`. Inventory summary (base AST entries / generated outputs):")
    R.append("")
    R.append("| Area | Base AST entries | Generated outputs | Notes |")
    R.append("|---|---|---|---|")
    R.append("| Paintings (`AST-ART-001..028`) | 28 | 56 | Damaged and restored PNG for 24 story + 4 Marginalia |")
    R.append("| Environments (`AST-ENV-001..032`) | 32 | 32 | 5 worlds × 4 layers (Studio + 4 memory worlds) and 12 studio restoration overlays |")
    R.append("| Characters (`AST-CHAR-001..010`) | 10 | 10 | 5 3D concept sheets + 5 dialogue portraits; 5 authored 3D meshes `AST-MESH-001..005` are source-only |")
    R.append("| Objects and icons (`AST-OBJ-001..027`) | 27 | 27 | 6 base pigment vials, 7 hue cards, 3 tone badges, 5 tools, 3 weaves + spool, 2 cursors |")
    R.append("| UI (`AST-UI-001..037`) | 37 | 57 | 5 buttons × 5 states (25 outputs), 8 panels, 10 icons, 4 brand, 3 seals, 7 helpers |")
    R.append("| VFX (`AST-VFX-001..012`) | 12 | 12 | 12 flipbook sheets; `AST-VFX-001..008` feed `ANM-FX-001..008` |")
    R.append("| Store (`AST-STORE-001..006`) | 6 | 6 | Main/library/header/small/vertical capsules + page background |")
    R.append("| **Total** | **152** | **200** | Plus 11 source-only 3D meshes, 2 fonts and 7 real captures |")
    R.append("")
    R.append("**Naming convention:** `ui_<type>_<name>_<state>`, `env_<world>_<layer>_<nn>`, `art_<nnn>_<b|r>`, `char_<name>_<sheet|portrait>`, `obj_<category>_<nn>`, `vfx_<name>_<nn>`. **Atlases:** UI and icons share 2048×2048 atlases (padding 4 px, no mipmaps, BC7); painting art is unatlased 2048×1152; backdrops are unatlased 1920×1080; VFX sheets are 512 px grids unatlased. **Compression:** sRGB BC7 for PC; 4K displays use the same assets via canvas scaling; atlas memory budget 48 MB UI, 64 MB VFX, 120 MB paintings streamed per chapter, 96 MB backdrops, textures total ≤ 512 MB. **Placeholder policy:** prototype-only `TEMP-ASSET` IDs are recorded in `test-notes.md` and must be replaced before beta; no `TEMP-ASSET` appears in `asset-register.csv` or `asset-engine.md`.")
    R.append("")
    R.append("## 9. Unity scene and prefab plan")
    R.append("")
    R.append("| Scene / prefab | Type | Contents | Load / unload |")
    R.append("|---|---|---|---|")
    R.append("| `Boot` | Scene | Settings, SaveSystem, Localization, AudioRoot, UIRoot (DontDestroyOnLoad); then loads MainMenu | Loaded once at start; never unloaded |")
    R.append("| `MainMenu` | Scene | MainMenu canvas, Studio backdrop layers, Elio idle, Confirm/Settings/Credits overlays | Additive; unloaded when story starts |")
    R.append("| `StudioHub` | Scene | Studio 4 parallax layers, UP overlays, 3D Elio + props, Studio HUD, Studio Wall/Journal/Restorations overlays | Loaded on Continue/New Story; kept loaded as hub; heavier overlays additive |")
    R.append("| `Restoration` | Additive scene | Easel 3D prop, canvas RenderTexture/quad, bay mask controller, tool tray canvas, Mix/Clue/Hint overlays | Additive loaded on Open Preview; unloaded on return to Studio; painting textures streamed per level |")
    R.append("| `MemoryWorld` | Additive scene | Chapter memory-world layers, 3D Elio + anchor props, world HUD, Anchor overlay, Story overlay | Additive loaded on Step In; unloaded on exit to Restoration; anchors restored remain in save |")
    R.append("| `OverlayRoot` prefab | Screen-space Overlay Canvas (sorting order 100) | Popups, toasts, dialogue card, loading overlay, confirm/error dialog | Always present; popups pooled; never unloaded mid-game |")
    R.append("| `Pause/Settings` prefab | Screen-space Overlay Canvas (sorting order 90) | Pause, Settings tabs, remap dialog | Pooled; disabled when closed |")
    R.append("| `AudioRoot`, `SaveSystem`, `GameFlow` prefabs | DontDestroyOnLoad | Services and state machines | Persistent |")
    R.append("")
    R.append("**Canvas structure:** `UIRoot` (Screen Space Overlay, CanvasScaler 1920×1080 match 0.5) → `SafeAreaRoot` (64/48 px margins) → HUD layer (sort 50), Panel layer (sort 60), Popup layer (sort 80), Pause layer (sort 90), Overlay/Toast layer (sort 100). World-space UI only for anchor markers and tutorial arrows in `MemoryWorld` (billboarded to camera). **World layer sort/parallax:** far (sorting order 0, parallax 0.15), mid (10, 0.40), near (20, 0.80), Z=0 3D play plane, foreground (30, 1.20), VFX (40), world-space markers (45). **Addressables:** paintings per chapter, memory-world layers per chapter, UI atlases, audio banks; unload chapter bundles when leaving the chapter and no overlay references them. **Folder layout:** `Assets/Scripts/{Domain,Application,Content,Infrastructure,Presentation,Editor}`, `Assets/Art/{Paintings,Environments,Characters,Objects,UI,VFX,Store}`, `Assets/Audio/{Music,SFX,UI}`, `Assets/Data/{Paintings,Localization}`, `Assets/Prefabs`, `Assets/Scenes`, `Assets/Tests/{EditMode,PlayMode}`, `Assets/ThirdParty` (only if a licence-registered package is added).")
    R.append("")
    R.append("## 10. UI acceptance checklist")
    R.append("")
    R.append("- [x] Every screen and popup has an ID, purpose, REQ links, layout, elements, states, actions, animation/sound IDs and edge cases (24 screens).")
    R.append("- [x] Every interactive element maps to an asset ID or typography token.")
    R.append("- [x] Every button/interactive component has default, pressed, disabled, focused, hover where relevant and state animations.")
    R.append("- [x] 2.5D soft-depth look is applied consistently to 2D UI and backdrops; no flat unshaded final rectangles are permitted.")
    R.append("- [x] Every background/foreground/character/button state has real ANM IDs.")
    R.append("- [x] Reward colour-combo values are referenced from `reward-map.md` (`COL-01..06`) and not redefined here.")
    R.append("- [x] Layout matrix covers 5 resolutions plus 150% text and +35% pseudo-localization.")
    R.append("- [x] Text remains readable at 150% without losing actions (rules + tests TC-A11Y-005/006).")
    R.append("- [x] No colour-only information; no unsafe flashing; photosensitivity rules referenced to `accessibility-localization.md`.")
    R.append("- [x] All sounds, animations and state cues use real IDs; analytics N/A everywhere.")
    R.append("- [x] First-launch overlays comply with ethics: no ads, purchases, consent or nags exist; Splash has no prompts.")
    R.append("- [x] Back, debounce, focus-loss and pause rules are specified and tested in `test-notes.md`.")
    R.append("")
    R.append("**Compliance note:** This file implements `modules/ui-and-screens.md` at Standard depth. All state colours and depth tokens are owned here and in `art-assets.md`; contrast values are measured in `data/contrast-results.json`; no screen duplicates reward-map values.")
    (DOCS / "screens-and-ui.md").write_text("\n".join(R) + "\n", encoding="utf-8")
    print("screens-and-ui.md written:", len(R), "lines;", len(S), "screens")


if __name__ == "__main__":
    main()
