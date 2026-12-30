# Technical Plan

Owner: `modules/unity-engineering.md`; general standards in `references/unity-production-standards.md`; dimension rules in `references/dimension-and-camera-guide.md`; mechanics state rules in `mechanics.md`; test design in `test-notes.md`; release process in `release-legal.md`.

## 1. Technical baseline

| Item | Decision | Exact version or rule | Reason | Owner |
|---|---|---|---|---|
| Unity version | LTS policy | **Unity 6000.3.30f1 LTS** (the exact editor version proven by the shared `WaterWheelSite/unity-publishing-pipeline` README, checked 2026-12-30 — FACT-PROJECT; confirm current LTS patch at project bootstrap before locking) | Stability; shared portfolio pipeline compatibility | Tech lead |
| Render pipeline | URP | URP package bundled with Unity 6000.3.30f1; pin the resolved package version in `Packages/manifest.json` at bootstrap (`ASM-019`) | Needs 3D characters + 2D sprites/layers + post-processing on Steam Deck | Tech lead |
| Scripting backend | IL2CPP | IL2CPP for Windows x64 player builds; Mono only in the Editor | Performance, stripping, release consistency | Tech lead |
| Minimum OS / runtime | Windows | Windows 10 64-bit (version 21H2+) and Windows 11; DirectX 11 minimum, DirectX 12 optional; verify current Steam requirements (`POL-002`; "verify current platform policy") | Matches Steam audience and Steam Deck | Tech lead |
| Steam Deck | Verified target | SteamOS 3.x, 1280×800 16:10, Proton runtime; XInput gamepad; 60 FPS target / 30 FPS floor; all text readable at 1280×800; auto-configuration applies; verify current Valve criteria (`POL-003`) | Stretch PC target from brief's PC focus | Tech lead |
| Input | Unity Input System | `com.unity.inputsystem` pinned to the version compatible with Unity 6000.3 LTS at bootstrap; action map separated from device events (`SYS-002`) | Mouse/keyboard + XInput gamepad parity and remapping | Gameplay engineer |
| UI text | TextMeshPro via UGUI | `com.unity.ugui` + TMP Essential Resources; SDF fonts Fraunces and Atkinson Hyperlegible | Crisp text at 1080p–4K and 150% scale | UI engineer |
| 3D/2D tools | URP 3D renderer + 2D sprite/parallax layers | Plane-constrained 3D on Z=0, painted 2D layers sorted by renderer order, Canvas UI | Hybrid 2.5D representation `DEC-006` | Tech lead |
| Data format | ScriptableObjects + JSON export | Authoring ScriptableObjects in `Assets/Data`; canonical content exported/validated against schema version 1 JSON (`data/paintings.json` shape); save JSON with `schema_version` | Designer workflow, validation, canonical replay | Content/Tools engineer |
| Testing | Unity Test Framework | `com.unity.test-framework` pinned at bootstrap; EditMode domain/logic tests + PlayMode scene/flow tests; host Python validators | Automated regression before build | QA + engineers |
| Localization | Unity Localization or keyed string table | `com.unity.localization` pinned at bootstrap, or a keyed JSON table if the package adds unnecessary weight; all strings keyed, English only at launch | String keys, no baked text, future translation | UI engineer |
| Version control | Git + Git LFS | Git branches `main`, `feat/*`, `fix/*`, `content/*`; Git LFS tracks `*.psd`, `*.kra`, `*.blend`, `*.fbx`, `*.wav`, `*.png` over 2 MB | Team workflow with binary art/audio | Producer |

**Vendor naming:** no ad, IAP, analytics, consent or notification SDK exists in this game (premium offline single-player, DEC-004). No vendor is named anywhere. Steamworks features in scope are store distribution and optional Steam Cloud if added later behind an interface; the MVP is local-only (`ASM-024`).

## 2. Architecture and key systems

**Assemblies (layers, dependency direction inward):**
- `ArtStudio.Domain` — pure C# rules: bay state machine, pigment recipe validation, rift ordering, unlock predicates, Chroma ledger, ending conditions. No UnityEngine dependency where practical.
- `ArtStudio.Application` — use cases / commands: StartPainting, ApplyTool, MixVials, PaintBay, ClaimEcho, ClaimThread, PurchaseRestoration, ChooseEnding.
- `ArtStudio.Content` — ScriptableObjects, JSON loaders, schema validation, stable ID catalogs.
- `ArtStudio.Infrastructure` — save files, atomic write/backup, settings persistence, keyed localisation loading, platform-free services.
- `ArtStudio.Presentation` — MonoBehaviours, UI presenters, camera, 3D character driver, CanvasMaskPainter, VFX/audio hooks.
- `ArtStudio.Editor` — content tool, import validators, build checks, debug menu (editor-only).
- `ArtStudio.Tests.EditMode`, `ArtStudio.Tests.PlayMode` — test assemblies.

**Scene loading strategy:** `Boot` loads persistent services; `MainMenu` and `StudioHub` are full scenes; `Restoration` and `MemoryWorld` are additive scenes loaded through `SCR-LOAD-01`; heavy painting textures and chapter audio are addressable and unloaded on exit. Scene load threshold 400 ms; loading overlay shows after 400 ms and fades out in 240 ms. No per-frame allocations in gameplay hot paths (mask painting uses preallocated buffers; UI binds via change events, not `Update` polling).

| System | Responsibilities | Interface / events | Failure and offline behaviour | Test hooks |
|---|---|---|---|---|
| `SYS-001` GameFlow | Boot → Splash → Menu → Studio → Restoration → Memory World → Ending; pause; save-and-quit; new story | `IGameFlow.StartNew()`, `Continue()`, `EnterPainting(id)`, events `StateChanged` | Works fully offline; on missing content ID returns to Studio with toast; no crash | `TC-UI-001..004`, `TC-CONT-001` |
| `SYS-002` InputRouter | Maps keyboard/mouse/gamepad to control intents (`CTR-01..18`), remapping, debounce, hold-free conversion | `IInputIntent` (`Move`, `Interact`, `Back`, `UseTool`, `Hint`, `Pause`, `Mix`, `Undo`, `ResetBay`, …) | If gamepad disconnects mid-hold, releases intent safely and opens Pause; keyboard/mouse always available | `TC-UI-012`, `TC-A11Y-009/010/011` |
| `SYS-003` PaintingLoader | Loads painting data, validates schema, binds art `-B/-R` and bay masks, tracks painting state | `IPaintingRepository.Get(id)`, `LoadBays(id)`, event `PaintingLoaded` | Missing art/data fails validation in build; at runtime shows error popup and returns to Wall, never half-loads | `TC-CONT-001/002`, validator |
| `SYS-004` RestorationRules | Bay state machine, layer predicates, weave/overpaint/paint rules, rift ordering, chain, seals, undo stack (20) | `BayState Evaluate(Action)`, events `BayRestored`, `BayFaded`, `PaintingAwakened`, `StateRejected(reasonKey)` | Deterministic, no network; rejects invalid action with caption key; never throws on player input | `TC-CORE-001..022`, EditMode suite |
| `SYS-005` PigmentLab | Recipe table, multiset comparison, tone modifier rules, double-wash coat state, cached recipe | `MixResult Mix(vials, target)`, `ValidateCoat(bay, coat)` | Deterministic; Clouded result returns `ResetWell`; no resource consumed | `TC-CORE-008..013`, `tools/replay_paintings.py` |
| `SYS-006` CanvasMaskPainter | CPU paint-coverage masks (512×288 per painting), brush stamp, hold-to-fill 600 ms, progress events | `IReadOnlyList<byte> Masks`, `PaintAt(bay, uv, radius)`, `ProgressChanged` | Mask data saved as discrete layer completion, not pixel state; cheap to restore; no GPU readback required | `TC-CORE-006`, `TC-PERF-004` |
| `SYS-007` MemoryWorldController | Memory-world scene state, anchors, Echo, Focus, story beat, exit | `RestoreAnchor(id)`, `ClaimEcho()`, `ClaimThread()`, events `AnchorRestored`, `ThreadClaimed` | Anchor states saved after each action; leaving and re-entering resumes; no fail state | `TC-CORE-019..022` |
| `SYS-008` SaveSystem | Versioned JSON save, atomic write + backup, corruption recovery, settings | `Load()`, `Save(GameState)`, `TryRecover()`, events `SaveFailed(reason)` | Offline only; write failure → `SCR-ERROR-01`, last good save kept; backup `.bak`; no PII | `TC-SAVE-001..006` |
| `SYS-009` EconomyService | Chroma awards (idempotent keys), purchases, unlocks, ending conditions | `Award(key, amount)`, `TryPurchase(id)`, `IsUnlocked(id)` | Pure local ledger; no server; guards against double claims and negative balance | `TC-ECO-001..006`, `tools/simulate_economy.py` |
| `SYS-010` HintService | Generates Tier 1/2/3 hint text and highlight targets from authoritative bay state; tracks Hint presses for Unaided; auto-assist thresholds | `HintResult GetHint(bayId, tier)`, `MarkHintUsed(paintingId)` | Never disagrees with solution because it reads the same data; auto-assist does not count as hint | `TC-CORE-014..017` |
| `SYS-011` JournalService | Threads, Echo notes, Keepsakes, story replay, ending stamps | `JournalView Build(save)` | Read-only view over save; missing entry hidden, not error | `TC-CONT-007` |
| `SYS-012` AudioManager | Music crossfades/layers, SFX variants, ducking, quiet dip, mixer sliders, focus loss, haptics | `PlayMusic(id, fade)`, `PlaySfx(id, variantRule)`, `SetLayer(family, on)`, `Duck(dB, ms)` | Missing clip logs sanitized warning and uses silent fallback; sound-off fully supported; focus loss mutes and restores | `TC-AUD-001..006`, `TC-ANM-*` |
| `SYS-013` UIManager | Screen stack, popup stack, focus, back order, debounce, toasts, input blocking | `Push(screenId)`, `Pop()`, `ShowPopup(id)`, `SetFocus(id)` | Back closes top overlay first; rapid taps debounced; no network or consent screens | `TC-UI-001..014` |
| `SYS-014` SettingsAccessibility | Persists and applies Music/SFX/Mute/Haptics, Reduced Motion, High Contrast, Text Scale, Hold-free, Gentle Guidance, Captions, Screen Shake, remaps | `SettingsChanged` event; immediate apply | Local JSON; default values if file missing; changes never block play | `TC-A11Y-004..011`, `TC-UI-009` |
| `SYS-015` StoryService | Displays 61 beats, skippable, marks seen, replay, dialogue portraits | `ShowBeat(stbId, context)`, `MarkSeen(stbId)` | Local string keys; missing key falls back to key name and logs sanitized error | `TC-NAR-001..004` |
| `SYS-016` LocalizationService | Keyed string lookup, counts/plural formatting, English tables | `Get(key, args)`, `FormatNumber(int)` | Missing key returns `[key]` visibly in dev and key name fallback in release; English only | `TC-A11Y-015` |
| `SYS-017` BuildValidator (Editor/CI) | Validates content schema, asset bindings, canonical replay, no `TEMP-ASSET`, no cheat menu in release | CLI `-executeMethod BuildValidator.RunAll` | Fails build with non-zero exit and report artifact; no partial build | `TC-CONT-001/002/009/010` |
| `SYS-018` ContentTool (Editor) | Author paintings/bays, preview masks, auto-generate hint text, export JSON schema v1 | Editor window `Tools/ArtStudio/Content Tool` | Editor-only; stripped from player build | Content checks |

**Platform interfaces:** none of ads, IAP, analytics, consent, notifications or multiplayer exist. Steam distribution is handled by the shared publishing pipeline at build/publish time (`reuse-register.csv`, `unity-publishing-pipeline` CONFIGURE). No network calls are made by the game at runtime.

## 3. Save system

- **Location:** `%USERPROFILE%/AppData/LocalLow/WaterWheelSite/ArtRestorationStudio/save.json` (`Application.persistentDataPath`); backup `save.bak.json`; settings `settings.json` (separate so corrupt progress never resets accessibility settings); previous schema versions migrated in memory.
- **Saved state (schema version 1):**
  - `schema_version`, `save_id`, `created_at`, `updated_at` (ISO-8601, informational only).
  - `progress`: per-painting `{id, state, bays: [{bay, grime_done, tear_done, overpaint_done, undercoat_done, paint_done, cached_recipe?}], hints_used, echo_claimed, thread_claimed, seals: {attuned, unaided}}`, `current_painting`.
  - `memory_world`: per-painting `{anchors_restored: [ids], echo_claimed, focus_claimed, visited}`.
  - `economy`: `chroma`, `owned_restorations`, `owned_tool_finishes`, `awarded_chroma_ids` (idempotency set), `ending_choice`, `endings_seen`, `keepsakes`, `marginalia_completed`.
  - `story`: `beats_seen`, `tutorial_complete`, `tutorial_replay_pending`.
  - `meta`: `last_chapter_unlocked`, `last_level_id`, `play_time_seconds` (optional, non-critical), `three_doors_stamp`.
- **Not saved:** particle states, animation phases, camera transient, hover/focus, any PII. Accessibility/settings separate file: music/sfx/mute/haptics, reduced_motion, high_contrast, text_scale, hold_free, gentle_guidance, captions, screen_shake, remap table, language (`en-US`).
- **When saved:** after each bay layer completion (debounced 250 ms), after bay restore, painting awakening, each anchor restore/Echo/Focus claim, story beat seen (debounced), purchase, ending choice, settings change (settings file), Pause → Return, and app focus loss when stable. Atomic write: serialize to `save.tmp` with schema validation, flush, if `save.json` exists move it to `save.bak.json`, then atomically replace `save.json` with `save.tmp`; max save size 256 KB; no sensitive data.
- **Corruption recovery:** load `save.json`; on parse/schema failure load `save.bak.json`; if that fails, show `SCR-ERROR-01` with New Story/Quit and keep `save.corrupt` copy. A backup is considered valid only if schema passes.
- **Migration chain:** `SaveMigrator` registry `{fromVersion → toVersion}` applied sequentially before load; example for a future v2: `v1→v2` adds `memory_world[p].echo_note_read=false` with a default and renames `hints_used` to `hint_press_count`; migration is pure, covered by fixture tests `TC-SAVE-004`. Current ship version is 1; no migration needed yet, but registry and fixture folder exist.
- **Clock manipulation:** no timers, streaks, daily rewards or offline earnings exist; timestamps are informational only and never grant or remove anything. Changing the system clock changes nothing.
- **Offline/reinstall:** fully local; reinstall without backup starts a new save. Steam Cloud is NOT in MVP (`ASM-024`); if added later, it sits behind `ISaveBackend` and must preserve atomic local write and conflict prompt.
- **Save tests:** kill process mid-write, disk full/read-only, corrupt JSON, valid main + corrupt backup, schema mismatch, rapid save storm (250 ms debounce), reinstall, clock forward/back, migration fixture from v0 fixture to v1, storage path with non-ASCII user name.

## 4. Determinism and repeatability

**N/A for physics-dependent outcomes** — the game has no rigidbody physics, no physics-driven puzzle resolution and no procedural generation. All outcomes are deterministic state rules:
- Bay predicates and pigment multiset checks live in `ArtStudio.Domain` and are covered by EditMode tests; `tools/replay_paintings.py` replays the 8 canonical samples and confirms deterministic end states.
- CanvasMaskPainter reports coverage progress for feel, but a bay is restored only on boolean layer completion (hold 600 ms auto-fill or full-mask coverage); results are input-timing independent within the documented tolerance.
- VFX randomness uses `seed = hash(paintingId) + bayIndex*31 + step` so QA can reproduce particle patterns; gameplay state does not read the RNG.
- No cross-device physics divergence can change a restoration, unlock, Chroma total or ending. Tests still run the three prototype paintings twice on two resolutions and require identical final state and seals (`TC-CORE-022`).

## 5. Performance budgets

All values are `ASM-021` starting budgets; measure on real hardware with Unity Profiler, Frame Debugger and Memory Profiler. Target platforms are Windows PC and Steam Deck (no mobile/web targets).

| Metric | Steam Deck (low target) | Minimum Windows PC (GTX 1050 / Ryzen 3 1200 class) | Recommended Windows PC (GTX 1660 / Ryzen 5 3600 class) | Notes |
|---|---|---|---|---|
| Target FPS | 60 target, never below 30 | 60 target, never below 30 | 60 target, never below 30 | 1280×800 Deck; 1920×1080 min PC; 1440p/4K recommended |
| Draw calls | ≤ 180 | ≤ 180 | ≤ 220 | 4 parallax layers + 3D characters/props + UI; SRP batcher on |
| Working memory | ≤ 1.8 GB | ≤ 2.0 GB | ≤ 2.5 GB | Tracked over 30-minute soak |
| Build size (installed) | ≤ 4.0 GB | ≤ 4.0 GB | ≤ 4.0 GB | Verify current Steam depot limits (`POL-002`) |
| Cold start to Main Menu | ≤ 8 s | ≤ 6 s | ≤ 4 s | After first-run shader warm not counted; report both |
| Painting load (additive) | ≤ 2.0 s | ≤ 1.5 s | ≤ 1.0 s | From Studio Wall to interactive easel |
| Memory-world load | ≤ 1.5 s | ≤ 1.2 s | ≤ 0.8 s | Additive scene + 4 layers |
| Input-to-feedback latency | ≤ 100 ms | ≤ 100 ms | ≤ 100 ms | Every tool stroke begins visible/audible feedback |
| GC allocation in gameplay | ≤ 64 B/frame | ≤ 64 B/frame | ≤ 64 B/frame | Mask painting and UI event-driven; no per-frame LINQ |
| Texture memory | ≤ 512 MB | ≤ 512 MB | ≤ 768 MB | Paintings streamed per chapter |
| Audio memory | ≤ 96 MB | ≤ 96 MB | ≤ 96 MB | Music streamed |
| 30-minute soak | No leaks, stable FPS ≥ 50 avg, memory plateau ± 5% after minute 5 | Same | Same | Required before release in one session hitting all screens |

- **Battery/heat:** Steam Deck 30-minute play session target ≤ 12 W average (ASM; measure with Deck performance overlay); reduce to 30 FPS battery-saver only as an optional setting, never default.
- **Memory warning handling:** if OS signals low memory (if available via platform API), release unloaded chapter painting textures and addressable handles before showing an error; scenes are small enough that this is a safety net, not expected path.
- **WebGL context loss:** N/A — no web build.
- **Frame pacing:** vsync on by default; 60 Hz and 40 Hz (Deck 40 FPS cap) supported; 30 FPS floor; no frame-rate-dependent gameplay.
- **Optimisation rules:** addressables per chapter, occlusion culling for 3D props, max one real-time directional light with blob shadows on Deck quality tier, VFX pooled, UI canvases split into static/dynamic to limit rebuilds.

## 6. Platform adaptation

| Platform | Build format and size rule | Session expectation | Features trimmed | Input | Ad flow differences | Save/lifecycle notes |
|---|---|---|---|---|---|---|
| Windows PC (Steam) | 64-bit Windows IL2CPP build, zip/depot; installed size ≤ 4 GB (`ASM-021`); verify Steam asset limits (`POL-002`) | 25–40 min sessions; 8–10 h completion | None | Keyboard + mouse, XInput gamepad, full remap | N/A — no ads | Local save at `persistentDataPath`; Steam overlay focus loss pauses; alt-tab safe; no cloud in MVP |
| Steam Deck (Verified target) | Same Windows build via Proton; 1280×800 16:10; text ≥ 24 px at 100%, 150% supported; all touch-free gamepad controls | 20–40 min handheld sessions | Optional lower shadow/VFX quality tier; still 60 target / 30 floor | Built-in Steam Deck controls mapped to XInput actions; full remap; on-screen labels use gamepad glyphs | N/A — no ads | Sleep/resume mid-painting must restore safely; Proton prefix save path; verify suspend/resume during restoration and memory world (`TC-SAVE-005`) |

Steam Deck verification criteria and store asset requirements change; re-check at build (POL-002/003/004). No Android back button, web focus resize or phone-specific notches apply.

## 7. Build, CI, release and rollback

- **Versioning:** SemVer `MAJOR.MINOR.PATCH` + monotonic build number; artifact name `ArtRestorationStudio_<version>_win64_<buildNumber>.zip`; content manifest hash in `content_manifest.json`; changelog generated from conventional commits.
- **Build profiles:** `Windows-Release` (IL2CPP, LTO, no development console, managed stripping level Medium, addressables remote-free) and `Windows-Dev` (development build, profiler, debug menu). No other targets at launch.
- **Reproducible build steps (planned, HOST/HOLD until a Unity project exists):**
  1. `python tools/validate_package.py` — design-data and prompt coverage pass.
  2. `python tools/replay_paintings.py` — canonical sample replay pass.
  3. Unity batchmode: `-executeMethod BuildValidator.RunAll` — content, asset binding, no TEMP-ASSET, no cheat menu in release.
  4. Unity batchmode: run EditMode tests and PlayMode smoke tests; any P0/P1 failure stops the build.
  5. Unity batchmode: build `Windows-Release` for Win64 IL2CPP.
  6. Post-build: artifact size check ≤ 4 GB, scan logs for PII and errors, upload artifact + checksums.
  7. Manual smoke on a Windows PC and Steam Deck (P0 smoke list in `test-notes.md` §7).
- **Shared pipeline reuse:** `WaterWheelSite/unity-publishing-pipeline` (CONFIGURE) is the preferred orchestrator for build profiles, contamination audit and artifact validation; the repo pins the pipeline version at integration time. Its README targets include web/mobile portals that are not in this game's scope; use only the Windows/desktop lane and its audit rules.
- **CI:** GitHub Actions (or the org's existing CI runner) runs host Python validators on every push; Unity jobs run on a licensed self-hosted/unity-licensed runner. Build artifacts retained 30 days; release candidates tagged `v*`.
- **Release checklist:** all P0/P1 tests pass; 30-minute soak; save migration and corruption tests; accessibility pass; Steam store page assets/screenshots and description; policy register reviewed; ethics audit all PASS; no TEMP-ASSET; no debug menu; licence register complete; privacy notice published on store page; build uploaded as a Steam depot branch `release-candidate`.
- **Staged rollout / rollback:** upload to `beta` branch → internal + external 5–8 player smoke → set `default` branch; if P0 appears, roll back `default` to previous build via Steamworks branch build ID; content hotfix rollback ships previous `content_manifest.json`. Because content is local, no server kill switch is needed; any future service stays behind an interface with safe default.
- **Feature flags:** none needed for MVP beyond the editor debug menu; quality tier (Deck/PC) is a local preset, not a remote flag.

## 8. Debug / cheat menu (QA only, stripped from release)

| Cheat / tool | Behaviour | Gate |
|---|---|---|
| F1 — Debug overlay | FPS, memory, current painting/bay state, seed counter, input device | Only compiled when `UNITY_EDITOR || DEVELOPMENT_BUILD`; excluded from `Windows-Release` by `#if` and asmdef define |
| F2 — Unlock all paintings | Marks all story/Marginalia `Available` and all chapters unlocked | Same gate |
| F3 — Complete current bay | Runs the real restoration predicates for the active bay (for flow testing) | Same gate |
| F4 — Add Chroma +500 | Adds 500 Chroma using normal cap clamp, no award key | Same gate |
| F5 — Warp to painting | Loads `LVL-xx-yy` from a text prompt | Same gate |
| F6 — Spawn Echo/Focus ready | Marks anchors restored in current memory world | Same gate |
| F7 — Set ending flags | Sets `keepsakes`, `marginalia_completed`, `ending_choice` test values | Same gate |
| F8 — Save corruption test | Writes invalid JSON/truncates a temp copy for backup testing (never touches a user's real save) | Same gate; dev builds only |

**Proof of strip:** `ArtStudio.Editor.asmdef` sets `includePlatforms: ["Editor"]`; `DebugCheats` is wrapped in `#if UNITY_EDITOR || DEVELOPMENT_BUILD`; `BuildValidator.RunAll` invokes `StripCheck` and searches the release managed assembly/IL2CPP symbols for `DebugCheats` and cheat key handlers, failing the build if found. Test `TC-CONT-010` runs the strip check and asserts no debug menu opens on F1 in a release build.

## 9. Coding standards and hygiene

- **Structure:** domain rules in `ArtStudio.Domain` with no scene references; MonoBehaviours thin presenters; composition over inheritance; stable string IDs never used as display names; data-driven parameters only where designers tune them.
- **Style:** C# conventions (PascalCase types/methods, `_camelCase` private fields, `I` prefix interfaces); nullable reference types enabled where practical; no magic numbers for costs/timings (use content data or `Constants` with IDs); one class per file; XML docs only on public domain APIs.
- **Logging:** `ILogger` wrapper; release logs warnings/errors only; never log PII, full user paths, tokens or save contents; sanitized error codes in `SCR-ERROR-01`.
- **Error handling:** validate at boundaries (content load, save load, input, platform focus); never throw on player input; domain returns result objects with caption keys; catch and report unexpected errors with sanitized stack to local log file (max 1 MB rolling, local only).
- **Git policy:** feature branches from `main`; PR review for every change; binary assets via Git LFS; `Assets/**/*.meta` committed; no generated `Library/`; commit messages conventional (`feat:`, `fix:`, `content:`, `docs:`); architecture decisions recorded in `registers/decision-log.md`.
- **Third-party packages:** only Unity official packages and the fonts listed; every package and licence recorded in `release-legal.md` licence register; no abandoned packages with incompatible licences.
- **No hidden network:** zero runtime HTTP/socket calls; test `TC-RELEASE-003` blocks any network permission/endpoint in the build (offline privacy).

## 10. Technical acceptance checklist

- [x] Unity version (6000.3.30f1 LTS baseline), URP, package pinning rule and reproducible build steps are recorded; HOST steps honestly marked HOLD until a Unity project exists.
- [x] Every system (`SYS-001..018`) has responsibilities, interface/events, failure/offline behaviour and test hooks.
- [x] Ads, purchases, analytics, consent and notifications do not exist; core is offline and no service is required. Steam integration is limited to distribution/launch via the shared pipeline.
- [x] Save is atomic with backup, schema version and migration chain; clock manipulation N/A; corruption recovery specified.
- [x] Physics determinism is `N/A — deterministic rules only`; deterministic test approach specified.
- [x] Performance budgets include 60 FPS target / 30 FPS floor, memory, load time, build size and a 30-minute soak test for Steam Deck and PC.
- [x] Platform adaptation covers Windows PC and Steam Deck; policy entries exist in `registers/policy-register.md`.
- [x] Debug/cheat menu is listed and proven stripped from release via editor-only assembly, `#if`, `BuildValidator.StripCheck` and `TC-CONT-010`.
- [x] Multiplayer/network is not requested and not designed; would be BLOCKED by the skill's missing network module.

**Compliance note:** This file implements `modules/unity-engineering.md` at Standard depth. Version numbers marked ASM/HOLD must be pinned when the Unity project is created; no claim is made that the Unity build, CI run, performance test or strip check has executed, because no Unity project exists in this repository yet.
