# Release, Legal and Production

Owner: `modules/release-and-legal.md` (Standard checklist depth). Policy rows: `registers/policy-register.md`; risk register: `registers/risk-register.md`; open questions: `registers/open-questions.md`; decisions: `registers/decision-log.md`; ethics: `ethics-audit.md`; QA: `test-notes.md`.

## 1. Policy register

Every platform-specific rule is recorded as `POL-001..POL-009` in `registers/policy-register.md` with platform, rule, real source URL, date checked (2026-12-30), conservative value used, owner and next review date. Policy pages change; all consuming sections say **“verify current platform policy”** where a value is unverified. At design time the relevant areas are: Steam store page/capsule asset requirements (`POL-001`), Steam supported OS/hardware and Windows requirements (`POL-002`), Steam Deck compatibility criteria (`POL-003`), Steam content survey and age rating (`POL-004`), Steam user reviews and no incentivised reviews (`POL-005`), Steam refund policy (`POL-006`), IARC age-rating questionnaire (`POL-007`), Steam privacy/data practices (`POL-008`), and Steam localisation/store metadata (`POL-009`). No ad, IAP, subscription, analytics, consent, notification or UGC platform rules apply because none of those features exist (DEC-004).

## 2. Production plan and scope

### 2.1 MVP scope and cut list

**MVP (first shippable vertical slice, not final launch):** three restoration paintings (`LVL-01-01`, `LVL-01-02`, compressed `LVL-02-01`) with real rules, hints, save, input parity, one memory-world set and placeholder art (`TEMP-ASSET-001..012`), built to answer the Gate 4 pass test. No store page, no final art/audio, no economy UI beyond a Chroma counter.

**Launch scope (Standard):** 4 chapters × 6 story paintings = 24 paintings; 4 optional Marginalia; 1 Studio Hub with 12 visible restorations and 10 cosmetic tool finishes; 3 endings (A, B always; C via 4 Keepsakes + 4 Marginalia); 61 story beats; 3D characters and hero props against 2D parallax sets; full accessibility and English launch; Windows PC via Steam, Steam Deck Verified target; premium USD 19.99 planning tier. **Out of launch scope:** ads, IAP, subscriptions, battle passes, live events, daily loops, notifications, telemetry/analytics, cloud save, achievements, trading cards, controller rumble beyond optional XInput pulses, voice-over, additional launch languages, multiplayer, level editor, mod support, mobile/web/console ports. These are out because the design is a self-contained premium single-player story with no service dependency (DEC-004), and each would add privacy, moderation, store-policy or production cost without serving the promise.

**Cut list (in order, only if schedule/budget slips; each cut requires a DEC and affected-file updates):**
1. **Marginalia `LVL-X-01..04`** — cut first. Ending C condition becomes “all 4 Keepsake Threads” only (Keepsakes are on story paintings and remain). Removes 4 paintings, 24 bays, 8 art states, 1 bonus memory set reuse and their prompts/tests; story and Endings A/B unchanged. Saves roughly 2–3 production weeks (`ASM-028`).
2. **Three of the 10 cosmetic tool finishes** (`TU-02`, `TU-06`, `TU-08`) — keep 7 tool finishes; economy surplus increases by 190 Chroma; simulator re-run required. Saves ~1 art/VFX week.
3. **Steam Deck Verified target → Steam Deck Playable target** — keep 60 FPS target/30 floor but accept default controller layout and smaller UI text at 1280×800; requires DEC and updated `technical-plan.md`/POL-003 checks, not content removal.
4. **Ambient layer animations `ANM-ENV-*` reduce to 2 animated layers per world (mid + foreground), far/near static** — saves VFX/parallax tuning time; reduced-motion variants remain.

**Post-launch backlog (free patches only; no live ops):** (1) QoL + accessibility polish from launch reviews and support (weeks 1–4); (2) one free bonus painting pack (2–4 paintings) using existing worlds and schema (weeks 5–8); (3) localisation assessment/addition for one or two languages and/or photo-mode/Journal export (weeks 9–12). Each patch needs a DEC, content validation, regression pass and rollback plan; no paid DLC, season pass or daily event.

### 2.2 Definition of done

- **Feature:** requirement IDs linked from `registers/traceability.csv`; rules/edge cases implemented; EditMode/PlayMode tests pass; accessibility checks pass; no P0/P1 open; UX copy keyed; performance within budget; DEC recorded for any deviation.
- **Painting/content unit:** schema-valid site list; canonical replay pass; art `-B/-R` pair accepted; clue/hint matches; time target measured within ±25% in playtest; both story beats bound; Echo/Keepsake wired; validator zero errors.
- **Asset:** contract fields complete in asset register; acceptance check passed in-engine; licence/source recorded; prompt coverage row exists; no `TEMP-ASSET`; import/atlas/compression settings match spec.
- **Build:** host validators + Unity EditMode/PlayMode pass; P0 smoke list passes; no debug menu or TEMP-ASSET; 30-minute soak on Deck and PC; save migration/corruption tests; artifact checksummed and versioned.

### 2.3 Roles and responsibilities (RACI-style; team assumed small)

| Role | Responsibilities | Key deliverables / approval authority | Assumed allocation (`ASM-014`) |
|---|---|---|---|
| Designer / product owner | Vision, GDD ownership, content data, balance, playtests, decisions, scope | Approves design changes, content data, DEC entries; owns `GAME-DESIGN.md` | 1 person, 10–12 months (also producer) |
| Unity gameplay engineer | Domain rules, state machines, save, input, restoration easter, hints, tools | Approves engineering architecture, save schema, performance fixes | 1 engineer, 12 months |
| Unity UI/presentation engineer | Screens, UI stack, 2.5D presentation, VFX, audio integration, build pipeline | Approves UI implementation and accessibility wiring | 1 engineer, 10–11 months |
| 3D artist | 5 character models/rigs/animations, hero props, materials, lighting match | Approves 3D asset acceptance | 1 person, 7–9 months |
| 2D/UI artist | 28 painting pairs, 5 worlds × 4 layers, 12 studio overlays, UI/icons/portraits, store art | Approves 2D style, palette, asset acceptance | 1 person, 10–11 months |
| Composer / sound designer (contract) | 8 music families/15 outputs, 40 SFX bases/78 variants, mix, loudness | Approves audio deliverables and mix | Contract, 3–4 months part-time |
| QA / playtest lead (shared part-time) | Test case execution, device matrix, playtest moderation, release smoke, evidence log | Approves test evidence; can block release on P0/P1 | 0.4 FTE, months 4–12 |
| Producer / business owner | Schedule, budget, store page, vendor contracts, Steam submission, launch | Approves milestones, store copy, launch go/no-go | Same as designer/product owner in small team; separate if funded |
| Legal / privacy reviewer (contract) | IP/trademark check, privacy notice, licence audit, age-rating questionnaire review | Sign-off required before store submission | Contract, 1–2 weeks across M5–M6 |

### 2.4 Milestones (all durations `ASM`; calendar estimate 10–12 months)

| Milestone | Window | Key deliverables | Exit criteria | Dependencies |
|---|---|---|---|---|
| **M0 Design baseline** | 2026-12-30 (done at design level) | Standard package, asset prompts, registers, host validators | Package validator PASS (host); decisions/assumptions visible; prototype scope agreed | User brief; skill v3; shared org repos inspected |
| **M1 Prototype (Gate 4)** | Weeks 1–2 | Unity 6 greybox of 3 restoration units, real rules/hints/undo/save/input, TEMP-ASSET placeholders | 5-player Round 1 meets pass thresholds or a documented REVISE plan with retest date; no P0 | Unity project bootstrap; placeholder audio/art; 5 target players |
| **M2 Vertical slice** | Weeks 3–10 | Chapter 1 (6 paintings) + `LVL-02-01` tone tutorial + 1 memory world set + Studio hub tier 1; real art/audio for slice; content tool + validators; save migration harness | Round 2 (5–8 players) passes; Chapter 1 time 60–90 min; 60 FPS budget on Deck prototype; content pipeline stable | M1 PASS; 3D/2D style frames approved; composer first cues |
| **M3 Content production** | Weeks 11–26 | Chapters 2–4 (18 paintings) + 4 Marginalia; all 20 world layers, 12 UP overlays, 28 painting pairs; full 61 beats; 88 animations; 78 SFX variants; 15 music outputs; all UI | All 28 paintings schema-valid and canonical replay PASS; asset acceptance complete; content-complete build; no TEMP-ASSET | M2 exit; writing/art/audio schedules; full-time team |
| **M4 Beta, accessibility and polish** | Weeks 27–32 | Bug fixing, 150% text, reduced-motion/sound-off passes, 30-minute soak, save corruption/migration, Steam Deck verification, store assets/screenshots/trailer capture | All P0/P1 tests pass; all 27 contrast pairs pass in build; no open P0/P1; content lock | M3 content-complete; QA capacity; test devices |
| **M5 Demo / store page / playtest window** | Weeks 33–36 (2–4 weeks) | Public Steam page, optional demo/playtest build, screenshots/trailer/copy, 2–4 week feedback window, wishlist/survey review | Demo/survey gates met or fixes completed; store page approved; rating questionnaire submitted | M4 beta; store art; legal/privacy notice; Valve review |
| **M6 Launch (Gate 6)** | Week 37 | Release candidate build, Steam depot release, launch announcement, support/FAQ | Gate 6 checklist PASS with evidence; no open P0/P1; ethics audit PASS; policies current; legal/IP sign-off; rollback build ready | M5 gates; store page live; release smoke; sign-off table |
| **M7 Post-launch 90 days** | Weeks 38–50 | Hotfixes, tuning, free QoL/bonus patch, satisfaction review, localisation assessment | P0/P1 hotfix SLA; patch regressions pass; review response ≤3 business days; no manipulative retention additions | M6 launch; player feedback; support channel |

**Build-start gate (before M1 coding):** design baseline signed off, P0/P1 design gaps closed, prototype pass criteria agreed (this file + `test-notes.md` §5), Unity version/tool licenses ready, placeholder art/audio ready, 5-player recruiting plan ready. Any scope change after sign-off goes to the Decision Log and re-runs affected requirement/test review.

### 2.5 Budget assumptions (`ASM-025`; verify with vendors; USD)

| Cost line | Lean assumption | Notes |
|---|---|---|
| Designer/product owner (1, 11 months) | $45,000 | Blended contract/part-time rate; includes production duties |
| Unity engineers (2, 11 months) | $110,000 | Gameplay + UI/presentation; contract or small-studio rate |
| 3D artist (1, 8 months) | $40,000 | 5 characters/rigs, hero props, 21 skeletal clips, materials |
| 2D/UI artist (1, 11 months) | $45,000 | 56 painting states, 32 env assets, 57 UI outputs, 10 portraits, store art |
| Composer/sound designer (contract) | $15,000 | 15 music outputs, 78 SFX variants, mix/loudness pass |
| QA/playtest (0.4 FTE, 8 months) | $14,000 | Includes 2 playtest rounds and device smoke |
| Tools, licences, fonts, Git LFS, CI runner | $6,000 | Fonts are free OFL; cost is storage/CI/Unity seats if applicable |
| Store fees, legal/IP search, privacy notice, rating | $10,000 | Steam Direct fee, contract legal review, IP search |
| Contingency | $15,000 | ~5% buffer for rework, vendor overrun, extra testing |
| **Total planning assumption** | **$300,000** | Lean case $220,000 if two art roles combine and marketing is organic; validate quotes before greenlight |

No paid user acquisition is assumed for launch; a modest demo/Next Fest presence and organic community posts replace paid UA. All budget figures are planning assumptions, not commitments or guarantees.

## 3. Store and launch assets (Steam, English launch; verify current platform policy)

| Platform | App icon | Feature/cover image | Screenshots | Video | Short/long description | Keywords/category | Age rating | Submission notes |
|---|---|---|---|---|---|---|---|---|
| Windows PC (Steam) | `AST-UI-026` 1024×1024 PNG; used for app/library where required (verify Steam client art fields, POL-001) | `AST-STORE-001..005` (main 1232×706, library 600×900, header 920×430, small 462×174, vertical 748×896) + `AST-STORE-006` page background 1438×810; exact dimensions verify current Steamworks policy POL-001 | 6 real captures `AST-CAPTURE-001..006` 1920×1080 PNG; first screenshot shows restoration in progress (real UI), no mockups | 30 s trailer `AST-CAPTURE-007` 1920×1080 60 fps H.264, stereo AAC; optional/required preview per Steam policy, verify POL-001/009; storyboard below | Short description ≤ 300 characters (verify current Steam limit, POL-001); long description + 6 feature bullets below; English only at launch | Adventure, Casual, Indie, Puzzle, Story-Rich, Colorful, Relaxing; "Art Restoration", "Cozy Mystery", "Painterly" (verify Steam tags/categories) | Target **ESRB Everyone / PEGI 7** (gentle grief and missing-grandparent theme; no violence, no fear, no bad language); IARC questionnaire to be completed by owner before submission (HOLD; POL-007) | Steamworks app build via depot; store page review; content survey (POL-004); privacy notice URL on store page; no third-party SDKs or network permissions; verify current platform policy |

**Launch asset list (file names, specs, owner):**

| File name | Asset ID | Size / format | Size limit | Locale variants | Owner |
|---|---|---|---|---|---|
| `store_main_capsule.png` | `AST-STORE-001` | 1232×706 PNG, sRGB | Verify current Steamworks limit (POL-001) | Art no text beyond approved logo; English store copy separate | 2D/UI artist |
| `store_library_capsule.png` | `AST-STORE-002` | 600×900 PNG | Verify POL-001 | Art only | 2D/UI artist |
| `store_header_capsule.png` | `AST-STORE-003` | 920×430 PNG | Verify POL-001 | Art only | 2D/UI artist |
| `store_small_capsule.png` | `AST-STORE-004` | 462×174 PNG | Verify POL-001 | Art only | 2D/UI artist |
| `store_vertical_capsule.png` | `AST-STORE-005` | 748×896 PNG | Verify POL-001 | Art only | 2D/UI artist |
| `store_page_background.jpg` | `AST-STORE-006` | 1438×810 JPEG/PNG | Verify POL-001 | Art only | 2D/UI artist |
| `screenshot_01_restoration.png` | `AST-CAPTURE-001` | 1920×1080 PNG | Verify POL-001 | Real gameplay HUD in English; captions localized later if store localized | QA + 2D/UI artist |
| `screenshot_02_mixing.png` | `AST-CAPTURE-002` | 1920×1080 PNG | Verify POL-001 | Real gameplay | QA |
| `screenshot_03_memory_world.png` | `AST-CAPTURE-003` | 1920×1080 PNG | Verify POL-001 | Real gameplay | QA |
| `screenshot_04_studio_restored.png` | `AST-CAPTURE-004` | 1920×1080 PNG | Verify POL-001 | Real gameplay | QA |
| `screenshot_05_journal.png` | `AST-CAPTURE-005` | 1920×1080 PNG | Verify POL-001 | Real gameplay | QA |
| `screenshot_06_painted_door.png` | `AST-CAPTURE-006` | 1920×1080 PNG | Verify POL-001 | Real gameplay | QA |
| `trailer_30s.mp4` | `AST-CAPTURE-007` | 1920×1080 60 fps H.264/AAC, 30 s | Verify Steam limit | Music/no voice; on-screen text English; captions file | Composer + editor |
| `app_icon_1024.png` | `AST-UI-026` | 1024×1024 PNG | Verify POL-001 | N/A | 2D/UI artist |
| `logo_lockup.png` | `AST-UI-024` | 1024×512 PNG with alpha | N/A | Logo lettering in English; translate only if a later DEC adds languages | 2D/UI artist |

**Store copy (English; truthful, no guaranteed retention/revenue claims, no spoilers beyond the premise):**

- **Title:** Art Restoration Studio — The Paintings That Remember
- **Short description (247 characters; within the conservative 300-character planning limit — verify current Steam limit):** "Restore damaged paintings, mix memory pigments and step into the worlds hidden inside them. Inherit your grandmother's atelier as Elio and uncover why she vanished — and what the hidden canvas of you remembers. A cozy 2.5D art-restoration mystery."
- **Long description:**
  > *Every painting holds a memory. Every colour hides a secret. And some memories are waiting to be painted back into existence.*
  >
  > You are Elio, a young apprentice painter who inherits your grandmother's abandoned atelier. The studio is full of damaged canvases, faded colours, broken frames and a note: “Start with the sea.” When you clean, mend and repaint the first painting, its tide begins to move — and you step through the frame into a coastal village frozen inside the memory.
  >
  > Restore each painting bay by bay: sweep away the dust, mend torn canvas with the right weave, scrape away overpaint, then mix pigments at the Colour Laboratory. Seven memory hues come from six base pigments, and later you add tones and glazes. When a painting is whole, it wakes — and its memory world opens.
  >
  > Restore 24 story paintings across four chapters, plus optional Marginalia. Fill Vell Atelier with restored furniture and living paintings. Discover what your grandmother Maren, the Keeper of Memories, was protecting — and why a gentle grey erasure called the Colourless is creeping through her gallery. At the end of the final painting, decide what keeping a memory truly means.
  >
  > There is no fail state, no timer and no combat. Hints, undo and reset are always free. Play comfortably at your own pace.
- **Feature bullets:**
  - Restore 24 story paintings and 4 optional Marginalia with five tactile tools: Loupe, Soft Fan, Linen Needle, Palette Knife and Colour Mixer.
  - Mix seven memory hues from six base pigments, then add Pale and Deep tones, double-washes and final glazes.
  - Step into four painted memory worlds: a harbor at low tide, a glasshouse garden, the Keeper's studio and the last kitchen by the sea.
  - Watch Vell Atelier come back to life through 12 visible studio restorations and 10 cosmetic tool finishes.
  - Follow Elio, Maren, Nia, Mosskin and Wren through 61 short, skippable story beats and three complete endings.
  - Play fully with keyboard/mouse or gamepad; colourblind-safe symbols, reduced-motion mode, 150% text, sound-off captions and hold-free controls are built in.
- **What's New template:** “Patch <version>: <one-line fix>. Thank you for restoring with us. If you find a problem, please report it via the support link.” No urgency or apology-farming.
- **Competitor differentiation:** unlike time-management or hidden-object art games, the core verb is **restoration itself** — physical layer work and pigment mixing — and the reward is a walkable memory world plus a family mystery, with no fail state, no ads and no purchases inside the game.
- **Trademark/similarity summary:** preliminary internal check only; formal trademark and “similar game” search is **HOLD** (`OQ-008`) and must be completed by legal before store submission. No existing game characters, titles, music or art are knowingly copied; if a conflict is found, record DEC and rename/redesign before store page goes live.
- **No misleading claims:** no “addictive”, “guaranteed hours”, “game-changing”, “best” or performance guarantees; feature bullets match implemented content; no unreleased content in screenshots/trailer.

**Preview video storyboard (30 seconds; hook in first 3 seconds):**

| Time | Visual (real in-engine capture) | On-screen text | Audio / music | Purpose |
|---|---|---|---|---|
| 0:00–0:03 | Close-up: a grey painted wave; Elio's brush touches it and a bright Tide-blue bloom spreads; camera pulls back to show the canvas breathing | “Every painting holds a memory.” (no other text) | Soft brush stroke → `MUS-002-A` first piano note; no loud stinger | Hook: restoration is physical and magical |
| 0:03–0:08 | Restoration Easel: clean grime, drag linen weave, scrape overpaint; each action shows a quick 0.5 s result | “Clean. Mend. Scrape.” | `SFX-GP-001/004/006`; gentle music continues | Show the tactile core loop plainly |
| 0:08–0:14 | Colour Laboratory: two vials pour, swirl, Tide card flips, paint fills a bay; quick cut to bay-restore burst | “Mix the colour a memory needs.” | `SFX-GP-008/009/010/014`; pitch rises | Show the distinctive pigment puzzle |
| 0:14–0:20 | Awakened painting → Step Into Painting portal → Nia waves on Harbor Quay; quick cuts of Glasshouse, Studio Memory, Last Kitchen | “Step inside.” | `SFX-GP-019/020`; `MUS-007-A` blooms | Show the central promise: paintings are doors |
| 0:20–0:25 | Studio restoration montage: front window clears, gallery rail hangs, studio piano returns, restored paintings on the wall; brief glimpse of three ending cards with no spoilers | “Bring the studio back to life.” | `MUS-001-B` layer enters; warm chord | Show progression, ownership and coziness |
| 0:25–0:30 | Logo lockup `AST-UI-024` over the restored studio, title, “No fail state. No timer. Hints always free.” | “Art Restoration Studio — The Paintings That Remember” + “Wishlist on Steam” | `MUS-006-A` resolves to quiet tail | Clear title, honest tone, call to action |

**Screenshot plan (6 captures, 1920×1080, in order, real gameplay only):**
1. `AST-CAPTURE-001` — Restoration Easel mid-restoration of *The City That Went Quiet*; caption “Restore paintings bay by bay”; proves tactile cleaning/painting and readable painting.
2. `AST-CAPTURE-002` — Colour Laboratory with Tide Pale result and clue card; caption “Mix hues and tones from six pigments”; proves pigment system and non-colour icons.
3. `AST-CAPTURE-003` — Elio inside Harbor Quay with Nia and anchors; caption “Step into the memory inside each painting”; proves 2.5D memory worlds.
4. `AST-CAPTURE-004` — Vell Atelier after several restorations with Elio by the piano; caption “Bring your grandmother's studio back to life”; proves visible studio progression.
5. `AST-CAPTURE-005` — Memory Journal with threads, Keepsake and Echo note; caption “Collect threads, keepsakes and the story behind them”; proves collection/story depth without spoilers.
6. `AST-CAPTURE-006` — The painted door in the Last Kitchen with Maren's silhouette (back view) and warm light; caption “Every memory is waiting to be painted back”; atmosphere, no ending spoiler.

## 4. Soft launch / demo playtest and launch checklist

**Soft launch / demo window (Standard checklist; premium PC):** 2–4 weeks (`ASM-029`) with a public Steam page and, if feasible, a time-boxed demo or Steam Playtest build covering Chapter 1's first 2–3 paintings plus the Studio Hub and one memory world. Because the game has no telemetry, measures come from store page impressions/wishlists (Steamworks aggregate), opt-in anonymous post-play survey outside the game (no PII) and moderated sessions. Targets (`ASM`): at least 100 survey responses or 8 moderated sessions; demo completion ≥ 55%; median enjoyment ≥ 4/5; “want to play full game” ≥ 4/5; wishlist conversion ratio to be reviewed (no invented benchmark; compare after launch); crash reports ≤ 2% of sessions; no P0 in demo. Go/No-Go gates: **Proceed** if enjoyment ≥ 4, completion ≥ 55%, crash reports ≤ 2%; **Tune** if completion 40–55% or clarity issues with a fix plan ≤ 2 weeks; **Fix** if P0/P1 or enjoyment < 3.5; **Stop/Re-scope** if median enjoyment < 3 after one re-test or core comprehension < 3/5. Any gate decision goes to the Decision Log.

**Launch/update checklist:**
- [ ] All store assets exist in required formats/sizes and are approved by 2D/UI artist + producer (HOLD until build capture).
- [ ] Store copy, screenshots and trailer show only implemented, captured gameplay; no spoilers beyond the premise; no guaranteed claims.
- [ ] Privacy notice URL live on store page; data inventory confirmed (no data collected by game); age-rating questionnaire complete (POL-004/007).
- [ ] Policy register reviewed and signed by producer/legal (HOLD).
- [ ] IP/trademark search complete or documented HOLD decision; licence register complete.
- [ ] Release candidate passes host + Unity tests, P0 smoke list, 30-minute soak, Deck/PC smoke, save corruption/migration.
- [ ] Rollback build ready on Steam beta branch; support contact/FAQ live; review response plan ≤ 3 business days.
- [ ] Demo/soft-launch gates met or a documented DEC to proceed/re-scope.

## 5. 90-day post-launch plan

| Window | Focus | Actions | Rollback / kill switch |
|---|---|---|---|
| Weeks 1–2 | Stability and support | Monitor Steam reviews, support inbox, crash reports (player-submitted); hotfix P0/P1 within 48–72 h; publish FAQ and known-issues note; no new features | Steam `default` branch rolled back to launch build if a hotfix regresses; hotfix patch branch retained |
| Weeks 3–4 | Tune from evidence | Review survey comments, review sentiment, step-back/abandonment feedback (no telemetry: rely on reviews/surveys/support); adjust hint prompts, tutorial copy, accessibility defaults; re-run affected tests | Content/config changes ship as a patch under the same branch rollback; any content change validated by schema/replay |
| Weeks 5–8 | First free content/QoL patch | Ship 2–4 free bonus paintings using existing worlds + top-rated QoL/accessibility requests; content validation, Round-3 mini playtest (3–5 players), full regression | Previous depot build retained; content manifest rollback; no server dependency |
| Weeks 9–12 | Second update and satisfaction review | Free polish patch (photo/journal export, localisation assessment for one language if demand is clear, or additional accessibility options); publish Thank You Test retrospective and decide whether any further free content is justified | Previous depot build retained; any localisation added only after key extraction + pseudo-localisation + in-context QA |
| Ongoing | Review response / incident | Respond to reviews within 3 business days (`ASM`); privacy/security incident process below; no seasonal events, no paid-only progress, no fake urgency | Feature flags are local config; for any future online service, safe-default kill switch required before enabling |

**No live-ops team** is sized; post-launch patches are produced by the same small team on a maintenance allocation. If the team moves on, the game remains complete and offline-playable as shipped.

## 6. Legal, privacy and compliance

### 6.1 Ethics and policy summary

- **Ethics audit:** `ethics-audit.md` — all rows PASS (`ETH-001..` covering mechanics, reward, story, endings, screens, accessibility, absence of ads/IAP/data). No open FIX. Compliance sign-off owner: producer, date HOLD until team forms/launch (`OQ-007`). Re-run the audit after any feature, copy, price or economy change.
- **No ads, IAP, subscriptions or purchases inside the game.** The only money exchange is the one-time Steam purchase, handled by Valve under Steam's terms; in-game store copy/refunds refer to Steam's refund policy (`POL-006`). No parent gate is needed inside the game because there is no in-game purchase, data sharing, external link or chat. A static privacy notice on the store page covers the no-data practice.
- **Age rating / content:** target **ESRB Everyone / PEGI 7** (verify with IARC questionnaire, POL-007). Content notes: gentle themes of grief, a missing grandparent and a magical erasure; no violence, blood, weapons, horror, sexual content, drugs, alcohol, gambling, bad language, UGC or chat. A child reading the story sees a warm family mystery. Owner completes the platform content survey (POL-004) before store page goes live; HOLD until submitted.
- **No manipulative design:** no paid randomness, gambling look-alikes, fake urgency, guilt copy, forced notifications, loot boxes, energy timers, battle passes or pay-to-win. There is no way to pay for progress or endings (ethics rules 1–15). No guaranteed retention/revenue claims are made anywhere.

### 6.2 Privacy policy and data inventory

| Data item | Purpose | Required? | Legal basis | Collected from | Shared with | Retention | Deletion method | Consent category | Child rule |
|---|---|---|---|---|---|---|---|---|---|
| Save file: painting/bay progress, unlocks, Chroma, Echoes, Keepsakes, endings seen, story flags | Resume single-player progress | Yes for play; stored locally only | Performance of the game / legitimate local function; no transmission | Player's own device | No one — never leaves device | Until player deletes save or uninstalls | Delete local save file / Reset Save in Settings / uninstall | N/A — not collected by developer | Same local-only rule; no account or child data |
| Settings file: audio, accessibility, controls remap, language | Apply preferences | Yes for convenience; local only | Local function; no transmission | Player's device | No one | Until player resets/uninstalls | Reset to defaults / delete file | N/A | Same |
| Optional local log file (warnings/errors, no PII) | Support troubleshooting if player chooses to share | No — off unless dev/diagnostics build; release logs sanitized | Local only; never uploaded | Player's device | No one unless player voluntarily attaches it to support | Rolling max 1 MB | Delete log file | N/A | No personal data; support asks guardian for minors |
| Steam purchase/account data | Store purchase, refunds, library | Yes for purchase, handled by Valve | Valve's own terms/privacy | Steam client/store | Valve (platform), not the developer beyond aggregate sales | Per Steam policy | Via Steam account/privacy tools | N/A — platform | Per Steam family/child rules |
| Opt-in post-play survey (if run externally, e.g., web form) | Soft-launch/demo feedback | No | Consent | Volunteer respondent | Survey host only; no PII requested | Until analysis complete, then deleted | Delete responses / do not include identifiers | Explicit opt-in; no minors without guardian consent | Guardian consent and assent for minors; no PII requested |

- **What is never collected:** real name, email, precise location, contacts, microphone, camera, photos, advertising ID, device fingerprint, behavioural telemetry, crash reports or gameplay analytics. There are zero runtime network calls (`TC-RELEASE-003`). No third-party SDKs.
- **Privacy policy outline (store page, English at launch):** what the game stores locally (save/settings); what it does not collect; how to delete local data (Reset Save, delete save folder, uninstall); Steam purchase data handled by Valve; children's privacy (no data collection, family-friendly); changes to the notice; contact/support channel; effective date. Publication URL and legal review are **HOLD** (`OQ-008`); task owner producer + legal reviewer; due before M5 store page goes live.
- **Regional requirements to verify with legal:** GDPR/UK GDPR (no personal data processing by developer), CCPA/CPRA (no sale/share), COPPA (no personal information from children, not child-directed advertising, no online services), platform data-safety/privacy forms. Because the game collects/transmits nothing, the conservative design is to keep it that way; any future analytics or cloud-save proposal must first update this table, add consent, and re-run ethics audit (would be a DEC).
- **Children's data:** game is family-friendly 10+; no account, chat, UGC, external links, ads or purchases inside the game; no behavioural data; no parent gate needed inside the product because no in-game data sharing/purchase/external link exists.

### 6.3 Ad and IAP disclosures

**N/A — the game contains no ads and no in-app purchases.** It is a one-time premium purchase on Steam. No rewarded ads, interstitials, banners, loot boxes, battle passes or subscriptions exist; no remove-ads product exists. Store copy states “No ads. No in-game purchases. Offline single-player.” Refunds/support follow the platform store policy (`POL-006`); developer support contact is the Steam support/community channel or a support email published at launch (HOLD until team/contact confirmed, OQ-008).

### 6.4 Licence register

| Asset / Package ID | Name | Author / source | Type | Licence | Commercial use? | Attribution? | Modification? | Proof / link | Verification date |
|---|---|---|---|---|---|---|---|---|---|
| `AST-FONT-001` | Fraunces | Undercase Type / Google Fonts | Font | SIL Open Font License 1.1 | Yes | Not required in-game; credit in credits | Yes (under OFL) | https://fonts.google.com/specimen/Fraunces | 2026-12-30 |
| `AST-FONT-002` | Atkinson Hyperlegible | Braille Institute / Google Fonts | Font | SIL Open Font License 1.1 | Yes | Not required in-game; credit in credits | Yes (under OFL) | https://fonts.google.com/specimen/Atkinson+Hyperlegible | 2026-12-30 |
| Unity Editor + core packages | Unity 6000.3.30f1 LTS, URP, Input System, UGUI/TextMeshPro, Test Framework, Localization | Unity Technologies | Engine/tool | Unity Terms of Service + Unity Companion License; verify seat tier and terms | Yes, per Unity licence | Per Unity terms | Per Unity terms | https://unity.com/legal/terms-of-service | 2026-12-30 |
| Blender (if used for DCC) | Blender 4.x | Blender Foundation | Tool (not distributed) | GNU GPL v3 (tool); output original work | Yes | No (tool not shipped) | N/A | https://www.blender.org/about/license/ | 2026-12-30 |
| Python (tooling only) | Python 3.10+ | Python Software Foundation | Tool (not distributed) | PSF License 2.0 | Yes | No | N/A | https://docs.python.org/3/license.html | 2026-12-30 |
| Git LFS (tooling only) | Git LFS | GitHub | Tool (not distributed) | MIT | Yes | No | N/A | https://github.com/git-lfs/git-lfs/blob/main/LICENSE | 2026-12-30 |
| `AST-ART-*`, `AST-ENV-*`, `AST-CHAR-*`, `AST-OBJ-*`, `AST-UI-*`, `AST-VFX-*`, `AST-STORE-*` | 2D art, UI, VFX, store art (generated or commissioned) | WaterWheelSite / commissioned artists; generated from `asset-engine.md` prompts | Art | Project-owned original work; if AI generation tools are used, verify tool terms and platform AI disclosure before release | Yes | No | Yes | `asset-engine.md`; commission contracts retained in project records | 2026-12-30 (prompts) / HOLD at asset creation |
| `AST-MESH-001..011` | 3D characters, rigs, props | WaterWheelSite / commissioned 3D artist | 3D art | Project-owned original work; commission contract assigns IP | Yes | No | Yes | Concept sheets `AST-CHAR-001..005`; contracts retained | HOLD until commissioned |
| `SFX-*`, `MUS-*` | 78 SFX variants, 15 music outputs | WaterWheelSite / commissioned composer-sound designer | Audio | Project-owned original work; commission contract assigns all rights, or CC0 library entries added here before use | Yes | No (unless library requires; then record) | Yes | `asset-engine.md`; contracts retained | HOLD until commissioned |
| Any third-party asset not listed | — | — | — | **Not permitted** unless added to this register with proof before use | — | — | — | — | — |

- **AI-generated content:** prompts in `asset-engine.md` may be used with image/audio generation tools or commissioned artists. Before release, owner records which tool(s) were used, confirms commercial-use terms, follows current Steam AI content disclosure (verify `POL-004`/current Steamworks policy), and keeps generation records. No prompts imitate a named living artist or existing IP. If AI disclosure is required on the store page, it is added plainly and honestly.

### 6.5 IP clearance checklist

| Check | Status | Owner / next step |
|---|---|---|
| Title “Art Restoration Studio — The Paintings That Remember” and short title search in target market | **HOLD — not yet performed** (`OQ-008`) | Legal/producer: run USPTO/EUIPO/UKIPO and Steam/store search before M5 |
| “Too similar to existing game” check across mechanics, art, characters, names, UI, audio | **HOLD — preliminary only**; no known identical game identified; formal check before store page | Producer + legal: document comparable titles and differentiation |
| Character names Elio, Maren, Wren, Nia, Mosskin, Vell Atelier, Brackenby | **HOLD — not cleared** | Legal: trademark/common-law search before M5 |
| Music/SFX originality | Original compositions planned; no copied melody or existing game sound; verify with composer contract | Composer + producer: originality warranty in contract; similarity check before launch |
| Commissioned art/audio ownership | Contract templates required; assignment of all IP to WaterWheelSite/owner | Producer: signed contracts before work begins |
| Open-source licences | Fonts OFL — attribution text in credits; tools not distributed; Unity terms recorded | Producer: assemble `THIRD-PARTY-NOTICES.txt` before M5 |
| Store copy and metadata | Drafted here; verify current Steam limits and no misleading claims | Producer: final review at M5 |

If any search finds a conflict, record a DEC, rename/redesign before store page goes live, update every occurrence of the changed ID/name, and re-run affected checks.

### 6.6 Terms, support and incident handling

- **Terms/EULA:** no separate EULA is required beyond Steam's standard terms for a single-player offline game without accounts or online services; if legal review requests one, publish via Steam EULA field before launch. Support URL/email published on store page at M5 (`OQ-008`).
- **Support FAQ topics:** how to save/where saves live; how to reset progress; accessibility options; how to report a bug; known issues; refunds via Steam; language support. Response target: 3 business days (`ASM`).
- **Security note:** no secrets or API keys in the client; no PII in logs; no network calls; save is local JSON with schema validation and clamps; no unnecessary permissions or background services.
- **Incident process (privacy/purchase/ad-policy/security):** (1) detect via review/support/audit; (2) disable affected feature if any via local patch/kill switch (no server exists — a hotfix patch or Steam branch rollback is the mechanism); (3) notify producer/legal owner within 24 h; (4) reproduce and fix; (5) publish honest notice if player data or safety was affected; (6) record incident + fix in Decision Log; (7) re-run affected tests and release patch with rollback build ready.

## 7. Sign-off table

| Role | Name | Decision | Date | Exceptions with owner |
|---|---|---|---|---|
| Design / product owner | HOLD — production team not yet formed (`OQ-007`) | Design baseline prepared for review; not signed | — | Assumptions ASM-001..030 remain open until confirmed |
| Engineering lead | HOLD — not yet assigned | Technical plan ready for review; no build exists | — | Unity package versions, performance budgets to verify at bootstrap |
| Art lead | HOLD — not yet assigned | Art direction and prompt pack ready; no assets produced | — | All generated art/3D/audio production not started; store captures HOLD |
| Audio lead | HOLD — not yet assigned | Audio direction and prompt pack ready; no audio produced | — | Loudness and mix verify at production |
| QA lead | HOLD — not yet assigned | Test plan ready; Gate 4/6 HOLD | — | 107 test cases not executed in Unity |
| Legal / privacy reviewer | HOLD — not yet retained | Privacy design (no data) drafted; formal review and IP search not done | — | OQ-008; privacy notice, EULA if required, IP/trademark clearance before M5 |
| Business owner / producer | HOLD — not yet assigned | Budget/milestones are planning assumptions | — | Budget, vendors, Steam page, rating questionnaire HOLD |

## 8. Acceptance checklist

- [x] Every platform policy item has a `POL` entry with source, date checked, owner and next review (`POL-001..009`).
- [x] Store assets, copy, preview video storyboard and screenshot plan are specified for Steam.
- [x] Soft-launch/demo plan has a 2–4-week window, metrics and go/no-go gates (`ASM`).
- [x] MVP scope, launch scope, cut list, roles, milestones, budget assumptions and ≥10 risk rows exist in registers.
- [x] Age rating target, privacy policy outline, data inventory, children's rules and disclosures are specified; no ads/IAP exist.
- [x] Every third-party asset/package is in the licence register (fonts, Unity packages, tools, original commissioned assets).
- [x] Trademark and similarity check is listed with honest `HOLD` status and owner/next step before store submission.
- [x] 90-day post-launch plan has rollback/hotfix branch and review cadence.
- [x] Legal/privacy sign-off owner and date are recorded as HOLD pending team/legal; no false pass.
- [x] No store copy violates `references/ethics.md` rule 15 (no guaranteed retention, revenue or addiction claims).

**Compliance note:** This file implements `modules/release-and-legal.md` at Standard checklist depth. All policy URLs are recorded in `registers/policy-register.md` and must be re-verified before submission; store assets/screenshots/trailer and legal sign-offs are HOLD because no build, team or legal review exists yet. No fabricated clearance, policy approval or performance/revenue claim is made.
