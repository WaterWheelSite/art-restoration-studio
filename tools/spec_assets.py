"""Asset inventory, visual prompts data and generated output rows."""
from spec_paintings import PAINTINGS, HUES, PIGMENTS, TONES, TOOLS, WEAVES, STUDIO_RESTORATIONS

STYLE = "tactile, luminous, painterly, handcrafted, wistful storybook"
STYLE_ANCHOR = (
    "Style anchor: tactile, luminous, painterly, handcrafted, wistful storybook; "
    "warm painted surfaces, soft rounded shapes, readable silhouettes, gentle paper grain, no photorealism. "
    "Palette anchor: deep ink #1C2430, parchment #F3E7D3, cream #F7EEDF, teal #2C7A78, amber #D99B3D, "
    "coral #C96A52, tide #2670A3, sun #E3A72F, rose #B63F5C, leaf #5E9B52, violet #7656A6, dusk #3A4668, hearth #8F603E."
)
UI_LOOK = (
    "2D UI soft-depth style (not a 3D render): fixed top-left 45-degree key light, lit #FFF9EE top-left edge highlight, "
    "shaded #B9A68D bottom-right edge, 6 px bevel, 3 px rounded ink #1C2430 outline, 2-3 stop gentle gradient, "
    "soft olive-ink drop shadow offset (0,-8 px, blur 12 px, 30% opacity), subtle paper grain, no baked text."
)
BACKDROP_LOOK = (
    "Painted 2D backdrop layer for a hybrid 2.5D side-view world: soft depth, visible painterly brush texture, "
    "top-left 45-degree light, low-contrast far layers and richer near layers, transparent edges where noted, no baked text. "
    "3D characters and foreground props will stand on the Z=0 play plane in front of this layer."
)
CHAR_LOOK = (
    "Stylized hand-painted 3D character concept sheet: warm storybook proportions, expressive face, "
    "physical materials with painterly wear, top-left 45-degree key light, cool teal rim light, readable silhouette, no baked text."
)
AVOID = (
    "text, lettering, gibberish glyphs, watermark, signature, logo, existing IP characters, photorealism, gore, weapons, "
    "horror imagery, gambling or urgency imagery, cropped subject, extra limbs, duplicate objects, off-palette neon, blur, JPEG artifacts"
)

def _hue_text(ids):
    by = {h["id"]: h for h in HUES}
    return ", ".join(f"{by[i]['name']} {by[i]['hex']}" for i in ids)


def _ast(aid, name, category, purpose, dimension, representation, fmt, size, pivot,
         import_settings, variants, area, desc, outputs, acceptance=None, attr=None):
    base = {
        "asset_id": aid, "name": name, "category": category, "purpose": purpose,
        "dimension": dimension, "representation": representation, "format": fmt,
        "size": size, "pivot": pivot, "import_settings": import_settings,
        "variants": variants, "licence": "Original work created for WaterWheelSite; project-owned",
        "source": "Generated art in this package (prompt in asset-engine.md)",
        "acceptance_check": acceptance or "Matches target dimensions, palette, silhouette and state; no text, watermark or off-style element.",
        "area": area, "desc": desc, "outputs": outputs,
    }
    if attr:
        base.update(attr)
    return base


ASSETS = []

# ---------------------------------------------------------------- paintings
for p in PAINTINGS:
    no = int(p["asset_id"].split("-")[-1])
    broken_out = (f"{p['asset_id']}-B", f"{p['title']} — damaged canvas",
                  f"Damaged oil painting on stretched canvas for the restoration easel, title '{p['title']}', "
                  f"scene: {p['broken_scene']}. Show believable flaking paint, fine cracks, dust-grey grime, "
                  f"muted grey-blue Colourless wash pulling colour out, while keeping silhouettes readable. "
                  f"Restored palette is reserved for the restored version. 16:9 canvas fills the frame with no visible room, frame or text. "
                  f"{STYLE_ANCHOR} Painted 2D game art, orthographic front view, 2048x1152 px opaque PNG, no baked lettering.")
    restored_out = (f"{p['asset_id']}-R", f"{p['title']} — restored canvas",
                    f"Fully restored oil painting on stretched canvas for the restoration easel, title '{p['title']}', "
                    f"scene: {p['restored_scene']}. Same composition and camera as the damaged version; "
                    f"dominant palette after restoration: {_hue_text(p['hues'])}. Rich, clean, luminous, "
                    f"visible brush strokes, gentle glints of living memory along edges, no frame and no room, no text. "
                    f"{STYLE_ANCHOR} Painted 2D game art, orthographic front view, 2048x1152 px opaque PNG, no baked lettering.")
    outputs = [
        {"suffix": "-B", "name": broken_out[1], "prompt": broken_out[2], "spec": "2048x1152 PNG, opaque, no pivot",
         "used_in": "SCR-RESTORE-01; SCR-PREVIEW-01; SCR-WALL-01", "state": "Damaged", "acceptance": f"All bays from the level spec are visibly damaged; restored hues muted to grey-blue; matches -R composition; no text."},
        {"suffix": "-R", "name": restored_out[1], "prompt": restored_out[2], "spec": "2048x1152 PNG, opaque, no pivot",
         "used_in": "SCR-RESTORE-01; SCR-WALL-01; SCR-COMPLETE-01; SCR-JOURNAL-01", "state": "Restored", "acceptance": f"Same layout as -B; scene matches '{p['summary']}'; hue colours match spec; readable at 960x540; no text."},
    ]
    ASSETS.append(_ast(p["asset_id"], p["title"], "painting", f"Core canvas for {p['id']} ({p['summary']})",
                       "2D", "sprite", "PNG", "2048x1152 px", "center", "sRGB, Max Size 2048, BC7/High Quality, no mipmaps, no atlas",
                       ["damaged (-B)", "restored (-R)"], "ART", f"Painting for {p['id']}: {p['title']}", outputs))

# ---------------------------------------------------------------- environments
studio_layers = [
    ("AST-ENV-001", "Studio — far wall & bay window", "far", 0.15,
     "Studio back wall with a tall bay window, faded wallpaper pattern, high shelf outlines, soft morning sky beyond, pale plaster and muted teal wallpaper; low contrast so 3D characters read clearly.",
     "Dusk #3A4668, Tide #2670A3, cream #F7EEDF, hearth #8F603E"),
    ("AST-ENV-002", "Studio — easels & shelves", "mid", 0.40,
     "Middle depth of Vell Atelier: two wooden easels, a tall pigment shelf, drying rack silhouette, Colour Lab bench, portrait frames turned toward the wall, warm wood and glass bottles.",
     "Hearth #8F603E, Sun #E3A72F, Tide #2670A3, Rose #B63F5C"),
    ("AST-ENV-003", "Studio — oak floor & worktable", "near", 0.80,
     "Near depth of Vell Atelier: worn oak floorboards, oval woven rug, low worktable with brush jar and palette, a single stool, dust and folded cloth; strong grounding shadows for 3D props.",
     "Hearth #8F603E, Umber #7A5236, Rose #B63F5C, Leaf #5E9B52"),
    ("AST-ENV-004", "Studio — hanging lamp & ivy", "foreground", 1.20,
     "Foreground studio layer: hanging brass lamp, trailing ivy from the top corners, drifting dust motes and a soft directional sunbeam; kept low-opacity at centre so gameplay stays readable.",
     "Leaf #5E9B52, Sun #E3A72F, Amber #D99B3D, Dusk #3A4668"),
]
world_layers = {
    "Harbor Quay (Chapter 1 memory world)": [
        ("AST-ENV-005", "Harbor Quay — far sky & sea", "far", 0.15,
         "Dawn sky over a calm coastal sea, distant sea stacks, a pale sun low on the horizon, small painted clouds; vast and quiet, low contrast.", "Tide #2670A3, Sun #E3A72F, Dusk #3A4668"),
        ("AST-ENV-006", "Harbor Quay — village & lighthouse", "mid", 0.40,
         "Forgotten coastal village on stilts with drying nets, crooked chimneys, a small lighthouse on the left cliff, painted boats and hanging laundry; warm lived-in detail.", "Hearth #8F603E, Tide #2670A3, Rose #B63F5C, Sun #E3A72F"),
        ("AST-ENV-007", "Harbor Quay — stone dock", "near", 0.80,
         "Near stone quay with mooring posts, a wooden skiff, wet steps, coiled rope and a brass bell post; clear walkable band at lower third for 3D Elio.", "Hearth #8F603E, Sun #E3A72F, Umber #7A5236"),
        ("AST-ENV-008", "Harbor Quay — rope & spray", "foreground", 1.20,
         "Foreground harbor details: taut rope, sea-grass tufts, two gulls, faint salt spray and a rigging line at top edge; transparent centre, no obstruction.", "Dusk #3A4668, Tide #2670A3, cream #F7EEDF"),
    ],
    "Glasshouse Garden (Chapter 2 memory world)": [
        ("AST-ENV-009", "Glasshouse — far glass roof & sky", "far", 0.15,
         "High glasshouse roof with iron ribs, bright noon sky and soft clouds, sun glow refracting through panes.", "Leaf #5E9B52, Sun #E3A72F, Tide #2670A3"),
        ("AST-ENV-010", "Glasshouse — lemon terraces", "mid", 0.40,
         "Terraced planters, lemon trees, iron shelves, tall windows, watering cans and hanging pots; generous greens and warm yellow fruit.", "Leaf #5E9B52, Sun #E3A72F, Hearth #8F603E"),
        ("AST-ENV-011", "Glasshouse — tiled path & bench", "near", 0.80,
         "Near tiled path, weathered wooden bench, height marks carved on a lemon-tree trunk, watering can and scattered lemons; clear lower walk band.", "Hearth #8F603E, Rose #B63F5C, Tide #2670A3, Leaf #5E9B52"),
        ("AST-ENV-012", "Glasshouse — vines & pollen", "foreground", 1.20,
         "Foreground hanging vines, lemon branches, drifting golden pollen and glass reflections at corners; transparent centre.", "Leaf #5E9B52, Sun #E3A72F, cream #F7EEDF"),
    ],
    "Keeper's Studio Memory (Chapter 3 memory world)": [
        ("AST-ENV-013", "Keeper's Studio — far wall & sketches", "far", 0.15,
         "Sunlit studio back wall covered with pinned pencil sketches of doors, birds and hands, warm window light, shelves of jars and rolled canvases.", "Hearth #8F603E, Sun #E3A72F, Violet #7656A6"),
        ("AST-ENV-014", "Keeper's Studio — workbench & cabinet", "mid", 0.40,
         "Long workbench with paint jars, folding easel, open Keeper's cabinet, hanging aprons and stacked frames; workshop lived-in warmth.", "Hearth #8F603E, Rose #B63F5C, Tide #2670A3"),
        ("AST-ENV-015", "Keeper's Studio — floor & open door", "near", 0.80,
         "Near worn floorboards, round stool, thread-spool rug, and an open door frame at right with pale light; clear walkable band for 3D characters.", "Hearth #8F603E, Dusk #3A4668, Violet #7656A6"),
        ("AST-ENV-016", "Keeper's Studio — brushes & paper", "foreground", 1.20,
         "Foreground hanging brushes, fluttering pinned paper sheets, dust motes and a sprig of ivy; transparent centre.", "Leaf #5E9B52, Sun #E3A72F, cream #F7EEDF"),
    ],
    "Last Kitchen by the Sea (Chapter 4 memory world)": [
        ("AST-ENV-017", "Last Kitchen — far twilight sea", "far", 0.15,
         "Twilight sky and sea seen through a wide kitchen window, last sun band on the horizon, soft stars, gentle and wistful not threatening.", "Dusk #3A4668, Tide #2670A3, Sun #E3A72F"),
        ("AST-ENV-018", "Last Kitchen — table & painted door", "mid", 0.40,
         "Warm kitchen with a table set for two, shelves of cups, a small stove, and at the back a painted door with a faint luminous seam; inviting and quiet.", "Hearth #8F603E, Rose #B63F5C, Violet #7656A6, Sun #E3A72F"),
        ("AST-ENV-019", "Last Kitchen — chairs & threshold", "near", 0.80,
         "Near table edge, two mismatched chairs, a child's stool, two teacups, a folded apron and the threshold of the painted door; clear walk band for Elio.", "Hearth #8F603E, Sun #E3A72F, Leaf #5E9B52"),
        ("AST-ENV-020", "Last Kitchen — curtain & steam", "foreground", 1.20,
         "Foreground curtain edge, curling steam from a kettle, floating dust and a small mitten on the sill; transparent centre, gentle.", "Rose #B63F5C, Tide #2670A3, cream #F7EEDF"),
    ],
}
for layer in studio_layers:
    aid, name, kind, par, d, pal = layer
    prompt = (f"{d} Layer role: {kind} parallax layer for the Vell Atelier hub used behind 3D characters on the Z=0 plane. "
              f"Palette: {pal}. {BACKDROP_LOOK} 1920x1080 px PNG with alpha, full-bleed 16:9, no text, no baked UI.")
    ASSETS.append(_ast(aid, name, "environment", "Studio hub parallax layer", "2.5D", "sprite", "PNG", "1920x1080 px",
                       "bottom-center", "sRGB, Max Size 2048, ASTC 6x6/BC7, no mipmaps, no atlas", [kind], "ENV",
                       f"{name} (Studio, {kind})",
                       [{"suffix": "", "name": name, "prompt": prompt, "spec": "1920x1080 PNG with alpha, parallax " + str(par),
                         "used_in": "SCR-STUDIO-01; SCR-WALL-01", "state": kind,
                         "acceptance": f"Transparent upper/side safe areas as specified; {kind} depth readable; no text; {par} parallax metadata recorded."}],
                       attr={"parallax": par, "layer": kind}))
for world, layers in world_layers.items():
    for layer in layers:
        aid, name, kind, par, d, pal = layer
        prompt = (f"{d} Layer role: {kind} parallax layer for the {world}. "
                  f"A side-view memory diorama set behind 3D Elio on the Z=0 plane. Palette: {pal}. "
                  f"{BACKDROP_LOOK} Foreground layers keep the centre 60% transparent. 1920x1080 px PNG with alpha, 16:9, no text, no baked UI.")
        ASSETS.append(_ast(aid, name, "environment", f"Memory-world parallax layer for {world}", "2.5D", "sprite", "PNG",
                           "1920x1080 px", "bottom-center", "sRGB, Max Size 2048, ASTC 6x6/BC7, no mipmaps, no atlas", [kind], "ENV",
                           f"{name} ({kind})",
                           [{"suffix": "", "name": name, "prompt": prompt, "spec": "1920x1080 PNG with alpha, parallax " + str(par),
                             "used_in": "SCR-WORLD-01; SCR-ANCHOR-01", "state": kind,
                             "acceptance": f"{kind} layer reads at the stated depth; walk band is unobstructed; no text; {par} parallax metadata recorded."}],
                           attr={"parallax": par, "layer": kind, "world": world}))
for i, up in enumerate(STUDIO_RESTORATIONS, start=21):
    aid = f"AST-ENV-{i:03d}"
    prompt = (f"Transparent studio restoration overlay prop for the Vell Atelier hub, upgrade {up['id']} '{up['name']}': "
              f"{up['effect']} Show the restored furniture or zone only, isolated with clean transparent edges, designed to sit on the matching "
              f"Studio mid/near layer and visibly brighten the room. {STYLE_ANCHOR} {BACKDROP_LOOK} 1024x1024 px PNG with alpha, three-quarter side view matching a 2.5D side-scroller, no text.")
    ASSETS.append(_ast(aid, up["name"], "environment_overlay", f"Visible studio restoration for {up['id']}", "2.5D", "sprite", "PNG",
                       "1024x1024 px", "bottom-center", "sRGB, Max Size 1024, BC7, no mipmaps", ["restored"], "ENV",
                       f"{up['name']} overlay",
                       [{"suffix": "", "name": up["name"], "prompt": prompt, "spec": "1024x1024 PNG with alpha",
                         "used_in": "SCR-STUDIO-01", "state": "Restored overlay",
                         "acceptance": f"Visibly communicates '{up['effect']}'; alpha edges clean; palette matches Studio layers; no text."}],
                       attr={"upgrade_id": up["id"]}))

# ---------------------------------------------------------------- characters (concept sheet + portrait)
CHARACTERS = [
    ("CH-01", "Elio Vell", "Elio", "19-year-old apprentice artist, lean build, tousled chestnut hair, warm brown eyes, cream rolled-sleeve shirt, indigo paint-flecked apron, brown trousers, a pencil behind one ear; kind, curious, slightly uncertain posture; height 1.72 m.",
     "Hearth #8F603E, Tide #2670A3, Sun #E3A72F, cream #F7EEDF"),
    ("CH-02", "Maren Vell", "Maren", "Maren Vell, Elio's grandmother in her seventies, silver braid over one shoulder, gentle tired eyes, ochre cardigan under a deep violet shawl, paint-stained fingers, warm steady posture; height 1.60 m.",
     "Hearth #8F603E, Violet #7656A6, Sun #E3A72F, cream #F7EEDF"),
    ("CH-03", "Wren", "Wren", "Wren, Maren's former apprentice in their mid-twenties, cropped dark hair, guarded eyes, grey apron whose edges fade into unpainted canvas, holding one dry brush, lean wary posture; height 1.66 m.",
     "Dusk #3A4668, Leaf #5E9B52, Rose #B63F5C, cream #F7EEDF"),
    ("CH-04", "Nia", "Nia", "Nia, a ten-year-old memory-world girl from the harbor, dark braided hair, bright yellow raincoat, small brass bell at the collar, mud-flecked boots, brave open expression; height 1.35 m.",
     "Sun #E3A72F, Tide #2670A3, Rose #B63F5C, cream #F7EEDF"),
    ("CH-05", "Mosskin", "Mosskin", "Mosskin, a gentle forest guardian with a round body of warm bark and soft fern fur, short moss antlers dotted with tiny white flowers, large kind lantern-like eyes, stubby paws and a leafy tail; long 1.9 m, shoulder height 1.1 m.",
     "Leaf #5E9B52, Hearth #8F603E, Sun #E3A72F, cream #F7EEDF"),
]
for idx, (cid, name, short, desc, pal) in enumerate(CHARACTERS, start=1):
    aid = f"AST-CHAR-{idx:03d}"
    prompt = (f"3D character model concept sheet for {name}: {desc} Show four full-body orthographic views in one row: front, three-quarter, side and back, "
              f"plus three small detail callouts for face, hands or signature prop. Clean parchment background #F3E7D3, consistent proportions across views. Palette: {pal}. "
              f"{CHAR_LOOK} 2048x2048 px opaque PNG, no labels or text.")
    ASSETS.append(_ast(aid, name, "character_concept", f"3D model reference sheet for {name} ({cid})", "3D", "rendered_sprite", "PNG",
                       "2048x2048 px", "center", "sRGB, Max Size 2048, BC7, no mipmaps, reference only", ["concept sheet"], "CHAR",
                       f"{name} 3D concept sheet",
                       [{"suffix": "", "name": f"{name} — 3D model concept sheet", "prompt": prompt, "spec": "2048x2048 PNG, opaque parchment background",
                         "used_in": "3D modelling reference (AST-MESH-%03d)" % idx + "; SCR-JOURNAL-01", "state": "Reference",
                         "acceptance": f"Four views show the same {name}; signature prop and palette match; silhouette readable at 256 px; no text."}],
                       attr={"character_id": cid, "mesh_id": f"AST-MESH-{idx:03d}"}))
for idx, (cid, name, short, desc, pal) in enumerate(CHARACTERS, start=6):
    aid = f"AST-CHAR-{idx:03d}"
    prompt = (f"Painted dialogue portrait bust of {name}: {desc} Three-quarter view, shoulders up, soft rectangular parchment vignette behind the head, "
              f"warm expressive eyes, clean readable shape at 128 px. Palette: {pal}. {STYLE_ANCHOR} {UI_LOOK} 512x512 px PNG with alpha, no text, no frame.")
    ASSETS.append(_ast(aid, name, "character_portrait", f"Dialogue portrait for {name}", "2D", "ui", "PNG", "512x512 px", "center",
                       "sRGB, Max Size 512, BC7, no mipmaps, no atlas", ["neutral"], "CHAR", f"{name} dialogue portrait",
                       [{"suffix": "", "name": f"{name} — dialogue portrait", "prompt": prompt, "spec": "512x512 PNG with alpha",
                         "used_in": "SCR-STORY-01; SCR-COMPLETE-01; SCR-CHOICE-01; SCR-JOURNAL-01", "state": "Neutral",
                         "acceptance": f"Recognisable as {name} and consistent with concept sheet; transparent corners; readable at 128 px; no text."}],
                       attr={"character_id": cid}))

# ---------------------------------------------------------------- objects
def _obj(aid, name, desc, size, prompt_core, used, acceptance=None, category="gameplay_object"):
    prompt = f"{prompt_core} {STYLE_ANCHOR} {UI_LOOK} {size} px PNG with alpha, centered, no text."
    ASSETS.append(_ast(aid, name, category, used, "2D", "ui", "PNG", f"{size}x{size} px", "center",
                       "sRGB, Max Size 512, BC7, no mipmaps, shared OBJ atlas 2048x2048", ["default"], "OBJ", desc,
                       [{"suffix": "", "name": name, "prompt": prompt, "spec": f"{size}x{size} PNG with alpha",
                         "used_in": used, "state": "Default",
                         "acceptance": acceptance or "Symbol and silhouette distinguish it without colour; palette matches; clean alpha edges; readable at 64 px; no text."}],
                       attr={"symbol": desc}))

for i, p in enumerate(PIGMENTS, start=1):
    _obj(f"AST-OBJ-{i:03d}", f"Pigment vial — {p['name']}",
         f"Base pigment vial for the Colour Laboratory: {p['desc']}, liquid {p['name']} {p['hex']}, cork stopper, glass highlight, "
         f"plus a small embossed {p['symbol']} glyph on the label area",
         256,
         f"Gameplay icon of a single {p['name']} pigment vial: {p['desc']}, visible {p['hex']} liquid, cork stopper, crisp glass highlight, "
         f"hand-painted label plaque bearing the embossed shape '{p['symbol']}' (shape only, no letters). Background transparent.",
         "SCR-MIX-01; SCR-RESTORE-01; SCR-HINT-01; SCR-TUTORIAL (embedded in SCR-RESTORE-01)",
         f"{p['name']} vial matches {p['hex']}; its '{p['symbol']}' glyph is visible without colour; readable at 64 px; no letters.")
for i, h in enumerate(HUES, start=7):
    _obj(f"AST-OBJ-{i:03d}", f"Memory hue card — {h['name']}",
         f"Restoration swatch card for {h['name']}: painted daub in {h['hex']} with light edge {h['light']} and deep edge {h['deep']}, "
         f"raised icon '{h['icon']}' and a border pattern of {h['pattern']}",
         256,
         f"Memory hue swatch card for {h['name']}: thick painterly daub of {h['hex']} with highlight {h['light']} and deep edge {h['deep']}, "
         f"raised symbol of a {h['icon']}, and a border repeating the pattern '{h['pattern']}' so the hue is identifiable without colour. "
         "Slightly raised card with soft shadow. Transparent background, no letters or digits.",
         "SCR-MIX-01; SCR-CLUE-01; SCR-RESTORE-01; SCR-COMPLETE-01",
         f"Card uses {h['hex']}, {h['icon']} symbol and {h['pattern']} pattern; identifiable in greyscale; no text.")
for i, t in enumerate(TONES, start=14):
    _obj(f"AST-OBJ-{i:03d}", f"Tone badge — {t['name']}",
         f"Small tone badge for {t['name']}: icon is a {t['icon']}, ring badge in parchment and ink",
         128,
         f"Small raised tone badge for the tone '{t['name']}': icon of a {t['icon']} on a cream parchment disc with amber rim and ink outline, "
         "clear shape readable without colour. Transparent background, no text.",
         "SCR-MIX-01; SCR-CLUE-01; SCR-RESTORE-01",
         f"{t['icon']} icon is readable at 32 px; distinct from the other two tone badges in greyscale; no text.")
for i, t in enumerate(TOOLS, start=17):
    _obj(f"AST-OBJ-{i:03d}", f"Tool icon — {t['name']}",
         f"Restoration tool icon: {t['name']} — {t['use']}",
         256,
         f"Gameplay icon of the restoration tool '{t['name']}': {t['use']}. Show the tool alone at a friendly three-quarter angle in warm brass, "
         "wood and bristle materials with a soft rim highlight, no hand, no background scene.",
         "SCR-RESTORE-01; SCR-PREVIEW-01; SCR-HINT-01; SCR-JOURNAL-01",
         f"Tool is instantly distinguishable at 64 px; brass/wood palette; no text.")
weave_desc = [
    ("AST-OBJ-022", "Weave patch — Linen", "plain over-under grid weave", "square grid icon"),
    ("AST-OBJ-023", "Weave patch — Cross", "diagonal cross-hatch weave", "X lattice icon"),
    ("AST-OBJ-024", "Weave patch — Herringbone", "zigzag V-row herringbone weave", "chevron rows icon"),
    ("AST-OBJ-025", "Linen thread spool", "spool of cream linen thread with a loose brass-threaded end", "spool icon"),
]
for aid, name, desc, icon in weave_desc:
    _obj(aid, name, f"Canvas mend asset: {desc}; raised {icon}", 128,
         f"Gameplay icon of {name}: {desc}, cream linen #F3E7D3 with ochre stitching, raised {icon} so the weave is identifiable without colour. "
         "Transparent background, no text.",
         "SCR-RESTORE-01; SCR-ANCHOR-01",
         f"Weave pattern is distinguishable in greyscale; no text; readable at 48 px.")
_obj("AST-OBJ-026", "Keeper's Loupe cursor", "small brass-rimmed magnifying loupe cursor with a soft highlight", 128,
     "Mouse cursor icon: small brass-rimmed magnifying loupe angled 45 degrees, clean transparent centre, tiny warm glint, readable over both parchment and dark paint.",
     "SCR-RESTORE-01; SCR-WORLD-01", "Hotspot centre is obvious; visible on light and dark backgrounds; no text.")
_obj("AST-OBJ-027", "Round brush cursor", "soft round brush cursor with a small paint-tip glow", 128,
     "Mouse cursor icon: soft round paintbrush tip at a 45-degree angle with a small warm pigment glow at the ferrule, clear hotspot at brush tip, readable over painting.",
     "SCR-RESTORE-01; SCR-ANCHOR-01", "Brush-tip hotspot is obvious; visible on light and dark backgrounds; no text.")

# ---------------------------------------------------------------- UI
ui_buttons = [
    ("AST-UI-001", "Primary button", "512x144 px", "48 px 9-slice", "Raised amber-and-teal parchment button for Play, Continue, Restore and other primary actions; cream label area left empty for runtime text."),
    ("AST-UI-002", "Secondary button", "512x128 px", "44 px 9-slice", "Quieter cream parchment button with teal edge for Back, Journal and secondary actions; label area empty."),
    ("AST-UI-003", "Icon button", "144x144 px", "40 px 9-slice", "Square raised parchment button with teal inner disc for icons such as settings, hint and pause; empty center for a 64 px icon."),
    ("AST-UI-004", "Tab", "440x128 px", "40 px 9-slice", "Chapter/Journal tab in warm paper with a brass top edge; selected state glows amber; label area empty."),
    ("AST-UI-005", "Toggle", "192x96 px", "48 px 9-slice", "Pill toggle with brass knob and teal track when on, cream track when off; both states rely on knob position and a check/cross glyph, not colour alone."),
]
for aid, name, size, border, desc in ui_buttons:
    aid_num = int(aid.split("-")[-1])
    outputs = []
    for state in ["default", "pressed", "disabled", "focused", "hover"]:
        if state == "default":
            state_desc = "default raised state, full highlight and shadow"
        elif state == "pressed":
            state_desc = "pressed state, body shifted down by the 6 px bevel, shadow shortened, highlight dimmed"
        elif state == "disabled":
            state_desc = "disabled state, desaturated parchment, no shadow lift, 60% contrast kept readable, no colour-only meaning"
        elif state == "focused":
            state_desc = "focused state, same body as default plus a 4 px #2F7FD1 focus ring outside the ink outline, visible on all backgrounds"
        else:
            state_desc = "hover state, body lifted 2 px, warm #FFF9EE edge highlight stronger, shadow slightly longer"
        prompt = (f"UI component sprite for {name} in Vell Atelier: {desc} State: {state_desc}. "
                  f"{UI_LOOK} Target {size}, {border} border for 9-slice, transparent PNG, no text or icon in the label area.")
        outputs.append({"suffix": f"-{state}", "name": f"{name} — {state}", "prompt": prompt, "spec": f"{size} PNG with alpha, {border}",
                        "used_in": "all screens (button systems in screens-and-ui.md)", "state": state,
                        "acceptance": f"{state} state visually distinct from default; 9-slice border clean; focus ring visible; no text."})
    ASSETS.append(_ast(aid, name, "ui_button", "System UI button component", "2D", "ui", "PNG", size, "center",
                       "sRGB, Max Size 512, BC7, no mipmaps, 9-slice", ["default", "pressed", "disabled", "focused", "hover"], "UI", desc,
                       outputs, attr={"nine_slice": border}))

ui_singles = [
    ("AST-UI-006", "Paper panel", "1024x1024 px", "48 px 9-slice", "Large cream parchment panel with teal inset border, brass corner rivets and soft shadow for menus, settings and journal pages."),
    ("AST-UI-007", "Popup frame", "1024x1024 px", "56 px 9-slice", "Elevated popup frame in cream parchment with a deep ink outline, amber top lip, double shadow for hint, clue, confirm and pause overlays."),
    ("AST-UI-008", "Toast bar", "1024x160 px", "48 px 9-slice", "Narrow parchment toast bar with teal left ribbon and soft shadow for non-blocking messages."),
    ("AST-UI-009", "Painting frame", "1024x1024 px", "96 px 9-slice", "Ornate but friendly wooden gallery frame for painting previews and Studio Wall nodes, brass corners, transparent center."),
    ("AST-UI-010", "Clue card", "768x512 px", "40 px 9-slice", "Memory Echo clue card: cream paper with a torn top edge, brass loupe seal at upper-left, empty central area for icon and runtime text."),
    ("AST-UI-011", "Hint card", "768x512 px", "40 px 9-slice", "Hint card with a teal ribbon at the top and three small empty tier sockets; soft shadow."),
    ("AST-UI-012", "Journal page", "1024x1024 px", "48 px 9-slice", "Stitched parchment journal page with a faint painted border of leaves, brushes and thread; empty centre for runtime layout."),
    ("AST-UI-013", "Choice card", "1024x768 px", "56 px 9-slice", "Large final-choice card: cream parchment with a faint door-and-thread motif, brass border and empty area for title and body; serious but warm."),
]
for aid, name, size, border, desc in ui_singles:
    prompt = (f"UI panel sprite for Vell Atelier: {desc} {UI_LOOK} Target {size}, {border} border for 9-slice, transparent PNG, no text, no icons baked in.")
    ASSETS.append(_ast(aid, name, "ui_panel", "System UI panel/container", "2D", "ui", "PNG", size, "center",
                       "sRGB, Max Size 1024, BC7, no mipmaps, 9-slice", ["default"], "UI", desc,
                       [{"suffix": "-default", "name": f"{name} — default", "prompt": prompt, "spec": f"{size} PNG with alpha, {border}",
                         "used_in": "all screens using this container (screens-and-ui.md)", "state": "Default",
                         "acceptance": "9-slice border clean at 2x and 0.5x; raised parchment depth; no text; contrast-safe under 4.5:1 body text."}],
                       attr={"nine_slice": border}))

ui_icons = [
    ("AST-UI-014", "Icon — Play", "triangle play marker with rounded corners and brass rim"),
    ("AST-UI-015", "Icon — Back", "curved left-pointing arrow with a small cut-paper tail"),
    ("AST-UI-016", "Icon — Hint", "small lantern with a question-mark-free glowing flame and three rays (no letters)"),
    ("AST-UI-017", "Icon — Journal", "open stitched sketchbook with a ribbon bookmark"),
    ("AST-UI-018", "Icon — Settings", "brass gear with a painter's palette center"),
    ("AST-UI-019", "Icon — Pause", "two rounded brush-handle bars"),
    ("AST-UI-020", "Icon — Sound", "speaker with two sound waves"),
    ("AST-UI-021", "Icon — Reduced motion", "still leaf inside a calm ring"),
    ("AST-UI-022", "Icon — Contrast", "half-dark, half-light painted circle"),
    ("AST-UI-023", "Icon — Text size", "two stacked letter-like blocks of different heights (glyph shapes only, not words)"),
]
for aid, name, desc in ui_icons:
    _obj(aid, name, desc, 128,
         f"UI system icon: {desc}. Single-weight rounded ink #1C2430 line with cream inner highlight and small warm accent, readable at 32 px on parchment and dark surfaces, centered on transparent background.",
         "all screens using icons (screens-and-ui.md)",
         "Icon is recognisable at 32 px without colour; consistent 6 px ink stroke; no letters, no text.", category="ui_icon")

brand = [
    ("AST-004", "Game logo lockup", "logo", "Text logo: the words 'ART RESTORATION STUDIO' in a warm painted serif lockup above the smaller subtitle 'THE PAINTINGS THAT REMEMBER', wrapped around a small golden door-frame-and-brush emblem. Only this asset may contain lettering.", "1024x512 px PNG with alpha"),
    ("AST-UI-025", "Splash screen", "splash", "Splash illustration: Vell Atelier at dawn seen through its front window, an easel with a softly glowing canvas, a brass key on the sill, drifting dust motes; the logo lockup area left clear in the lower third. No baked text.", "1920x1080 px PNG opaque"),
    ("AST-UI-026", "App icon", "app_icon", "Square app icon: a small ornate gilded frame containing a vivid painted wave, sun and door, one brush resting diagonally, deep ink background, rounded-square composition with safe margins. No text.", "1024x1024 px PNG opaque"),
    ("AST-UI-027", "Chapter ribbon", "chapter_ribbon", "Curled cream-and-teal ribbon banner with brass end caps and an empty centre area for runtime chapter titles. No text.", "1024x160 px PNG with alpha"),
]
# fix first brand id to a consistent AST-UI-024
brand[0] = ("AST-UI-024",) + brand[0][1:]
for aid, name, catname, desc, size in brand:
    prompt = (f"Brand asset for Art Restoration Studio — The Paintings That Remember: {desc} {STYLE_ANCHOR} {UI_LOOK} "
              f"Target {size}, transparent background unless opaque stated, no watermark or signature.")
    ASSETS.append(_ast(aid, name, "ui_brand", "Brand and launch visual", "2D", "ui", "PNG", size, "center",
                       "sRGB, compression per screens-and-ui.md, no mipmaps" if "alpha" in size else "sRGB, Max Size 2048, BC7",
                       ["default"], "UI", desc,
                       [{"suffix": "", "name": name, "prompt": prompt, "spec": size, "used_in": "SCR-SPLASH-01; SCR-MENU-01; SCR-CREDITS-01",
                         "state": "Default", "acceptance": "Composition and palette match the art direction; safe margins respected; lettering appears only in the explicitly allowed logo lockup."}],
                       attr={"allow_text": "yes — logo only" if "logo" in name.lower() else "no"}))

seals = [
    ("AST-UI-028", "Restored seal", "round wax-style brass seal with an open door-and-brush emblem, marking a completed painting"),
    ("AST-UI-029", "Attuned seal", "round teal-and-silver seal with a thread-and-eye emblem, marking every optional Echo found in a painting"),
    ("AST-UI-030", "Unaided seal", "round coral-and-gold seal with a brush-and-star emblem, marking a painting completed without hints"),
]
for aid, name, desc in seals:
    _obj(aid, name, desc, 256,
         f"Reward seal badge: {desc}. Thick wax-and-enamel medal with raised rim, inner emblem readable without colour, soft top-left highlight and drop shadow.",
         "SCR-COMPLETE-01; SCR-WALL-01; SCR-JOURNAL-01",
         "Emblem and label shape distinguish the seal in greyscale; readable at 64 px; no text.", category="ui_seal")
helpers = [
    ("AST-UI-031", "Progress bar fill", "512x64 px", "24 px 9-slice", "Rounded teal-to-amber progress fill bar with paper grain and soft top highlight; empty track is runtime colored parchment."),
    ("AST-UI-032", "Pigment well", "256x256 px", "40 px 9-slice", "Round ceramic mixing well with cream interior, ink rim and a small brass spout; empty center for mixed colour."),
    ("AST-UI-033", "Swatch slot", "256x256 px", "32 px 9-slice", "Empty recessed swatch slot with parchment rim and soft inner shadow for a target hue card."),
    ("AST-UI-034", "Anchor marker", "256x256 px", "64 px 9-slice", "Floating memory-anchor marker: small brass lantern inside a teal ring with tiny leaf wings, readable in-world above a 3D prop."),
    ("AST-UI-035", "Rift arrow", "256x256 px", "center", "Painted grey-and-amber directional arrow in a rounded brushstroke style, pointing right, with a small chain link at its tail."),
    ("AST-UI-036", "Tutorial hand", "256x256 px", "center", "Friendly soft hand-shaped pointer in cream #F7EEDF with a thin teal cuff, index finger extended down-right; no text."),
    ("AST-UI-037", "Tutorial arrow", "256x256 px", "center", "Curved stitched-thread tutorial arrow in amber #D99B3D with rounded ink outline, pointing down-left; no text."),
]
for aid, name, size, border, desc in helpers:
    prompt = (f"UI helper sprite for Vell Atelier: {desc} {UI_LOOK} Target {size}, {border} border/slicing where applicable, transparent PNG, no text.")
    ASSETS.append(_ast(aid, name, "ui_helper", "Gameplay HUD and tutorial helper", "2D", "ui", "PNG", size, "center",
                       "sRGB, Max Size 512, BC7, no mipmaps, 9-slice where stated", ["default"], "UI", desc,
                       [{"suffix": "", "name": name, "prompt": prompt, "spec": f"{size} PNG with alpha, {border}",
                         "used_in": "SCR-RESTORE-01; SCR-MIX-01; SCR-WORLD-01; SCR-ANCHOR-01; SCR-TUTORIAL (embedded)",
                         "state": "Default", "acceptance": "Readable on light and dark backgrounds; clear silhouette; no text; slicing clean."}],
                       attr={"nine_slice": border}))

# ---------------------------------------------------------------- VFX
vfx = [
    ("AST-VFX-001", "Dust-sweep flipbook", 8, "soft warm dust curls and tiny linen fibres lifting from a cleaned bay, ending in a clean transparent frame", "ANM-GP-001; ANM-FX-001; DM-001"),
    ("AST-VFX-002", "Mend-glow flipbook", 8, "golden linen threads pulling taut and locking into a neat cross-stitch with a soft glow pulse", "ANM-GP-002; ANM-FX-002; DM-002"),
    ("AST-VFX-003", "Scrape-flecks flipbook", 6, "small flakes of grey overpaint curling away and dissolving into warm gold sparkles", "ANM-GP-004; ANM-GP-005; ANM-FX-003; DM-003"),
    ("AST-VFX-004", "Pigment-drop ripple flipbook", 6, "a drop of saturated pigment landing in a clear well and spreading into a soft colour bloom", "ANM-GP-007; ANM-FX-004; DM-004"),
    ("AST-VFX-005", "Mix-swirl flipbook", 8, "two coloured ribbons spiralling in a ceramic well and settling into one glowing hue with a spiral highlight", "ANM-GP-007; ANM-FX-005; DM-005"),
    ("AST-VFX-006", "Paint-bloom flipbook", 8, "a round brush stroke spreading across a bay in clean colour with soft brush texture and a bright edge glint", "ANM-GP-009; ANM-FX-006; DM-007"),
    ("AST-VFX-007", "Bay-restore burst flipbook", 8, "a ring of painted petals, sparks and tiny brushstroke confetti bursting outward from a restored bay, strongest colours at mid-frames", "ANM-GP-010; ANM-FX-007; DM-008; ER-04"),
    ("AST-VFX-008", "Memory-thread ribbon flipbook", 8, "a glowing thread of seven memory-hue beads curling into a small spool and settling with a soft halo", "ANM-GP-017; ANM-FX-008; DM-015"),
    ("AST-VFX-009", "Rift-fade ripple flipbook", 8, "a soft grey-blue ripple passing over a painted bay and draining colour to muted grey while keeping its outlines readable", "ANM-GP-011; DM-018"),
    ("AST-VFX-010", "Hint halo flipbook", 4, "a gentle pulsing amber ring with three small feather marks orbiting a target area, no harsh flashing", "ANM-GP-012; DM-011"),
    ("AST-VFX-011", "Echo motes ambient loop", 4, "four tiny warm dust-like motes drifting upward inside a soft golden circle, very low contrast and seamless loop", "SCR-RESTORE-01; SCR-WORLD-01; ANM-FX-002"),
    ("AST-VFX-012", "Chapter-confetti flipbook", 8, "a slow burst of paper petals, thread loops and paint flecks in the seven memory hues drifting down and settling", "SCR-CHAPTER (embedded in SCR-STUDIO-01); DM-018; ANM-UI-015"),
]
for idx, (aid, name, frames, desc, used) in enumerate(vfx, start=1):
    cols = 4 if frames >= 7 else (3 if frames == 6 else 2)
    rows = (frames + cols - 1) // cols
    sheet = f"{cols*512}x{rows*512} px sheet ({cols} columns x {rows} rows of 512x512 cells, {frames} frames, left-to-right then top-to-bottom)"
    prompt = (f"2D VFX flipbook sprite sheet: {desc}. {frames} frames on a transparent background, cell layout {cols} columns x {rows} rows, "
              f"each cell 512x512 px, frame 1 top-left reading left-to-right then top-to-bottom. "
              f"Palette uses the seven memory hues Tide #2670A3, Sun #E3A72F, Rose #B63F5C, Leaf #5E9B52, Violet #7656A6, Dusk #3A4668, Hearth #8F603E, "
              f"with warm glow #F7D774 and ink #1C2430 only where needed. Hand-painted storybook particle style, soft edges, no full-screen flash, "
              f"no more than 3 luminance flashes per second, {STYLE_ANCHOR} Sheet {sheet}, PNG with alpha, no text.")
    ASSETS.append(_ast(aid, name, "vfx_flipbook", f"VFX flipbook for {used}", "2D", "vfx", "PNG", sheet, "cell center",
                       "sRGB, no compression artifacts on alpha, Max Size 2048, no mipmaps, Texture Sheet Animation 12 fps, no loop",
                       [f"{frames} frames"], "VFX", desc,
                       [{"suffix": "", "name": name, "prompt": prompt, "spec": sheet,
                         "used_in": used, "state": f"{frames} frames, 12 fps, one-shot",
                         "acceptance": f"{frames} distinct frames; frame 1 starts clean and final frame fades/settles; reads on parchment and paint backgrounds; no full-screen flash; no text."}],
                       attr={"frames": frames, "cols": cols, "rows": rows, "fps": 12}))

# ---------------------------------------------------------------- store assets
store = [
    ("AST-STORE-001", "Steam main capsule", "1232x706 px PNG/JPEG, opaque", "Main capsule art: Elio in his indigo apron standing before a glowing restored ocean painting at the restoration easel, a sliver of grey Colourless creeping at the frame edge, warm studio light, logo lockup area top-left. No tagline text beyond the approved logo."),
    ("AST-STORE-002", "Steam library capsule", "600x900 px PNG/JPEG, opaque", "Vertical library capsule: Elio's silhouette and the golden door-frame emblem with a painted wave, sun and brush, layered studio depth, deep ink and warm gold palette, logo-safe area at top. No extra text."),
    ("AST-STORE-003", "Steam header capsule", "920x430 px PNG/JPEG, opaque", "Wide header: Vell Atelier interior, restored paintings glowing on the wall, Elio small in the foreground, a trail of seven coloured paint droplets leading to a painted door. Logo-safe area left. No extra text."),
    ("AST-STORE-004", "Steam small capsule", "462x174 px PNG/JPEG, opaque", "Compact small capsule: just the gilded door-frame emblem filled with a seven-colour painted wave and one brush, deep ink background, high contrast at tiny size. No text."),
    ("AST-STORE-005", "Steam vertical capsule", "748x896 px PNG/JPEG, opaque", "Near-square vertical capsule: Maren's warm hand and Elio's hand nearly touching across a painted canvas surface, paint on their fingers, soft golden light, studio bokeh behind. No text."),
    ("AST-STORE-006", "Steam page background", "1438x810 px PNG/JPEG, opaque", "Store page background: dim, low-contrast wall of the studio with faint outlines of paintings and frames, a faint trail of memory-hue threads, large clean dark area in the centre for store widgets. No text."),
]
for aid, name, size, desc in store:
    prompt = (f"Storefront marketing illustration for Art Restoration Studio — The Paintings That Remember: {desc} {STYLE_ANCHOR} "
              f"Rich painterly key art, cinematic warm studio light, clear focal point, no UI mockup, no screenshots, no misleading gameplay, no watermark. {size}, opaque, no text unless explicitly noted.")
    ASSETS.append(_ast(aid, name, "store_art", "Steam storefront capsule or background", "2D", "sprite", "PNG", size, "center",
                       "sRGB, sRGB profile, export from layered source, verify current Steam size limit",
                       ["default"], "STORE", desc,
                       [{"suffix": "", "name": name, "prompt": prompt, "spec": size, "used_in": "Steam store page and library",
                         "state": "Launch", "acceptance": f"Exact {size.split(' ')[0]}; focal subject readable at 25% size; logo-safe area respected; no misleading content; no text beyond allowed logo."}],
                       attr={"allow_text": "no"}))

# ---------------------------------------------------------------- source-only
SOURCE_ONLY_BASE = [
    {"asset_id": "AST-FONT-001", "name": "Fraunces (variable serif)", "type": "font", "source": "Google Fonts, SIL Open Font License 1.1",
     "target_spec": "TTF/OTF variable or static instances 600/700; TMP SDF atlas for display and headings", "where_used": "Titles, chapter ribbons, painting names", "status": "Source only — no prompt"},
    {"asset_id": "AST-FONT-002", "name": "Atkinson Hyperlegible", "type": "font", "source": "Braille Institute / Google Fonts, SIL Open Font License 1.1",
     "target_spec": "TTF/OTF regular and bold; TMP SDF atlas for body and UI", "where_used": "Body, buttons, captions, settings, journal", "status": "Source only — no prompt"},
]
MESHES = [
    {"asset_id": "AST-MESH-001", "name": "Elio 3D model & rig", "type": "3d_mesh", "source": "Authored in DCC from AST-CHAR-001",
     "target_spec": "28,000 tris, 46-bone humanoid rig, 1.72 m, LOD0 28k / LOD1 14k / LOD2 7k, capsule collider, 2048 albedo/normal/ORM", "where_used": "SCR-STUDIO-01; SCR-WORLD-01; SCR-RESTORE-01 cameo", "status": "Source only — authored 3D asset"},
    {"asset_id": "AST-MESH-002", "name": "Maren 3D model & rig", "type": "3d_mesh", "source": "Authored in DCC from AST-CHAR-002",
     "target_spec": "30,000 tris, 48-bone humanoid rig, 1.60 m, LOD0 30k / LOD1 15k / LOD2 8k, capsule collider, 2048 texture set", "where_used": "SCR-WORLD-01; SCR-CHOICE-01; SCR-ENDING-01", "status": "Source only — authored 3D asset"},
    {"asset_id": "AST-MESH-003", "name": "Wren 3D model & rig", "type": "3d_mesh", "source": "Authored in DCC from AST-CHAR-003",
     "target_spec": "26,000 tris, 44-bone humanoid rig, 1.66 m, LOD0 26k / LOD1 13k / LOD2 6.5k, capsule collider, 2048 texture set", "where_used": "SCR-WORLD-01; SCR-STORY-01", "status": "Source only — authored 3D asset"},
    {"asset_id": "AST-MESH-004", "name": "Nia 3D model & rig", "type": "3d_mesh", "source": "Authored in DCC from AST-CHAR-004",
     "target_spec": "22,000 tris, 38-bone humanoid rig, 1.35 m, LOD0 22k / LOD1 11k / LOD2 5.5k, capsule collider, 2048 texture set", "where_used": "SCR-WORLD-01; SCR-STORY-01", "status": "Source only — authored 3D asset"},
    {"asset_id": "AST-MESH-005", "name": "Mosskin 3D model & rig", "type": "3d_mesh", "source": "Authored in DCC from AST-CHAR-005",
     "target_spec": "24,000 tris, 34-bone quadruped rig, 1.9 m long, LOD0 24k / LOD1 12k / LOD2 6k, capsule collider, 2048 texture set", "where_used": "SCR-WORLD-01; SCR-STORY-01", "status": "Source only — authored 3D asset"},
    {"asset_id": "AST-MESH-006", "name": "Restoration easel prop", "type": "3d_mesh", "source": "Original WaterWheelSite 3D asset",
     "target_spec": "4,500 tris, static mesh, 2048 texture set, box collider", "where_used": "SCR-RESTORE-01; SCR-STUDIO-01", "status": "Source only — authored 3D asset"},
    {"asset_id": "AST-MESH-007", "name": "Pigment vial prop", "type": "3d_mesh", "source": "Original WaterWheelSite 3D asset",
     "target_spec": "900 tris, static mesh, 1024 texture set, six tint instances, box collider", "where_used": "SCR-MIX-01; SCR-STUDIO-01", "status": "Source only — authored 3D asset"},
    {"asset_id": "AST-MESH-008", "name": "Colour mixing bench prop", "type": "3d_mesh", "source": "Original WaterWheelSite 3D asset",
     "target_spec": "6,000 tris, static mesh, 2048 texture set, box collider", "where_used": "SCR-STUDIO-01; SCR-MIX-01 background", "status": "Source only — authored 3D asset"},
    {"asset_id": "AST-MESH-009", "name": "Memory anchor props kit", "type": "3d_mesh", "source": "Original WaterWheelSite 3D asset",
     "target_spec": "12 meshes, 1,200-3,500 tris each, 2048 shared atlas, box colliders", "where_used": "SCR-WORLD-01; SCR-ANCHOR-01", "status": "Source only — authored 3D asset"},
    {"asset_id": "AST-MESH-010", "name": "Restored painting frames kit", "type": "3d_mesh", "source": "Original WaterWheelSite 3D asset",
     "target_spec": "6 frame meshes, 2,000 tris each, 2048 shared atlas, box colliders", "where_used": "SCR-STUDIO-01; SCR-WALL-01", "status": "Source only — authored 3D asset"},
    {"asset_id": "AST-MESH-011", "name": "Keeper's painted door prop", "type": "3d_mesh", "source": "Original WaterWheelSite 3D asset",
     "target_spec": "3,800 tris, static mesh, 2048 texture set with emissive seam, box collider", "where_used": "SCR-WORLD-01; SCR-Q4-01; SCR-CHOICE-01", "status": "Source only — authored 3D asset"},
]

# helper lists consumed by build_generated
def all_visual_outputs():
    rows = []
    for a in ASSETS:
        for o in a["outputs"]:
            rows.append({
                "output_id": a["asset_id"] + o["suffix"], "asset_id": a["asset_id"], "name": o["name"],
                "category": a["category"], "spec": o["spec"], "used_in": o["used_in"],
                "state": o["state"], "prompt": o["prompt"], "avoid": AVOID, "acceptance": o["acceptance"],
            })
    return rows

if __name__ == "__main__":
    outs = all_visual_outputs()
    print("base AST", len(ASSETS), "visual outputs", len(outs))
    from collections import Counter
    print(Counter(a["area"] for a in ASSETS))
