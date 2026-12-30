"""SFX, music, haptics and animation specifications."""

MUSIC = [
    {"family": "MUS-001", "name": "Studio Morning", "bpm": 76, "key": "D major", "length_s": 96,
     "when": "Main Menu and Studio hub baseline", "mood": "warm, safe, morning dust and possibility",
     "loop": "loop 0.000-96.000 s, seamless tail", "fade": "in 1500 ms / out 1200 ms",
     "outputs": [
         ("MUS-001-A", "Studio Morning — felt piano and room base", "Solo felt piano, soft room tone, distant brush taps; steady 76 BPM, D major, 96 s seamless loop; sits under all studio SFX at -21 LUFS integrated."),
         ("MUS-001-B", "Studio Morning — celesta and nylon melody layer", "Adds a gentle celesta and nylon-guitar melody layer that enters after UP-09 Tune the Studio Piano; 76 BPM, D major, 96 s seamless loop, mixed 4 dB under base."),
     ]},
    {"family": "MUS-002", "name": "Dust and Door", "bpm": 72, "key": "G major", "length_s": 84,
     "when": "Chapter 1 restoration and memory-world baseline", "mood": "curious, gentle mystery, old-paper warmth",
     "loop": "loop 0.000-84.000 s, seamless tail", "fade": "in 900 ms / out 900 ms",
     "outputs": [
         ("MUS-002-A", "Dust and Door — warm strings base", "Warm low strings and soft harp pulse, 72 BPM, G major, 84 s seamless loop; leaves room for brush SFX."),
         ("MUS-002-B", "Dust and Door — celesta motif layer", "Adds a sparse celesta motif answering phrase by phrase; enters when all bays in a painting are restored and a painting awakens; 72 BPM, G major, 84 s seamless loop."),
     ]},
    {"family": "MUS-003", "name": "Colour Laboratory", "bpm": 84, "key": "A major", "length_s": 88,
     "when": "Chapter 2 restoration and memory-world baseline", "mood": "bright, playful, glassy curiosity",
     "loop": "loop 0.000-88.000 s, seamless tail", "fade": "in 900 ms / out 900 ms",
     "outputs": [
         ("MUS-003-A", "Colour Laboratory — brush percussion and bass base", "Soft brush percussion, pizzicato bass and marimba, 84 BPM, A major, 88 s seamless loop; light and buoyant."),
         ("MUS-003-B", "Colour Laboratory — glass harmonica layer", "Adds glass-harmonica shimmering tones that rise when a tone modifier is mixed correctly; 84 BPM, A major, 88 s seamless loop."),
     ]},
    {"family": "MUS-004", "name": "Keeper's Hand", "bpm": 80, "key": "E minor", "length_s": 92,
     "when": "Chapter 3 restoration and memory-world baseline", "mood": "tender, reflective, bittersweet",
     "loop": "loop 0.000-92.000 s, seamless tail", "fade": "in 900 ms / out 900 ms",
     "outputs": [
         ("MUS-004-A", "Keeper's Hand — felt piano and cello base", "Felt piano and low cello with slow harmonic movement, 80 BPM, E minor, 92 s seamless loop; warm rather than sad."),
         ("MUS-004-B", "Keeper's Hand — viola countermelody layer", "Adds a viola countermelody that enters during double-wash glazes and Wren memory beats; 80 BPM, E minor, 92 s seamless loop."),
     ]},
    {"family": "MUS-005", "name": "The Colourless", "bpm": 68, "key": "D minor", "length_s": 96,
     "when": "Chapter 4 restoration and memory-world baseline", "mood": "hushed, spacious, determined hope under grey",
     "loop": "loop 0.000-96.000 s, seamless tail", "fade": "in 1000 ms / out 1000 ms",
     "outputs": [
         ("MUS-005-A", "The Colourless — low strings and air base", "Low strings, bowed glass and airy pad, 68 BPM, D minor, 96 s seamless loop; never harsh or horror-like."),
         ("MUS-005-B", "The Colourless — glass harmonic tension layer", "Adds a thin glass-harmonica overtone layer that rises softly while a rift chain is unresolved and resolves when the last bay locks; 68 BPM, D minor, 96 s seamless loop."),
     ]},
    {"family": "MUS-006", "name": "Restored", "bpm": 88, "key": "F major", "length_s": 8,
     "when": "Painting Restored summary and memory-thread claim", "mood": "warm release and pride",
     "loop": "one-shot, no loop; quiet dip 250 ms before the downbeat", "fade": "tail fade 900 ms",
     "outputs": [
         ("MUS-006-A", "Restored — completion sting", "One-shot 8 s felt-piano and celesta phrase with a full warm chord, 88 BPM, F major; starts after a 250 ms quiet dip; peak loudest moment in the painting, under -1 dBTP."),
     ]},
    {"family": "MUS-007", "name": "Inside the Canvas", "bpm": 70, "key": "C major", "length_s": 80,
     "when": "Memory-world exploration and anchors", "mood": "wonder, quiet intimacy, living memory",
     "loop": "loop 0.000-80.000 s, seamless tail", "fade": "in 1200 ms / out 1200 ms",
     "outputs": [
         ("MUS-007-A", "Inside the Canvas — nylon guitar and air base", "Nylon guitar, soft air pad and brushed shaker, 70 BPM, C major, 80 s seamless loop; intimate and floating."),
         ("MUS-007-B", "Inside the Canvas — celesta and choir pad layer", "Adds celesta and wordless choir pad when the player approaches a memory anchor or optional Echo; 70 BPM, C major, 80 s seamless loop."),
     ]},
    {"family": "MUS-008", "name": "Final Choice", "bpm": 64, "key": "B-flat major", "length_s": 100,
     "when": "SCR-CHOICE-01, endings and credits", "mood": "loving, spacious, earned peace",
     "loop": "loop 0.000-100.000 s, seamless tail", "fade": "in 1800 ms / out 2500 ms",
     "outputs": [
         ("MUS-008-A", "Final Choice — chamber strings base", "Chamber strings and felt piano, 64 BPM, B-flat major, 100 s seamless loop; steady and warm under ending narration."),
         ("MUS-008-B", "Final Choice — piano and glass harmonica layer", "Adds high piano and glass harmonica for Ending C and the epilogue; 64 BPM, B-flat major, 100 s seamless loop, gently brighter than base."),
     ]},
]

# id, name, variants, desc, length_ms, pitch, priority, group, target, visual_sub
SFX = [
    ("SFX-GP-001", "Clean brush sweep", 3, "soft fan-brush sweeping across dusty canvas, dry bristle whisper with a tiny airy tail", 180, "unpitched noise, 2-4% brightness variation", "P1", "SFX", "Soft Fan cleaning grime", "Dust-sweep flipbook AST-VFX-001 plus progress wipe"),
    ("SFX-GP-002", "Clean complete", 2, "airy two-note chime as a bay clears of grime", 320, "D5 to A5", "P1", "SFX", "Clean layer finished", "Bay outline flash and clue card icon appear"),
    ("SFX-GP-003", "Mend thread pull", 3, "linen thread pulled through canvas, soft fibrous whisper", 220, "unpitched, gentle rising tension", "P1", "SFX", "Linen Needle drag", "Stitch line and thread tension indicator"),
    ("SFX-GP-004", "Mend snap", 2, "soft wooden click and warm thread pluck when a patch locks", 260, "A4 to D5 pluck", "P1", "SFX", "Correct weave patch snaps", "Mend-glow flipbook AST-VFX-002 and snap ring"),
    ("SFX-GP-005", "Overpaint scrape", 3, "gentle palette-knife scrape through dry grey overpaint, not harsh", 220, "unpitched friction, 2-4% variation", "P1", "SFX", "Palette Knife drag over overpaint", "Grey fleck trail and progress arc"),
    ("SFX-GP-006", "Overpaint reveal", 2, "warm shimmer and soft breath as a hidden layer appears", 420, "F#4 to B4", "P1", "SFX", "Overpaint stroke removed", "Scrape-flecks flipbook AST-VFX-003 plus clue card slide"),
    ("SFX-GP-007", "Pigment vial pick", 3, "small glass clink and cork pop", 120, "E5, 2-4% variation", "P2", "SFX", "Vial selected in Colour Laboratory", "Vial lifts with highlight and slot fills"),
    ("SFX-GP-008", "Pigment vial drop", 3, "wet glass plop as a vial pours into the ceramic well", 160, "D5 drop to A4", "P2", "SFX", "Vial poured into mixing well", "Pigment-drop ripple AST-VFX-004"),
    ("SFX-GP-009", "Mix stir", 3, "watercolour swirl in a ceramic bowl, soft liquid motion", 280, "unpitched gentle swirl, rising", "P1", "SFX", "Mix button or stir drag", "Mix-swirl flipbook AST-VFX-005"),
    ("SFX-GP-010", "Mix success", 2, "rising major-pentatonic note with a glassy bloom", 360, "D5 to E5, step by combo", "P1", "SFX", "Correct recipe mixed", "Hue card flips to face-up with check mark"),
    ("SFX-GP-011", "Mix clouded reset", 2, "soft muted descending puff, never harsh or buzzer-like", 300, "A4 to E4, gentle", "P1", "SFX", "Wrong vial combination", "Grey-sage puff and automatic rinse; caption 'Clouded — rinse and try again'"),
    ("SFX-GP-012", "Paint apply", 3, "soft round-brush stroke with bristle texture", 240, "unpitched, 2-4% variation", "P1", "SFX", "Round Brush drag inside a bay", "Paint line and fill progress"),
    ("SFX-GP-013", "Paint fill", 2, "warm bloom as a bay's paint settles evenly", 380, "D5 to F#5", "P1", "SFX", "Paint layer reaches 100%", "Paint-bloom flipbook AST-VFX-006"),
    ("SFX-GP-014", "Bay restored", 2, "bright major-pentatonic chime cluster with papery sparkle", 600, "D5 + F#5 + A5, rising with chain", "P0", "SFX", "Every required layer of a bay is complete", "Bay-restore burst AST-VFX-007, seal tick, Chroma number if last bay"),
    ("SFX-GP-015", "Bay faded", 2, "soft grey down-glide like a page turning to blank, reassuring not punishing", 450, "B4 to E4, gentle", "P1", "SFX", "A downstream rift bay fades after an upstream bay restores", "Rift-fade ripple AST-VFX-009 plus caption 'The current pulled this colour back. Repaint from the source.'"),
    ("SFX-GP-016", "Hint ping", 2, "single clear glass ping with a warm tail", 300, "A5, soft", "P1", "SFX", "Hint tier 1/2/3 shown", "Hint halo AST-VFX-010 and highlighted target"),
    ("SFX-GP-017", "Memory thread collect", 2, "thread-ribbon swirl with a round chime", 500, "D5 to A5 arpeggio", "P0", "SFX", "Memory Thread claimed at a memory focus", "Memory-thread ribbon AST-VFX-008 and thread fills journal spool"),
    ("SFX-GP-018", "Echo reveal", 2, "warm secret shimmer, celesta and soft bell", 600, "F#5 to B5", "P1", "SFX", "Optional Echo anchor found", "Echo halo, note card slide-in, Attuned seal preview"),
    ("SFX-GP-019", "Painting awakens", 2, "full warm chord with a lifted brush-sweep swell", 1200, "F major chord: F3 A3 C4 F4 A4 C5", "P0", "SFX", "Last bay of a painting restored", "Canvas edges glow, painted elements breathe, Enter Painting prompt rises"),
    ("SFX-GP-020", "Enter painting", 1, "soft inhale-like whoosh with reversed felt-piano bloom", 900, "D major swell", "P0", "SFX", "Player confirms Step Into Painting", "Canvas surface ripples and camera glides through the frame"),
    ("SFX-GP-021", "Anchor mend", 2, "stitch and small brass bell as an in-world mend completes", 500, "E5 + A5", "P1", "SFX", "Memory-world Mend Anchor restored", "Anchor glow and repaired prop snap"),
    ("SFX-GP-022", "Anchor colour", 2, "glass mix and warm bloom as an in-world colour anchor completes", 600, "D5 to B5", "P1", "SFX", "Memory-world Colour Anchor restored", "Colour wash returns to the prop and its surroundings"),
    ("SFX-GP-023", "Rift lock", 2, "soft click with a settling harmonic, like a knot pulled snug", 450, "G4 to D5", "P1", "SFX", "A rift group is fully restored in order", "Grey tendrils retract and the chain line turns amber"),
    ("SFX-GP-024", "Tutorial nudge", 1, "gentle wooden tap and tiny paper tick", 200, "E5", "P2", "UI", "Wrong action in a tutorial step", "Tutorial arrow pulses and caption repeats the instruction"),
    ("SFX-CH-001", "Elio soft hum", 2, "soft closed-mouth two-note hum by a young adult, wordless, warm", 900, "D4 to F#4 hum", "P2", "Character", "Elio idle in Studio or approaching a new painting", "Subtitle cue shows musical note and 'Elio hums softly'"),
    ("SFX-CH-002", "Elio surprised breath", 1, "short soft breathy 'oh', non-verbal, friendly", 300, "rising intake of breath", "P2", "Character", "Elio discovers a hidden layer or Enter Painting prompt", "Elio surprised animation and astounded portrait"),
    ("SFX-CH-003", "Maren warm chuckle", 1, "warm breathy chuckle of an older woman, gentle and brief", 500, "low warm breath", "P2", "Character", "Maren's greeting in a restored memory", "Subtitle cue 'Maren chuckles warmly'"),
    ("SFX-CH-004", "Wren dry brush scrape", 2, "dry brush dragged across rough canvas, guarded and sparse", 400, "dry friction, 2-4% variation", "P2", "Character", "Wren's first appearance in LVL-03-04", "Wren's brush emits grey flecks"),
    ("SFX-CH-005", "Nia bell and gull", 2, "small brass bell jingle with a distant friendly gull", 450, "high bell F#6", "P2", "Character", "Nia enters a memory-world beat", "Nia wave animation and subtitle cue"),
    ("SFX-CH-006", "Mosskin rustle", 2, "soft wood creak with leafy rustle, gentle and curious", 500, "low creak around A2", "P2", "Character", "Mosskin peeks from the Sleeping Wood", "Mosskin peek animation and subtitle cue"),
    ("SFX-UI-001", "Button tap", 2, "soft wooden tap with a parchment tick", 90, "E5, 2-4% variation", "P1", "UI", "Primary or secondary button release", "Button press/release animation"),
    ("SFX-UI-002", "Button back or disabled", 1, "lower soft wooden tap", 110, "A4", "P1", "UI", "Back action or invalid disabled press", "Focus ring bounce or gentle nudge"),
    ("SFX-UI-003", "Popup open", 2, "paper card sliding upward with a light whoosh", 180, "unpitched paper", "P1", "UI", "Popup or panel opens", "Popup-open animation"),
    ("SFX-UI-004", "Popup close", 1, "paper card settling back with a soft tap", 150, "unpitched paper", "P1", "UI", "Popup or panel closes", "Popup-close animation"),
    ("SFX-UI-005", "Tab switch", 2, "soft card flip and tap", 140, "A4 to E5", "P2", "UI", "Tab or chapter selected", "Tab-switch animation"),
    ("SFX-UI-006", "Toggle on", 1, "bright small click with rising tick", 120, "E5 to A5", "P2", "UI", "Toggle switched on", "Knob slides right and check glyph appears"),
    ("SFX-UI-007", "Toggle off", 1, "muted small click with falling tick", 120, "A4 to E4", "P2", "UI", "Toggle switched off", "Knob slides left and cross glyph appears"),
    ("SFX-UI-008", "Reward seal", 2, "wax-stamp press with a bright chime", 700, "D5 + A5", "P0", "UI", "Restored, Attuned or Unaided seal applied", "Seal-stamp animation and seal lights on summary"),
    ("SFX-UI-009", "Chroma count up", 2, "small brass bells ticking upward in a short run", 400, "D5 to D6 pentatonic run", "P2", "UI", "Chroma total counts up on completion", "Chroma chip number count-up; final total settles with bounce"),
    ("SFX-UI-010", "Chapter complete", 1, "full chord swell with a page-turn lift", 1600, "G major add9", "P0", "UI", "Chapter closing story beat ends", "Chapter ribbon unfolds, confetti brief, new chapter title card"),
]

HAPTICS = [
    ("HAP-001", "Clean stroke", "single light pulse", "Light, 0.2 amplitude, 80 ms", "XInput gamepad rumble if supported; off by default", "Toggle in Settings; dust VFX and sound carry the feedback"),
    ("HAP-002", "Mend snap", "short double tap", "Medium, 0.35 amplitude, 100 ms", "XInput gamepad rumble if supported", "Toggle; thread glow and snap sound"),
    ("HAP-003", "Mix success", "single rising pulse", "Light, 0.25 amplitude, 120 ms", "XInput gamepad rumble if supported", "Toggle; hue card flip and chime"),
    ("HAP-004", "Bay restored", "double pulse", "Medium, 0.45 amplitude, 180 ms", "XInput gamepad rumble if supported", "Toggle; burst VFX and chime"),
    ("HAP-005", "Painting awakens", "long soft swell", "Strong, 0.65 amplitude, 350 ms", "XInput gamepad rumble if supported", "Toggle; glow VFX and chord"),
    ("HAP-006", "Clouded mix", "one soft pulse", "Light, 0.15 amplitude, 60 ms", "XInput gamepad rumble if supported", "Toggle; puff VFX and caption"),
    ("HAP-007", "Memory thread collect", "two-beat pulse", "Medium, 0.40 amplitude, 200 ms", "XInput gamepad rumble if supported", "Toggle; ribbon VFX and chime"),
    ("HAP-008", "Echo reveal", "single bell pulse", "Light, 0.25 amplitude, 120 ms", "XInput gamepad rumble if supported", "Toggle; halo VFX and caption"),
]


def A(aid, target, trigger, desc, dur, easing, loop, layers, interrupt, reduced, sound, haptic, priority, kind, asset_ref=""):
    return {"id": aid, "target": target, "trigger": trigger, "desc": desc, "dur": dur, "easing": easing,
            "loop": loop, "layers": layers, "interrupt": interrupt, "reduced": reduced, "sound": sound,
            "haptic": haptic, "priority": priority, "kind": kind, "asset_ref": asset_ref}


ANIMATIONS = [
    A("ANM-UI-001", "All screens", "Screen becomes active", "Canvas-group alpha 0 to 1 with 12 px upward settle", "320 ms", "OutCubic", "No", "UI", "Skips to final state on input", "Instant cut, no fade or movement", "N/A", "N/A", "P1", "procedural"),
    A("ANM-UI-002", "All screens", "Screen closes", "Canvas-group alpha 1 to 0 with 8 px upward drift", "240 ms", "InCubic", "No", "UI", "Skips to final state on input", "Instant cut", "N/A", "N/A", "P1", "procedural"),
    A("ANM-UI-003", "Popups", "Popup opens", "Scale 0.92 to 1.0 with alpha 0 to 1 and shadow softening outward", "220 ms", "OutBack mild (overshoot 1.02)", "No", "UI", "Reverse on close", "Alpha-only fade 120 ms", "SFX-UI-003", "N/A", "P1", "procedural"),
    A("ANM-UI-004", "Popups", "Popup closes", "Scale 1.0 to 0.96 with alpha to 0", "160 ms", "InCubic", "No", "UI", "Completes before next popup uses same slot", "Alpha-only fade 100 ms", "SFX-UI-004", "N/A", "P1", "procedural"),
    A("ANM-UI-005", "All buttons", "Idle when interactable", "Subtle 1.5 px highlight shimmer drifting once across the top bevel every 2.4 s", "2400 ms", "InOutSine", "Yes", "UI", "Pauses while pressed or popup covers it", "Static default sprite", "N/A", "N/A", "P2", "procedural"),
    A("ANM-UI-006", "All buttons", "Keyboard/gamepad focus enters", "4 px #2F7FD1 focus ring fades in and scales 0.96 to 1.0", "140 ms", "OutCubic", "No", "UI", "Focus loss reverses instantly", "Static focus ring", "N/A", "N/A", "P1", "procedural"),
    A("ANM-UI-007", "All buttons", "Pointer hover (mouse)", "Body lifts 2 px, shadow lengthens 2 px, top bevel highlight brightens", "120 ms", "OutCubic", "No", "UI", "Press overrides immediately", "No lift; default sprite only", "N/A", "N/A", "P2", "procedural"),
    A("ANM-UI-008", "All buttons", "Press down", "Body translates down 6 px (bevel height), shadow shortens by 6 px, highlight dims", "70 ms", "OutQuad", "No", "UI; sprite state -pressed", "Release immediately reverses", "Instant sprite swap to -pressed", "SFX-UI-001", "N/A", "P1", "procedural"),
    A("ANM-UI-009", "All buttons", "Release without drag-off", "Body springs up 6 px to rest with 2 px overshoot, shadow restores", "180 ms", "OutBack 1.2", "No", "UI; sprite state -default", "Next press restarts from rest", "Instant swap to -default", "SFX-UI-001 (primary/secondary only)", "N/A", "P1", "procedural"),
    A("ANM-UI-010", "All buttons", "Disabled", "Cross-fade to -disabled sprite; no hover, press, focus or pulse", "120 ms", "OutQuad", "No", "UI; sprite state -disabled", "Allowed state change cancels", "Static -disabled", "SFX-UI-002 on attempted press", "N/A", "P1", "procedural"),
    A("ANM-UI-011", "Locked painting node", "Player presses locked node", "Gentle 4-degree side wobble and return around the brass lock icon", "240 ms", "OutCubic", "No", "UI", "Stops on release; returns to rest", "Lock icon static, caption 'Restore the previous painting first'", "SFX-UI-002", "N/A", "P2", "procedural"),
    A("ANM-UI-012", "Tabs", "Tab selected", "Tab rises 4 px, amber top edge brightens, content cross-fades 120 ms", "200 ms", "OutCubic", "No", "UI", "Rapid selection cancels previous tween", "Static selected sprite and instant content swap", "SFX-UI-005", "N/A", "P2", "procedural"),
    A("ANM-UI-013", "Toggle", "Value changes", "Knob slides 48 px with 2 px overshoot; check/cross glyph swaps", "140 ms", "OutBack mild", "No", "UI", "Second toggle reverses from current position", "Instant knob jump and glyph swap", "SFX-UI-006 / SFX-UI-007", "N/A", "P2", "procedural"),
    A("ANM-UI-014", "Progress bars", "Progress value increases", "Fill width eases from old to new value with bright leading edge", "260 ms", "OutCubic", "No", "UI", "New target retargets from current width", "Fill jumps to final width", "N/A", "N/A", "P2", "procedural"),
    A("ANM-UI-015", "Seal badges", "Completion seal awarded", "Seal drops 1.25 to 1.0 scale with squash, dust ring, static after landing", "420 ms", "OutBack 1.4", "No", "UI; VFX", "Cannot be interrupted; ends on seal sprite", "Seal appears with alpha fade 150 ms and label", "SFX-UI-008", "HAP-004", "P0", "procedural"),
    A("ANM-UI-016", "Chroma chip", "Chroma total changes on summary", "Digits count up from old to new total in 60 ms steps, chip bounces 4 px once", "600 ms", "OutCubic", "No", "UI", "Finishes to final total immediately on skip", "Final total shown at once with label", "SFX-UI-009", "N/A", "P2", "procedural"),
    A("ANM-UI-017", "Toast", "Toast message shown", "Toast slides up 24 px and fades in; auto-dismiss after 2200 ms", "200 ms in; 2200 ms hold", "OutCubic", "No", "UI", "New toast replaces current from mid-position", "Alpha fade only; same hold", "SFX-UI-003", "N/A", "P2", "procedural"),
    A("ANM-UI-018", "Error feedback", "Invalid input or mismatch", "Horizontal shake +-6 px, 3 cycles, returning to rest", "220 ms", "OutCubic", "No", "UI", "Stops at rest if another input arrives", "No shake; red-amber outline flash for 220 ms plus caption", "SFX-UI-002", "N/A", "P1", "procedural"),
    A("ANM-UI-019", "Scroll lists", "Scroll delta applied", "List content eases 1:1 with input then settles to nearest 8 px step", "180 ms", "OutCubic", "No", "UI", "New scroll input retargets", "Instant stepped scroll", "N/A", "N/A", "P3", "procedural"),

    A("ANM-CHAR-001", "Elio", "Studio and memory-world idle", "Breathing cycle, weight shift, apron hem sway, occasional glance toward nearest painting", "2000 ms", "InOutSine", "Yes", "3D skeletal", "Locomotion or interaction blends over 120 ms", "No procedural sway; single frame idle shown, animation disabled", "N/A", "N/A", "P2", "skeletal"),
    A("ANM-CHAR-002", "Elio", "Player moves Elio", "Side-view walk/run blend with 8-step cycle and mild lean", "800 ms", "Linear blend", "Yes", "3D skeletal", "Stops into idle over 100 ms", "Static glide with no limb cycle", "N/A", "N/A", "P1", "skeletal"),
    A("ANM-CHAR-003", "Elio", "Loupe inspect", "Lifts loupe to eye, leans in, holds 1200 ms, lowers", "1600 ms", "InOutCubic", "No", "3D skeletal", "Cancel on movement; ends idle", "Same pose held static for 800 ms", "N/A", "N/A", "P2", "skeletal"),
    A("ANM-CHAR-004", "Elio", "Soft Fan cleaning", "Lean and gentle fan-brush sweep cycle, wrist-led", "900 ms", "InOutSine", "Yes", "3D skeletal", "Release cross-fades to idle 100 ms", "Single static cleaning pose", "SFX-GP-001", "HAP-001", "P1", "skeletal"),
    A("ANM-CHAR-005", "Elio", "Linen Needle mending", "Thread pull, small knot tug and satisfied nod", "1100 ms", "OutCubic", "No", "3D skeletal", "Onto idle after final frame", "Single static mending pose with snap VFX only", "SFX-GP-003 / SFX-GP-004", "HAP-002", "P1", "skeletal"),
    A("ANM-CHAR-006", "Elio", "Mixing at the bench", "Two-handed vial pour then gentle stir gesture", "1400 ms", "InOutCubic", "No", "3D skeletal", "Idle after pour; retargets if another vial selected", "Static mix pose with swirl VFX", "SFX-GP-008 / SFX-GP-009", "HAP-003", "P1", "skeletal"),
    A("ANM-CHAR-007", "Elio", "Painting a bay", "Focused brush-stroke cycle with small shoulder follow-through", "1200 ms", "InOutSine", "Yes", "3D skeletal", "Release returns to idle 120 ms", "Static brush pose with fill VFX", "SFX-GP-012", "N/A", "P1", "skeletal"),
    A("ANM-CHAR-008", "Elio", "Thinking at a clue", "Looks up-left, taps chin once, eyes narrow", "1800 ms", "InOutCubic", "No", "3D skeletal", "Idle on input", "Static thinking pose", "SFX-CH-001", "N/A", "P2", "skeletal"),
    A("ANM-CHAR-009", "Elio", "Surprised discovery", "Small step back, eyebrows lift, hands half-raise", "600 ms", "OutCubic", "No", "3D skeletal", "Idle after 600 ms", "Static surprised pose", "SFX-CH-002", "N/A", "P2", "skeletal"),
    A("ANM-CHAR-010", "Elio", "Painting completed celebrate", "Fist pump, warm smile, turns toward the painting", "1200 ms", "OutBack mild", "No", "3D skeletal", "Not interruptible for 600 ms, then blends to idle", "Static happy pose plus glow VFX", "N/A", "HAP-005", "P1", "skeletal"),
    A("ANM-CHAR-011", "Elio", "Soft sadness", "Shoulders lower, gaze drops, one hand touches apron", "1400 ms", "InOutCubic", "No", "3D skeletal", "Idle on input", "Static soft-sad pose", "N/A", "N/A", "P2", "skeletal"),
    A("ANM-CHAR-012", "Elio", "Dialogue listening/talking", "Breathing loop with small nods and hand gestures", "900 ms", "InOutSine", "Yes", "3D skeletal", "Idle when beat closes", "Static portrait only; no body loop", "N/A", "N/A", "P2", "skeletal"),
    A("ANM-CHAR-013", "Elio", "Step through into painting", "Reaches toward canvas, canvas ripple hides him, reappears in memory set", "1400 ms", "InOutCubic", "No", "3D skeletal; VFX; camera", "Not skippable once portal flash begins; ends in SCR-WORLD-01", "White-free warm fade 300 ms to SCR-WORLD-01", "SFX-GP-020", "N/A", "P0", "skeletal"),
    A("ANM-CHAR-014", "Maren", "Memory-world idle", "Slow breathing, shawl sway, gentle blink", "2400 ms", "InOutSine", "Yes", "3D skeletal", "Blend to smile or paint on trigger", "Static pose", "N/A", "N/A", "P2", "skeletal"),
    A("ANM-CHAR-015", "Maren", "Warm smile", "Eyes soften, small nod, shoulders relax", "1200 ms", "InOutCubic", "No", "3D skeletal", "Idle after 1200 ms", "Static smile pose", "SFX-CH-003", "N/A", "P2", "skeletal"),
    A("ANM-CHAR-016", "Maren", "Painting doorway memory", "Graceful brush sweep cycle with shawl follow-through", "1600 ms", "InOutSine", "Yes", "3D skeletal", "Idle when beat ends", "Static painting pose", "N/A", "N/A", "P2", "skeletal"),
    A("ANM-CHAR-017", "Maren", "Farewell at painted door", "Touches the door, turns back with steady smile, lifts brush", "2000 ms", "InOutCubic", "No", "3D skeletal", "Not interruptible; ending continues", "Static farewell pose", "N/A", "N/A", "P1", "skeletal"),
    A("ANM-CHAR-018", "Wren", "Turn toward Elio in memory", "Slow turn from easel, brush lowered", "1400 ms", "InOutCubic", "No", "3D skeletal", "Idle after turn", "Static turned pose", "SFX-CH-004", "N/A", "P2", "skeletal"),
    A("ANM-CHAR-019", "Wren", "Soften in Ending C", "Grey apron edges gain colour as hands unclench", "1600 ms", "InOutCubic", "No", "3D skeletal; shader", "Not interruptible; ends in coloured pose", "Static coloured Wren portrait", "N/A", "N/A", "P1", "skeletal"),
    A("ANM-CHAR-020", "Nia", "Wave from memory world", "Raised arm wave with bell bounce and bright bounce", "1000 ms", "InOutSine", "No", "3D skeletal", "Idle after wave", "Static wave pose", "SFX-CH-005", "N/A", "P2", "skeletal"),
    A("ANM-CHAR-021", "Mosskin", "Peek from forest", "Pokes head from behind tree, antler flowers bounce, eyes blink", "1300 ms", "OutBack mild", "No", "3D skeletal", "Idle after peek", "Static peeking pose", "SFX-CH-006", "N/A", "P2", "skeletal"),

    A("ANM-GP-001", "Grime layer", "Soft Fan stroke applies", "Grime alpha wipes away along brush radius with dust cursor", "240 ms", "OutQuad", "No", "Canvas mask; particle", "New stroke extends current wipe", "Instant mask cut with static dust puff", "SFX-GP-001", "HAP-001", "P1", "procedural", "AST-VFX-001"),
    A("ANM-GP-002", "Tear seam", "Linen thread dragged to matching anchor", "Thread stretches from spool, stitch line draws across seam, glow pulse", "260 ms", "OutCubic", "No", "Canvas; particle", "Wrong anchor releases thread back", "Static stitched overlay appears", "SFX-GP-003", "HAP-002", "P1", "procedural", "AST-VFX-002"),
    A("ANM-GP-003", "Tear seam", "Thread reaches matching anchor", "Patch snaps flat into canvas with squash 1.08 to 1.0 and tiny ripple", "200 ms", "OutBack 1.3", "No", "Canvas; particle", "Ends on mended state", "Static mended overlay and check mark", "SFX-GP-004", "HAP-002", "P1", "procedural", "AST-VFX-002"),
    A("ANM-GP-004", "Overpaint layer", "Palette Knife drags over overpaint", "Grey overpaint strip curls and disappears along stroke path; flecks lift", "300 ms", "OutQuad", "Yes while dragging", "Canvas mask; particle", "Release stops; progress persists", "Instant strip removal on click-hold", "SFX-GP-005", "N/A", "P1", "procedural", "AST-VFX-003"),
    A("ANM-GP-005", "Hidden layer", "Final overpaint stroke of a bay removed", "Revealed colour glow fades up and clue icon rises into the bay", "420 ms", "OutCubic", "No", "Canvas; UI marker", "Not interruptible; ends revealed", "Static reveal glow and clue icon", "SFX-GP-006", "N/A", "P1", "procedural", "AST-VFX-003"),
    A("ANM-GP-006", "Pigment vial", "Vial selected or dropped into well", "Vial lifts 10 px, tilts, pours a coloured ribbon into the ceramic well", "120 ms pick; 160 ms pour", "OutCubic", "No", "UI; particle", "Deselect returns vial to rack", "Instant slot fill, no pour arc", "SFX-GP-007 / SFX-GP-008", "N/A", "P2", "procedural", "AST-VFX-004"),
    A("ANM-GP-007", "Mixing well", "Mix pressed with two or three vials", "Colour ribbons spiral together, well hue blends from pigments to target result, gloss ring rotates", "320 ms", "InOutCubic", "No", "UI; particle", "Not interruptible; ends at mixed result", "Colour crossfades to result with no swirl", "SFX-GP-009", "HAP-003", "P1", "procedural", "AST-VFX-005"),
    A("ANM-GP-008", "Mixing well", "Wrong vial combination", "Hue briefly turns cloudy sage-grey then rinses back to empty with soft puff", "300 ms", "OutCubic", "No", "UI; particle", "Not interruptible; ends empty", "Static 'Clouded — rinse and try again' caption and empty well", "SFX-GP-011", "HAP-006", "P1", "procedural"),
    A("ANM-GP-009", "Paint bay", "Brush applied to a stable bay", "Pigment fill spreads from stroke point to whole bay mask with brush-edge feather and wet highlight", "420 ms", "OutCubic", "No", "Canvas mask; particle", "Hold-to-fill auto-completes at 600 ms; ends painted", "Instant fill with outline pulse and check mark", "SFX-GP-012 / SFX-GP-013", "N/A", "P1", "procedural", "AST-VFX-006"),
    A("ANM-GP-010", "Restored bay", "All required layers of a bay complete", "Bay outline pulses gold, petals and sparks burst, small check seal stamps at bay corner", "520 ms", "OutBack mild", "No", "Canvas; VFX; UI", "Not interruptible; ends restored", "Static gold outline, check seal and caption", "SFX-GP-014", "HAP-004", "P0", "procedural", "AST-VFX-007"),
    A("ANM-GP-011", "Rift bay", "Downstream bay fades after upstream restore", "Grey ripple crosses painted bay, colour drains to muted grey, recipe note stays pinned", "480 ms", "InOutSine", "No", "Canvas; VFX", "Not interruptible; ends stable-faded with cached recipe", "Instant grey outline and caption", "SFX-GP-015", "N/A", "P1", "procedural", "AST-VFX-009"),
    A("ANM-GP-012", "Hint target", "Hint tier shown", "Target bay outline and required tool pulse in a slow amber halo; 3 cycles then rests", "900 ms per cycle", "InOutSine", "Yes while hint open", "UI; VFX", "Closes with hint popup", "Static amber outline and arrow", "SFX-GP-016", "N/A", "P1", "procedural", "AST-VFX-010"),
    A("ANM-GP-013", "Restored painting", "Last bay restored", "Quiet dip, canvas edges glow, painted scene breathes gently, Enter Painting prompt rises", "1600 ms", "InOutCubic", "No", "Canvas; VFX; UI", "Not interruptible; ends awakened", "Static border glow and Enter Painting button", "SFX-GP-019", "HAP-005", "P0", "procedural", "AST-VFX-011"),
    A("ANM-GP-014", "Enter Painting portal", "Player confirms Step Into Painting", "Canvas surface ripples like water, camera pushes through frame, warm fade to memory world", "1400 ms", "InOutCubic", "No", "Canvas; camera; UI", "Not interruptible after 300 ms; ends in SCR-WORLD-01", "300 ms warm fade to memory world, no camera push", "SFX-GP-020", "N/A", "P0", "procedural"),
    A("ANM-GP-015", "Memory anchor", "Anchor mini-action completes", "Anchor prop snaps to restored state, ring of local colour expands 160 px, marker turns from brass to bright teal", "700 ms", "OutBack mild", "No", "3D prop; VFX; UI", "Ends restored; required anchors unlock final focus", "Static restored prop, teal marker and caption", "SFX-GP-021 / SFX-GP-022", "N/A", "P1", "procedural"),
    A("ANM-GP-016", "Optional Echo anchor", "Echo anchor inspected", "Small Keeper's knot unwinds into golden motes and a note card slides in", "800 ms", "OutCubic", "No", "3D prop; VFX; UI", "Not interruptible; ends claimed", "Static note card and +10 Chroma label", "SFX-GP-018", "HAP-008", "P1", "procedural", "AST-VFX-011"),
    A("ANM-GP-017", "Memory focus", "Final memory beat triggered", "Warm ribbon of seven hue beads spirals from scene into Elio's journal spool", "600 ms", "OutCubic", "No", "VFX; UI", "Not interruptible; ends thread claimed", "Static spool fills and 'Memory Thread collected' caption", "SFX-GP-017", "HAP-007", "P0", "procedural", "AST-VFX-008"),
    A("ANM-GP-018", "Rift chain", "Rift group fully restored in order", "Grey tendrils retract to source and amber chain line locks with a small click", "450 ms", "OutCubic", "No", "Canvas; VFX", "Ends locked", "Tendrils disappear instantly, static amber chain line", "SFX-GP-023", "N/A", "P1", "procedural"),
    A("ANM-GP-019", "Tutorial prompt", "Tutorial step active", "Tutorial hand and stitched arrow bob 8 px toward the target every 900 ms", "900 ms", "InOutSine", "Yes", "UI", "Next step replaces immediately", "Static arrow and hand, no bob", "N/A", "N/A", "P2", "procedural"),
    A("ANM-GP-020", "Journal open", "Journal opened", "Journal page opens with a soft page-turn and thread spools settle", "260 ms", "OutCubic", "No", "UI", "Reverse on close", "Instant page display", "SFX-UI-003", "N/A", "P2", "procedural"),

    A("ANM-ENV-001", "Studio far layer", "Studio hub active", "Very slow cloud drift and window-light shimmer on back wall at parallax 0.15", "16000 ms", "Linear", "Yes", "2D parallax", "Pauses when popup or pause overlay opens", "Static layer, no drift or shimmer", "N/A", "N/A", "P3", "procedural"),
    A("ANM-ENV-002", "Studio mid layer", "Studio hub active", "Dust motes and gentle hanging-bottle glints on shelf at parallax 0.40", "12000 ms", "Linear", "Yes", "2D parallax", "Pauses when popup or pause overlay opens", "Static layer", "N/A", "N/A", "P3", "procedural"),
    A("ANM-ENV-003", "Studio near layer", "Studio hub active", "Soft lamp glow breathing and rug fringe sway at parallax 0.80", "10000 ms", "InOutSine", "Yes", "2D parallax", "Pauses when popup or pause overlay opens", "Static layer", "N/A", "N/A", "P3", "procedural"),
    A("ANM-ENV-004", "Studio foreground", "Studio hub active", "Hanging lamp sways +-1.5 degrees and ivy tips drift at parallax 1.20, opacity 70% at edges", "8000 ms", "InOutSine", "Yes", "2D foreground", "Pauses when popup or pause overlay opens", "Static foreground at 70% opacity", "N/A", "N/A", "P3", "procedural"),
    A("ANM-ENV-005", "Harbor far layer", "Chapter 1 memory world active", "Cloud drift across dawn sky and slow sun glow at parallax 0.15", "18000 ms", "Linear", "Yes", "2D parallax", "Pauses on pause overlay", "Static layer", "N/A", "N/A", "P3", "procedural"),
    A("ANM-ENV-006", "Harbor mid layer", "Chapter 1 memory world active", "Laundry and net pennants sway, chimney smoke curls at parallax 0.40", "12000 ms", "InOutSine", "Yes", "2D parallax", "Pauses on pause overlay", "Static layer", "N/A", "N/A", "P3", "procedural"),
    A("ANM-ENV-007", "Harbor near layer", "Chapter 1 memory world active", "Skiff bobs 4 px, mooring rope sways, water-edge glints at parallax 0.80", "9000 ms", "InOutSine", "Yes", "2D parallax", "Pauses on pause overlay", "Static layer", "N/A", "N/A", "P3", "procedural"),
    A("ANM-ENV-008", "Harbor foreground", "Chapter 1 memory world active", "Gulls drift across upper corners, sea-grass sways at parallax 1.20, centre transparent", "10000 ms", "Linear", "Yes", "2D foreground", "Pauses on pause overlay", "Static foreground", "N/A", "N/A", "P3", "procedural"),
    A("ANM-ENV-009", "Glasshouse far layer", "Chapter 2 memory world active", "Sun glare slides across glass roof ribs at parallax 0.15", "15000 ms", "Linear", "Yes", "2D parallax", "Pauses on pause overlay", "Static layer", "N/A", "N/A", "P3", "procedural"),
    A("ANM-ENV-010", "Glasshouse mid layer", "Chapter 2 memory world active", "Lemon leaves and hanging pots sway at parallax 0.40", "11000 ms", "InOutSine", "Yes", "2D parallax", "Pauses on pause overlay", "Static layer", "N/A", "N/A", "P3", "procedural"),
    A("ANM-ENV-011", "Glasshouse near layer", "Chapter 2 memory world active", "Watering-can glint and drifting pollen along path at parallax 0.80", "10000 ms", "InOutSine", "Yes", "2D parallax", "Pauses on pause overlay", "Static layer", "N/A", "N/A", "P3", "procedural"),
    A("ANM-ENV-012", "Glasshouse foreground", "Chapter 2 memory world active", "Hanging vines drift and golden pollen falls at parallax 1.20, centre transparent", "9000 ms", "Linear", "Yes", "2D foreground", "Pauses on pause overlay", "Static foreground", "N/A", "N/A", "P3", "procedural"),
    A("ANM-ENV-013", "Keeper's Studio far layer", "Chapter 3 memory world active", "Pinned sketches flutter softly in window light at parallax 0.15", "14000 ms", "InOutSine", "Yes", "2D parallax", "Pauses on pause overlay", "Static layer", "N/A", "N/A", "P3", "procedural"),
    A("ANM-ENV-014", "Keeper's Studio mid layer", "Chapter 3 memory world active", "Hanging aprons sway and paint-jar glints at parallax 0.40", "12000 ms", "InOutSine", "Yes", "2D parallax", "Pauses on pause overlay", "Static layer", "N/A", "N/A", "P3", "procedural"),
    A("ANM-ENV-015", "Keeper's Studio near layer", "Chapter 3 memory world active", "Dust in the open doorway drifts and rug fringe lifts at parallax 0.80", "10000 ms", "Linear", "Yes", "2D parallax", "Pauses on pause overlay", "Static layer", "N/A", "N/A", "P3", "procedural"),
    A("ANM-ENV-016", "Keeper's Studio foreground", "Chapter 3 memory world active", "Hanging brushes sway and paper sheets flutter at parallax 1.20, centre transparent", "8000 ms", "InOutSine", "Yes", "2D foreground", "Pauses on pause overlay", "Static foreground", "N/A", "N/A", "P3", "procedural"),
    A("ANM-ENV-017", "Last Kitchen far layer", "Chapter 4 memory world active", "Stars twinkle softly and last sun band shimmers on sea at parallax 0.15", "17000 ms", "InOutSine", "Yes", "2D parallax", "Pauses on pause overlay", "Static layer", "N/A", "N/A", "P3", "procedural"),
    A("ANM-ENV-018", "Last Kitchen mid layer", "Chapter 4 memory world active", "Painted door seam breathes with warm light, kettle steam rises at parallax 0.40", "11000 ms", "InOutSine", "Yes", "2D parallax", "Pauses on pause overlay", "Static layer", "N/A", "N/A", "P3", "procedural"),
    A("ANM-ENV-019", "Last Kitchen near layer", "Chapter 4 memory world active", "Teacup steam and curtain hem sway at parallax 0.80", "9000 ms", "InOutSine", "Yes", "2D parallax", "Pauses on pause overlay", "Static layer", "N/A", "N/A", "P3", "procedural"),
    A("ANM-ENV-020", "Last Kitchen foreground", "Chapter 4 memory world active", "Foreground curtain and floating dust drift at parallax 1.20, centre transparent", "9000 ms", "Linear", "Yes", "2D foreground", "Pauses on pause overlay", "Static foreground", "N/A", "N/A", "P3", "procedural"),

    A("ANM-FX-001", "Dust sweep VFX", "Clean stroke applies", "8-frame dust-sweep flipbook at 12 fps, last frame fades to transparent", "667 ms", "Linear frame", "No", "VFX sheet", "Restarts at frame 0 for a new stroke", "Static dust puff sprite for 180 ms", "SFX-GP-001", "HAP-001", "P1", "vfx_sheet", "AST-VFX-001"),
    A("ANM-FX-002", "Mend glow VFX", "Correct weave patch snaps", "8-frame golden stitch glow flipbook at 12 fps", "667 ms", "Linear frame", "No", "VFX sheet", "New snap restarts at frame 0", "Static stitch glow sprite", "SFX-GP-004", "HAP-002", "P1", "vfx_sheet", "AST-VFX-002"),
    A("ANM-FX-003", "Scrape flecks VFX", "Overpaint stroke removed", "6-frame overpaint fleck flipbook at 12 fps", "500 ms", "Linear frame", "No", "VFX sheet", "Restarts for each stroke", "Static fleck sprite at 150 ms", "SFX-GP-005", "N/A", "P1", "vfx_sheet", "AST-VFX-003"),
    A("ANM-FX-004", "Pigment drop VFX", "Vial poured into well", "6-frame pigment drop ripple flipbook at 12 fps", "500 ms", "Linear frame", "No", "VFX sheet", "New pour restarts at frame 0", "Instant colour update, no ripple", "SFX-GP-008", "N/A", "P2", "vfx_sheet", "AST-VFX-004"),
    A("ANM-FX-005", "Mix swirl VFX", "Mix pressed", "8-frame mix swirl flipbook at 12 fps layered over the well", "667 ms", "Linear frame", "No", "VFX sheet", "Ends before result card flips", "Well colour crossfades in 160 ms", "SFX-GP-009", "HAP-003", "P1", "vfx_sheet", "AST-VFX-005"),
    A("ANM-FX-006", "Paint bloom VFX", "Paint fill reaches 100%", "8-frame paint bloom flipbook at 12 fps under the bay mask", "667 ms", "Linear frame", "No", "VFX sheet", "Restarts for next bay", "Instant fill plus outline pulse", "SFX-GP-013", "N/A", "P1", "vfx_sheet", "AST-VFX-006"),
    A("ANM-FX-007", "Bay restore burst VFX", "Bay restored", "8-frame petal-and-spark burst at 12 fps, colours peak in frames 3-5, fades by frame 8", "667 ms", "Linear frame", "No", "VFX sheet", "New bay restore can overlap up to 3 pooled instances", "Static gold outline, check seal and colour card", "SFX-GP-014", "HAP-004", "P0", "vfx_sheet", "AST-VFX-007"),
    A("ANM-FX-008", "Memory thread VFX", "Memory thread claimed", "8-frame seven-hue thread ribbon flipbook at 12 fps", "667 ms", "Linear frame", "No", "VFX sheet", "Cannot be interrupted; ends on spool", "Spool fills instantly with text caption", "SFX-GP-017", "HAP-007", "P0", "vfx_sheet", "AST-VFX-008"),
]


def sfx_outputs():
    rows = []
    for sid, name, variants, desc, length_ms, pitch, prio, group, target, vis in SFX:
        for v in range(1, variants + 1):
            variation = f"variant {v} of {variants}; keep the core character identical, change micro-timing and pitch by 2-4%"
            prompt = (f"Audio SFX asset, {length_ms} ms one-shot, mix group {group}, priority {prio}: {desc}. "
                      f"Target moment: {target}. Pitch/frequency: {pitch}; {variation}. "
                      f"Envelope: fast soft attack, clean release before {length_ms} ms, no clipping. Loudness: -16 LUFS integrated programme target, peak below -1 dBTP. "
                      f"Style: warm hand-made storybook textures, felt, wood, glass, linen and paper; no harsh buzzer, no alarm, no voice unless explicitly a character breath/hum, no copyrighted melody, no gambling or slot-like sounds. WAV 48 kHz 24-bit source, mono for SFX.")
            rows.append({"output_id": f"{sid}-v{v}", "base_id": sid, "name": f"{name} — variant {v}", "type": "SFX",
                         "spec": f"{length_ms} ms WAV, 48 kHz, mono, {variants} variants total",
                         "used_in": f"{sid} / {target}", "state": f"v{v}", "prompt": prompt,
                         "avoid": "harsh alarm, buzzer, clipping, voice unless specified, copyrighted melody, existing game sound, slot-machine or coin-burst cliché, watermark",
                         "acceptance": f"{length_ms} ms +/-10%; peak below -1 dBTP; variant differs subtly without changing meaning; no harsh tones; loops none."})
    return rows


def music_outputs():
    rows = []
    for fam in MUSIC:
        for mid, name, desc in fam["outputs"]:
            prompt = (f"Music asset, {fam['length_s']} s, {fam['bpm']} BPM, {fam['key']}, {fam['loop']}; fade {fam['fade']}. {desc} "
                      f"Intended moment: {fam['when']}. Mood: {fam['mood']}. Instrumentation is acoustic-felt storybook: felt piano, celesta, glass harmonica, nylon guitar, warm strings and soft brush percussion as fits the cue. "
                      f"Structure keeps the midrange clear for SFX and dialogue-free story beats; loudness -16 LUFS integrated, true peak below -1 dBTP. "
                      f"No vocals with lyrics, no harsh percussion, no copyrighted melody, no existing game music, no watermark. Deliver WAV 48 kHz 24-bit stereo source and platform-compressed OGG build.")
            rows.append({"output_id": mid, "base_id": fam["family"], "name": name, "type": "Music",
                         "spec": f"{fam['length_s']} s WAV 48 kHz stereo, {fam['bpm']} BPM, {fam['key']}, {fam['loop']}",
                         "used_in": fam["when"], "state": "Loop" if fam["family"] != "MUS-006" else "One-shot",
                         "prompt": prompt,
                         "avoid": "lyrics, harsh percussion, dramatic horror stings, copyrighted melody, existing game music, clipping, watermark",
                         "acceptance": f"length {fam['length_s']} s +/-0.5 s; {fam['bpm']} BPM; seamless loop seam or clean one-shot tail; -16 LUFS +/-1 LU, peak below -1 dBTP; no vocals or clipping."})
    return rows

if __name__ == "__main__":
    print("sfx bases", len(SFX), "sfx outputs", len(sfx_outputs()), "music outputs", len(music_outputs()), "anims", len(ANIMATIONS), "haptics", len(HAPTICS))
