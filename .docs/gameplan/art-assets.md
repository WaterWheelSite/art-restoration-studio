# Art Direction and Asset Pipeline

Owner: `modules/art-and-asset-pipeline.md`. Full asset contract register: `data/asset-register.csv`; every generated output prompt: `asset-engine.md`; motion/audio IDs: `animation-audio.md`; screen placement: `screens-and-ui.md`; colour-combo reward values: `reward-map.md`.

## 1. Art direction

- **Visual pillars:** (1) *The studio feels lived in* — every object carries paint-stained fingerprints, softened corners and a use history; (2) *Memories are vivid, not ghostly* — restored paintings and memory worlds are warm, tactile and full of colour, never translucent blue holograms; (3) *Colour is the magic* — the seven memory hues are the brightest, most meaningful elements, while the Colourless is a soft, sad, desaturated grey-blue that never becomes horror; (4) *Hand-made over machine-perfect* — brush texture, paper grain, visible weave and organic silhouettes; (5) *A door is always a door* — frames, arches, handles and thresholds repeat as the visual grammar of memory.
- **Five reference adjectives:** **tactile, luminous, painterly, handcrafted, wistful.**
- **Six reference images in words (mood board):**
  1. A sunlit atelier window with a single dust-filled beam falling across a wooden easel and a canvas that seems to glow from inside.
  2. A close-up of a painter's thumb wiping ultramarine from a brass palette, paint caught in the fingerprint ridges.
  3. A coastal village seen through an ornate frame: pale morning sun on blue water, drying nets, a small figure waving from a stone quay.
  4. A colour laboratory shelf of hand-blown glass bottles in amber, rose, ivory and deep blue, each with a simple embossed symbol, catching window light.
  5. A warm kitchen door with wet paint and two fingerprints, opening onto twilight sea light while a kettle steams on a table set for two.
  6. A grey shoreline under a colorless sky where one small folded paper boat keeps a stubborn patch of blue and warm yellow.
- **Palette mood:** warm parchment, deep ink and teal for the studio and UI; each chapter shifts the accent balance — Chapter 1 warm dust and morning gold, Chapter 2 glass-green and bright noon, Chapter 3 amber desk lamps and violet dusk, Chapter 4 deep twilight blues with gold door light and seven-hue prism accents. The seven memory hues are `Tide #2670A3`, `Sun #E3A72F`, `Rose #B63F5C`, `Leaf #5E9B52`, `Violet #7656A6`, `Dusk #3A4668`, `Hearth #8F603E`; each has light/deep values and is always paired with icon + name + pattern.
- **Shape language:** rounded rectangles, arches, ovals, torn paper edges, brush-stroke arcs and thread curves. Characters have soft, readable silhouettes: Elio's apron wedge, Maren's shawl triangle, Wren's faded apron edge, Nia's raincoat bell shape, Mosskin's antler-and-round-body silhouette. Avoid sharp aggressive shapes, casino geometry, glowing red eyes or horror silhouettes.
- **Material language:** oil paint on linen, gessoed canvas, raw wood, aged brass, hand-blown glass, cream paper, felt, wool, ceramic. 3D materials are stylised PBR: matte wood with soft sheen, painted metal with worn edges, glass with warm refractions, cloth with visible weave; no mirror-chrome or plastic toy gloss.
- **Lighting:** one fixed top-left 45-degree key light in every 2D asset and painted backdrop; 3D characters and props use a warm key from upper-left and a cool teal rim from camera-right, matching the painted light in all five worlds. No world uses a different light direction.
- **Scale and camera relationship:** Elio is 1.72 m in the 3D world; standard doorway 2.2 m; easel 1.9 m; studio room about 18 m wide. Side-view perspective camera at 28° vertical field of view, roughly 12 m from the Z=0 play plane, with gentle horizontal follow. 2D backdrops are composed for a 1920×1080 16:9 safe frame and extended to 21:9 via extra layer edges.
- **Silhouette and readability:** gameplay targets (tool icons, bay outlines, hue cards, anchor markers) must read at 64 px with colour removed; characters must read as black silhouettes at 15% screen height; bright reward colours never sit behind clue text or markers.
- **How each world looks new:**
  - **Vell Atelier (hub):** dusty plaster and teal wallpaper, bay window, easels, shelves, drying rack, Colour Lab bench, reading nook, inner atelier door; 12 UP overlays progressively restore light, furniture and plants.
  - **Harbor Quay (Ch1 memory):** dawn sea, stilted coastal village, lighthouse, stone quay, nets and gulls; palette Tide/Sun/Hearth/Dusk.
  - **Glasshouse Garden (Ch2 memory):** iron-and-glass roof, noon light, lemon terraces, tiled path, height marks on a tree, hanging vines; palette Leaf/Sun/Tide/Rose.
  - **Keeper's Studio Memory (Ch3 memory):** sunlit studio wall of pinned sketches, long workbench, open cabinet, thread rug, open door; palette Hearth/Sun/Violet/Rose.
  - **Last Kitchen by the Sea (Ch4 memory):** twilight window, kitchen table set for two, painted door with luminous seam, kettle steam, small mitten; palette Dusk/Tide/Sun/Hearth/Rose.
- **How restoration/progression is visible:** each painting has a paired damaged (`-B`) and restored (`-R`) image; restoring a bay changes the mask over the same composition; completing a painting makes the canvas breathe and lifts its painted details. The Studio Hub gains 12 overlays and a hanging restored painting for every Memory Thread claimed. The gallery and Journal fill with restored `-R` art.
- **Content to avoid:** photorealism, gore, weapons, horror tropes, scary grey monsters, gambling/slot/casino visuals, neon saturation, flat unshaded UI, off-palette purple/cyan gradients, modern brand logos, baked text (except the approved logo lockup), any existing IP or AI-model imitation of a named living artist.

## 2. Dimension and representation

**Chosen 2.5D definition (DEC-006):** a *hybrid side-view diorama* — 3D stylised characters and selected hero props (easel, pigment vials, Colour Lab bench, anchor props, frames, Keeper's door) move on a constrained X–Y plane at Z=0 in front of layered painted 2D backdrops; 2D soft-depth UI overlays frame the scene. This follows the user brief's "expressive 3D characters and detailed art objects within a side-scrolling world" and `references/dimension-and-camera-guide.md` §3 ("2D foreground/background with 3D props or effects" combined with "3D models with movement constrained to a plane").

| Concern | Specification |
|---|---|
| Movement constraints | Characters move on X (horizontal, -9 to +9 m in Studio, per-world bounds 18–24 m in Memory Worlds) and ground Y; no Z movement, no jump, no fall. Collisions are against world bounds and a walk-band floor, not physics puzzles. |
| Camera projection | Perspective camera, 28° vertical FOV, positioned at (x, 1.6 m, -12 m) looking at the play plane; orthographic-like flatness achieved by narrow FOV and distance. Horizontal follow with 0.15 s smoothing, max 2.5 m/s; vertical position fixed. |
| Depth ordering | Painter's order by layer: far backdrop (parallax 0.15) → mid (0.40) → near (0.80) → 3D characters/props on Z=0 (sorted by Z, all on plane) → 2D foreground (1.20, centre transparent) → world-space markers/VFX (sorting order 40–45) → screen-space UI. |
| Lighting consistency | Fixed top-left 45° key in all 2D assets; 3D scenes use a single directional key rot (−45° yaw, 45° pitch) at warm #FFE8C4 intensity 1.1, ambient cool teal #2C7A78 at 0.25, and a rim light; no per-world relighting except subtle colour temperature by chapter. |
| Shadow policy | 3D characters and hero props cast soft blob contact shadows (radius ≈ foot width, 35% ink, 0.12 m lift) and optional directional blob shadow; no real-time cascade shadows required on backdrops. Painted backdrops bake matching soft shadows under furniture at top-left light. |
| Mixed 2D/3D sorting | 3D layer sits between `near` and `foreground` sorting groups. Foreground cards use URP Renderer sorting order 30; 3D renderer sorting uses default depth buffer inside its pass. No foreground card overlaps the lower 40% walk band or any clue marker. |
| Rotation / viewpoints | Characters are modelled for side view and 3/4 front; they flip on X for left/right movement; no free camera. Hero props are modelled at side/three-quarter; static props never rotate. Portraits in UI are 2D painted 3/4 front. |
| Character scale and budgets | Elio 1.72 m / 28k tris LOD0; Maren 1.60 m / 30k; Wren 1.66 m / 26k; Nia 1.35 m / 22k; Mosskin 1.9 m long / 24k. LOD1 ≈ 50%, LOD2 ≈ 25%; 2048 texture sets; 46/48/44/38/34 bones. |
| Prop budgets | Easel 4.5k tris, pigment vial 900, Colour Lab bench 6k, anchor kit 1.2–3.5k each, frame kit 2k each, Keeper's door 3.8k; 1024–2048 texture atlases. |
| 2D backdrop resolution | 1920×1080 PNG with alpha, four layers per world, display 1:1 at 1080p; 4K displays use bilinear 2× scaling with painterly texture designed to tolerate it. Paintings 2048×1152 PNG (16:9), displayed at max 1500×844 on the easel. |
| Accessibility guard | Depth never carries meaning alone: bay state, anchor states and clues also use outlines, icons, patterns, labels and captions. Reduced motion stops parallax and camera push; 3D idle sway simplifies to static pose. |

**Source of character/prop 3D assets:** authored in DCC (Blender or equivalent) from the five `AST-CHAR-001..005` concept sheets and prop kit specs; these meshes are source-only rows `AST-MESH-001..011` in `asset-engine.md` and `data/asset-register.csv`. They are not generated as runtime meshes by image prompts. The generated prompts for characters produce model sheets and 2D dialogue portraits only.

## 3. 2.5D soft-depth look (2D UI and backdrops)

The hybrid 3D characters follow §2; **all 2D UI, icons, panels, buttons, clue cards, seals, VFX cards and painted backdrops** use this soft-depth system so that the 2D and 3D halves read as one physical storybook world.

| Rule | Required specification |
|---|---|
| Faux lighting | Fixed top-left light at 45°; every 2D object draws a lit `#FFF9EE` highlight along top-left edges and a shaded `#B9A68D` edge on bottom-right. Hue cards use `#FFF8EC` highlight and deepen the hue edge by one step. |
| Bevels and extrusion | Buttons, tabs, toggles and chips: 6 px bevel at 1080p. Panels/cards: 8 px. Popups: 10 px. Seals: 8 px raised rim. Icons: 3 px inner bevel. Bevel direction is always top-left lit, bottom-right shaded. |
| Layered depth | Every UI sprite is built from 3–4 layers: (1) soft olive-ink drop shadow; (2) body gradient; (3) top-left highlight / inner detail; (4) optional rim light on interactive controls. Paintings/backdrops are separate layers by depth, not bevel sprites. |
| Soft drop shadows | Elevation 0: none. Elevation 1 panels/cards: offset (0, −8 px), blur 12 px, 30% `#141A22`. Elevation 2 popups: (0, −14 px), blur 24 px, 40%. Elevation 3 toasts/dialogue: (0, −18 px), blur 28 px, 45%. Light comes from top-left, so the shadow falls down-right visually via the offset sign convention stated in `screens-and-ui.md`. No harsh flat outline as the only depth cue. |
| Gradients and gloss | 2–3 stop gentle vertical/diagonal gradients on every surface: surface raised `#FFF8EC` → surface `#F7EEDF` → parchment `#F3E7D3`; primary button amber `#E7B25A` → `#D99B3D` → `#C98C2F`. Specular highlight is a soft 20–35% `#FFF9EE` streak on the top-left bevel, never glossy plastic. Flat fills are limited to tiny particles and icons. |
| Ink and outline | 3 px `#1C2430` rounded outline on UI components at 1080p; 4 px on popups, seals and choice cards; 2 px inner contour inside bevels. Backdrop prop contours 2–4 px only on foreground/near layers. |
| Perspective cues | Buttons and cards carry a slight 3/4 top-face read: top face 8–12% taller than bottom face; pressable elements feel tilted 3–6° through asymmetric bevel; painting frames and seals use squash perspective. No true 3D projection is applied to UI. |
| Texture and material | Paper grain at 6–10% opacity on parchment; wood grain on frames; linen weave on cloth-like panels; brass rivets on corners; glass highlight on vial icons. |
| Parallax and atmosphere | Every world has **four layers**: far (parallax 0.15), mid (0.40), near (0.80), foreground (1.20, centre transparent, low-opacity where gameplay sits). Studio ENV-001..004; Ch1 ENV-005..008; Ch2 ENV-009..012; Ch3 ENV-013..016; Ch4 ENV-017..020. |
| Pressed / raised feel | Buttons are raised by their 6 px bevel; on press the body translates down exactly 6 px in 70 ms, the shadow shortens 6 px and the highlight dims; release springs back in 180 ms with 2 px overshoot. Tabs lift 4 px when selected. No button relies on a colour change alone. |
| UI depth stack | Elevation 0: world/canvas. Elevation 1: panels, cards, tabs, chips (bevel 8, shadow (0,−8,12,30%)). Elevation 2: popups, clue/hint/choice cards (bevel 10, shadow (0,−14,24,40%)). Elevation 3: toasts, dialogue card, pause (bevel 8–10, shadow (0,−18,28,45%)). No screen invents its own shadow values. |
| Consistency guard | Every image prompt in `asset-engine.md` repeats the top-left 45° light, bevel, outline, gradient, shadow and palette anchors. Asset acceptance checks include greyscale readability and 64 px readability. |
| Accessibility guard | Depth never reduces contrast: measured token pairs pass 4.5:1 text / 3:1 UI. Reduced motion removes button bounce, hover lift, parallax, particle drift, camera push and screen shake, replacing them with static outlines, colour/wash and text. No luminance flash exceeds 3 per second; no full-screen white flash. High contrast thickens outlines to 5 px and removes paper texture behind text. |

## 4. Asset contract

Every asset row in `data/asset-register.csv` records: `asset_id` (`AST-<AREA>-<NNN>` plus state/variant suffix in outputs), `name`, `category`, `purpose`, `dimension` (2D / 2.5D / 3D / mixed), `representation` (sprite / rendered_sprite / mesh / texture / ui / vfx / other), `format`, `size`, `pivot`, `import_settings`, `variants`, `licence`, `source`, `generation_prompt` (points to exact `asset-engine.md` output rows), `acceptance_check`, `mesh`, `rig`, `lod`, `collision`, `materials_or_textures`, `slicing_or_atlas`, `sorting_or_occlusion`, `status`.

- **3D additions:** `AST-MESH-001..005` record tri budgets, bone counts, LOD0/1/2 ratios, capsule/box colliders, texture sets and rig type; `AST-MESH-006..011` record static prop tri budgets, colliders and shared atlases. Each 3D asset's contract is in the asset register's source-only rows and in `asset-engine.md` §4.
- **2D additions:** paintings (2048×1152 opaque), backdrops (1920×1080 with alpha), UI sprites (9-slice borders in asset register), VFX sheets (cell grid in asset register), icons (128–256 px, shared atlases), store art (Steam dimension specs; verify current policy in `registers/policy-register.md` POL-001). Pivots: UI center; backdrops bottom-center; painting center; VFX cell center; characters at feet; props at base.
- **Acceptance checks:** every row has a concrete visual/technical check (dimensions, alpha, palette hex, symbol readable without colour, no text, no watermark, no off-style element, loop/settle, frame count). A failed check returns the asset to the artist; assets are never approved from generator output alone.

## 5. Asset inventory, budgets and pipeline standards

| Area | Base AST | Generated outputs | Source-only additions |
|---|---|---|---|
| Paintings (`AST-ART-001..028`) | 28 | 56 (damaged `-B` + restored `-R`) | None |
| Environments (`AST-ENV-001..032`) | 32 | 32 (5 worlds × 4 layers + 12 UP overlays) | None |
| Characters (`AST-CHAR-001..010`) | 10 | 10 (5 3D concept sheets + 5 dialogue portraits) | `AST-MESH-001..005` 3D meshes and 21 skeletal clips |
| Objects and tools (`AST-OBJ-001..027`) | 27 | 27 | None |
| UI (`AST-UI-001..037`) | 37 | 57 (5 buttons × 5 states = 25, 32 single-state) | 2 fonts (`AST-FONT-001/002`) |
| VFX (`AST-VFX-001..012`) | 12 | 12 flipbook sheets (8 feed `ANM-FX-001..008`) | 59 procedural runtime animations |
| Store (`AST-STORE-001..006`) | 6 | 6 | 6 real screenshots + 1 trailer capture (`AST-CAPTURE-001..007`, HOLD until build) |
| Props (3D) | — | — | `AST-MESH-006..011` |
| **Total** | **152** | **200 visual + 78 SFX variants + 15 music outputs = 293 prompts** | **100 source-only rows** |

- **Naming convention:** `AST-<AREA>-<NNN>` for base assets; outputs add `-B/-R`, `-default/-pressed/-disabled/-focused/-hover`, `-v1/-v2/-v3`, `-A/-B`. File names mirror IDs in lower snake case: `art_001_b.png`, `env_001_studio_far.png`, `ui_001_primary_button_default.png`, `sfx_gp_001_v1.wav`, `mus_001_a.ogg`.
- **Atlas plan:** UI and icons share 2048×2048 atlases in four pages (buttons/panels, icons+seals, objects/pigments, helpers), padding 4 px, no mipmaps, BC7; paintings and backdrops unatlased; VFX sheets unatlased; 3D textures per character set 2048.
- **Compression and memory targets:** PC/Steam Deck build; textures total ≤ 512 MB (paintings streamed per chapter ≤ 120 MB, backdrops ≤ 96 MB, UI atlases ≤ 48 MB, VFX ≤ 64 MB, character/prop textures ≤ 184 MB); build size target ≤ 4 GB (`ASM-021`); audio ≤ 96 MB working memory. Steam Deck texture limit 1280×800 output with memory budget ≤ 1.8 GB. Verify Steam size/format requirements in `POL-001`.
- **Source and import standard:** keep layered PSD/Krita/Blender sources in Git LFS; PNG sRGB for 2D; 9-slice borders recorded in asset register; compression BC7 (sRGB) for PC, ASTC 6x6 if a Deck/mobile variant is ever needed; no mipmaps on UI; filter Bilinear, no compression artifacts; color profile sRGB.
- **Placeholder policy:** prototype uses `TEMP-ASSET` greyboxes only, listed in `test-notes.md` §4; `TEMP-ASSET` IDs never enter `asset-register.csv` or `asset-engine.md`; a release build containing any `TEMP-ASSET` fails `TC-CONT-010` / release validation.
- **Production workflow:** (1) search existing assets and reuse/configure; (2) check licence and record in licence register; (3) generate/create a coherent family using `asset-engine.md` prompts; (4) validate silhouette, scale, perspective, palette and naming; (5) import and inspect in the actual 2.5D camera/scene, never from generator output alone; (6) for animations record frames, timing and loop flags; (7) review every asset against its acceptance check and log rejected work; (8) replace every placeholder before beta; (9) final art QA pass with the contrast/colourblind check.

## 6. Acceptance checklist

- [x] Art direction defines pillars, five adjectives, six word-pictures, palette mood, shape, material, lighting, scale, silhouette/camera relationship, world-by-world look, visible progression and content to avoid.
- [x] Hybrid 2.5D representation is defined per `references/dimension-and-camera-guide.md` (3D characters/props on a plane + 2D painted backdrops + 2D soft-depth UI).
- [x] Every asset has contract fields in `data/asset-register.csv` and an acceptance check.
- [x] 3D assets record mesh, rig, LOD and collision fields; 2D assets record pivot, slicing/atlas and import settings.
- [x] 2.5D soft-depth rules are specified with concrete values for 2D UI/backdrops, and every world has 3 parallax layers + 1 foreground layer.
- [x] Naming, atlas, compression, memory and import standards are specified.
- [x] Every asset was checked for reuse first (`reuse-register.csv`); no prior game assets exist for this title, so runtime assets are NEW.
- [x] Every `TEMP-ASSET` has a replacement plan and none ships in release.
- [x] Visual reward colours reference `reward-map.md` and are not redefined here.

**Compliance note:** This file implements `modules/art-and-asset-pipeline.md` at Standard depth for a hybrid 2.5D project. The 2.5D soft-depth look applies to 2D UI/backdrops; 3D materials use the separate 3D rules. All counts match `tools/build_generated.py` output (`asset-engine.md`: 293 generated prompts + 100 source-only rows, 0 missing). Store screenshots/trailer remain HOLD because no build exists.
