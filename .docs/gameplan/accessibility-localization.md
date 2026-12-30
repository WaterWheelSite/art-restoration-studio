# Accessibility and Localization

Owner: `modules/accessibility-and-localization.md`. UI token values and screen layouts are in `screens-and-ui.md`; motion and sound IDs are in `animation-audio.md`; gameplay hold rules are in `mechanics.md`. Measurable accessibility items carry IDs `A11Y-01..16` used in traceability and `test-notes.md`.

## 1. Accessibility requirements

| A11Y ID | Area | Requirement | Measurement / acceptance | Tests |
|---|---|---|---|---|
| `A11Y-01` | Colour and contrast | Normal text at least **4.5:1**; large text and essential UI at least **3:1**; colour is never the only signal | All 27 token pairs in `data/contrast-results.json` PASS (lowest text 4.65:1; focus ring 3.59:1); re-check after any palette change | `TC-A11Y-001` |
| `A11Y-02` | Colourblind modes | Colourblind-safe palette plus **shape, icon, pattern and name** for every hue, tone, state and combo step | Every hue card carries icon + name + repeating pattern; every tone badge has a distinct shape; every bay/anchor state has outline glyph + caption; test protanopia, deuteranopia, tritanopia simulation | `TC-A11Y-002`, `TC-A11Y-003` |
| `A11Y-03` | Sound-off play | Whole game completable with sound off; every critical audio cue has a visual, text or haptic substitute | Full 28-painting sound-off playthrough completes all 4 Keepsakes, Ending C, all settings; every SFX base has a visual substitute in `animation-audio.md` §3 | `TC-A11Y-004`, `TC-AUD-005` |
| `A11Y-04` | Reduced motion | Settings toggle removes screen shake, flash, zoom, rapid motion, parallax, ambient drift, button bounce, portal camera push and particle motion; replaces with colour, outline or text | Compare all 88 animations with mode on: no disallowed motion; ambient layers static; button press uses static sprite swap; camera FOV fixed at 28° | `TC-A11Y-007`, `TC-ANM-004` |
| `A11Y-05` | Text size | Settings option for larger text at **100% / 125% / 150%** of body size without clipping or losing actions | Layout test at 100% and 150% on 1280×720, 1280×800, 1920×1080, 2560×1080, 3840×2160; all 24 screens reflow or scroll with every action reachable | `TC-A11Y-005`, `TC-A11Y-006` |
| `A11Y-06` | High contrast | Optional high-contrast mode thickens outlines (5 px), removes paper texture behind text, strengthens focus and bay/anchor outlines | Visual check in low-light and bright-light scenarios; all contrast pairs still pass; no colour-only state | `TC-A11Y-008` |
| `A11Y-07` | Keyboard navigation | Complete play and navigation with keyboard only, visible focus, logical tab order, no focus trap | Full menu, tutorial, restoration, mixing, memory world, settings, ending and credits by keyboard only; Esc closes top overlay; focus returns on close | `TC-A11Y-009` |
| `A11Y-08` | Gamepad parity and remapping | Every action reachable on XInput gamepad; all bindings remappable with conflict resolution | Full game completed on gamepad in test; remap every action, resolve conflicts, persist across restart; no action requires mouse | `TC-A11Y-010`, `TC-UI-012` |
| `A11Y-09` | Hold-free input | A hold-free toggle converts every hold/drag gesture to press/release or press-once; outcomes, Chroma and seals identical | Complete `LVL-01-01`, `LVL-01-02`, `LVL-02-01` and a rift painting with hold-free on: same Chroma, same seals; gamepad and keyboard tested | `TC-A11Y-011` |
| `A11Y-10` | Screen reader and semantics | Every interactive element has label, role, value and state; screen-reader pass on menu, gameplay HUD, mixing, settings, anchor, choice and error popups; state changes announced | Desktop screen-reader API test (platform screen reader via Unity Accessibility/OS bridge where available; if unavailable in prototype, manual semantic tree review + labelled focus audit is required before release) | `TC-A11Y-012` |
| `A11Y-11` | Photosensitivity | No more than **3 flashes per second**; no full-screen white flash; respect WCAG 2.3.1 guidance | Frame-by-frame review of VFX flipbooks, combos COL-03..06, portal, awakening, chapter confetti, ending; count luminance transitions > 10% across full screen; max 3/s | `TC-A11Y-013` |
| `A11Y-12` | Captions and text alternatives | Captions for meaningful story and audio cues; no meaning carried only by sound; all story is text | Review every SFX base for visual substitute; captions toggle shows sound descriptions; all 61 story beats are text with speaker names | `TC-AUD-005`, `TC-NAR-004` |
| `A11Y-13` | Accessible tutorial | Tutorial follows mechanics rules and is tested in standard, sound-off and reduced-motion modes; skippable and replayable | Complete tutorial in each mode; skip available at every step; replay from Pause and Settings; no timer or forced hold | `TC-CORE-018`, `TC-A11Y-014` |
| `A11Y-14` | Pause and exit | Pause or leave safely without losing major progress; every screen reachable by Back | Pause → Return to Studio / Main Menu saves; alt-tab auto-pauses; crash-free restart within 2 s; every screen has back behaviour | `TC-UI-003`, `TC-UI-004`, `TC-SAVE-005` |
| `A11Y-15` | Target size and spacing | Interactive targets at least **48×48 px** at 1080p and 48×48 physical-equivalent at minimum window; at least 8 px spacing between adjacent targets | Measure every button, icon, vial, slot and node; hit areas ≥ 48 px; focus ring never clipped | `TC-UI-007` |
| `A11Y-16` | Localization readiness | English (`en-US`) at launch; every string in a localization key; fonts cover English + punctuation; 35% expansion reserve; no RTL at launch | Key extraction check: zero hard-coded visible strings except debug; pseudo-localization +35% layout test passes; no missing glyphs; no baked text except logo | `TC-A11Y-015`, `TC-NAR-004` |

### Reduced-motion mode — exact behaviour

| Element | Standard | Reduced motion ON |
|---|---|---|
| Screen transitions (`ANM-UI-001/002`) | 320/240 ms fade + 12 px drift | Instant cut |
| Button idle/hover/focus/press/release | 1.5 px shimmer, 2 px lift, 6 px press, spring overshoot | Static default/focused/pressed sprites; no lift, bounce or shimmer |
| Popups/toasts | Scale 0.92→1.0, slide 24 px | Alpha-only or instant |
| Ambient parallax layers (`ANM-ENV-001..020`) | Slow drift, sway, cloud, motes | Static layers; no parallax, no motes |
| Camera | Horizontal follow smoothing; FOV push 28→25° on awakening; portal push | No FOV change; instant camera placement; portal replaced by 300 ms warm fade |
| Screen shake | Max 3 px on bay restore | None |
| VFX flipbooks (`ANM-FX-001..008`) | 8-frame animation, particles | Instant final-state glow/outline, no moving particles; captions retained |
| Character idle/walk | Sway and limb cycles | Static pose / glide with no limb cycle |
| Chapter confetti / ending particles | 60 pooled petals, slow drift | Static prism card, title and text |
| Hazard | N/A — no rapid flashing exists in standard mode either | Same |

Reduced motion leaves all timing windows generous (no timed inputs exist) and never removes information; it is a Settings toggle saved immediately.

### Colourblind-safe signals

- **Hue identity:** icon (wave, sun, petal, leaf, star, crescent, hearthstone), repeating pattern (waves, rays, dots, chevrons, diamonds, horizontal lines, crosshatch) and text name; the hue card is cream with dark ink or dark hue with cream icon per measured contrast; never colour alone.
- **Tone identity:** Pure = single ring, Pale = feather, Deep = dark droplet; badge shape differs.
- **Weave identity:** Linen = square grid, Cross = X lattice, Herringbone = chevron rows; pattern and name appear on Clue Card and Hints.
- **Bay state:** outline style (dashed = dirty, stitched = torn, grey hatch = overpainted, amber ring = ready, solid gold + check = restored, grey ripple = faded) plus caption.
- **Seals:** different emblems (door-and-brush, thread-and-eye, brush-and-star) and labels.
- **Combo steps:** 4-point spark, two-petal, cross-stitch, check seal, door glyph, thread ribbon plus pitch and caption.

### Photosensitivity and audio safety

- No full-screen white flash exists. The brightest combo glow `#FFF3C4` covers at most 35% of screen at peak for ≤ 260 ms and never repeats more than 3 times per second. COL-05/06 use slow fades ≥ 500 ms. VFX flipbooks are 4–8 frames at 12 fps with no luminance transition above 10% full-screen.
- Audio has no harsh buzzer, alarm or sudden high-volume sting; Clouded mixes use a soft descending sound at −12 dB relative to reward chimes; loudness target −16 LUFS, peaks < −1 dBTP.

## 2. Localization

- **Launch languages:** **English (`en-US`) only** at launch. Reason: small team, 61 story beats and 172+bay clue strings with delicate wordplay; a single polished language is preferred to rushed translations. The string system, fonts and layout are built for future localisation; adding a language is a post-launch patch only after a DEC.
- **Future language candidates (not launch commitments):** Spanish (es-419), French (fr-FR), German (de-DE), Brazilian Portuguese (pt-BR), Italian (it-IT), Japanese (ja-JP), Simplified Chinese (zh-Hans). RTL (Arabic/Hebrew) is not planned; if added later, mirror layouts, icon direction, number formatting and font coverage must be planned and tested.
- **String keys:** every visible string uses a unique key: `ui.<screen>.<element>`, `lvl.<nnn>.title`, `lvl.<nnn>.clue.<bay>`, `lvl.<nnn>.echo`, `story.stb_<nnn>.line_1/2`, `tutorial.t<nn>.line_<n>`, `hint.tier<t>.<reason>`, `ending.<a|b|c>.*`, `settings.*`, `caption.sfx_<area>_<nnn>`. No text is baked into images except the approved logo lockup `AST-UI-024`.
- **Fonts:** Fraunces (`AST-FONT-001`, SIL OFL 1.1) for display and headings; Atkinson Hyperlegible (`AST-FONT-002`, SIL OFL 1.1) for body/UI/captions. Fallback fonts: Georgia for Fraunces, Verdana/Arial for Atkinson Hyperlegible. English coverage includes letters, digits, punctuation, typographic apostrophe, en/em dashes and ellipsis; font SDF atlases pre-baked for these glyphs and dynamic fallback for missing characters.
- **Text expansion:** allow at least **35%** expansion for all body, button, card and story text; test with pseudo-localization (`[!! Ţĥé þáìñţìñĝš ţĥáţ ŕéḿéḿþéŕ !!]`) at 1920×1080 and 1280×720. Clue strings are authored ≤ 90 characters and wrap to 3 lines if expanded.
- **Formatting:** English plural rules (`one`/`other`) at launch; numbers formatted with locale separators (for example Chroma `1,340`); no dates, times, currency or addresses are displayed in-game; Chroma is a fictional glow and never shown with a currency symbol. All counts use `Intl`-equivalent local number formatting via the localization table.
- **Workflow:** write in English using keys → key extraction validation (`tools/validate_package.py`) → pseudo-localization +35% layout test → translation (future) → in-context QA in every screen including HUD and popups → store metadata localization (English launch only) → native-speaker review before any new language ships. Age-appropriate language checked per language.
- **Content checks:** story lines authored ≤ 84 characters per line; clues ≤ 90 characters; UI labels short with tooltips; no idioms that break literal translation in critical instructions (Clue text uses concrete sensory words, and Hints use plain grammar patterns).

## 3. Acceptance checklist

- [x] Every accessibility item (`A11Y-01..16`) has a measurable acceptance criterion and test case.
- [x] Sound-off and reduced-motion full playthroughs are in the test plan, not only settings presence.
- [x] Colourblind variants, high-contrast option and photosensitivity review are specified.
- [x] Keyboard-only flow and screen-reader labels are specified.
- [x] Launch language (English), fonts, RTL plan (none at launch), expansion rule and string-key workflow are specified.
- [x] No text is baked into images except the approved logo.
- [x] Settings contain independent Music, SFX, Mute, Haptics and Reduced Motion controls, plus Hold-free, Gentle Guidance, Captions, Screen Shake, High Contrast, Text Scale and Control Remap.
- [x] Target sizes (48×48 px minimum, 8 px spacing) and focus order are measured; one-hand play is not a target platform requirement but keyboard-left-hand and gamepad layouts are tested.

**Compliance note:** This file owns measurable accessibility/localization rules; `screens-and-ui.md` references them rather than duplicating thresholds. Contrast values are measured in `data/contrast-results.json` (27 PASS, 0 FAIL). Screen-reader runtime verification and the full sound-off/reduced-motion playthroughs are `HOLD` until a Unity build exists (`test-notes.md` §5-6).
