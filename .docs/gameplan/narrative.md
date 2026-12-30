# Narrative and World

Owner: `modules/narrative-and-world.md`. Story text is delivered in `SCR-PREVIEW-01` (memory-echo card before a painting), `SCR-WORLD-01` / `SCR-STORY-01` (memory beat after the Memory Focus), `SCR-CHOICE-01` and `SCR-ENDING-01`. Every beat is skippable, re-readable in `SCR-THREAD-01`, and stored in `story.*` localization keys. All beats are at most two short lines. Echo notes and Mystery Box answers resolve in `data/paintings.json` and this file.

## 1. Premise, role, tone and world rules

- **Premise:** Elio Vell, a 19-year-old apprentice painter, inherits the abandoned Vell Atelier on Lamplight Lane after his grandmother **Maren Vell** — the town's quiet restorer, secretly known as **The Keeper of Memories** — vanished twelve years ago. In the studio he finds 24 damaged paintings and a note: *"Start with the sea."* Restoring the first canvas, *Harbor at Low Tide*, does the impossible: the tide moves, a child waves from the quay, and Elio can step through the frame into the memory the painting kept.
- **Player role:** Elio, apprentice restorer and accidental Keeper. He is not a fighter, detective with a gun, or chosen one; he is a careful listener with a brush. His gift, **Colour Sense**, lets him read the memory echo left in a damaged bay.
- **Tone:** warm, curious, gently wistful, family-friendly. Grief is treated with tenderness and never as horror. The Colourless is an erasure born of refused grief, not a demon; Wren is not a villain. Humour comes from Mosskin's shyness, Nia's chalk-counted certainties and Elio's running argument with a stubborn pigment bottle.
- **Setting:** Vell Atelier, a tall narrow studio on Lamplight Lane in the hill town of **Brackenby**; and the memory worlds inside the paintings — the Harbor Quay, the Glasshouse Garden, the Keeper's Studio Memory and the Last Kitchen by the Sea. The studio exists in a gentle present; the memories hold the town's last century.
- **World rules (hard canon):**
  1. A painting made by a Keeper with **memory pigments** and sealed with a **Keeper's Knot** can hold a preserved moment: a *memory world*. The people inside are echoes of real people, not puppets; they can speak, remember and choose small kindnesses.
  2. Damage to the painting is damage to the memory: **grime** is forgotten detail, a **tear** is a break in continuity, **overpaint** is a protective or frightened cover, and **faded colour** is lost feeling. Restoring the bay restores the memory's ability to hold together.
  3. The **Colourless** cannot create. It only removes and replaces with blank grey. It spreads faster through old grief that was never tended.
  4. **Colour Sense** lets Elio read a Memory Echo only after grime/overpaint is cleared; the colours themselves are ordinary physical pigments, and anyone can learn the recipes. The magic is in the keeping, not in exclusivity.
  5. Elio can enter a restored memory as a witness and helper; he cannot alter what happened. He can restore its anchors so the memory can be revisited.
  6. A Keeper who paints themselves into a painting becomes its **lock**: the memory cannot be consumed while the Keeper stays. Maren painted herself into the final family memory, *Elio, Age Seven*, to keep the Colourless from taking the morning Elio learned he was loved.
  7. **Chroma** is the visible glow released when a memory is restored; Elio uses it to restore the studio itself. Chroma is not money and cannot be bought.
  8. **Keepsake Threads** are fragments of the moments Maren chose to keep safe outside the main canvases. Four survive: the Dock Bell Clapper, the Compass Needle, Wren's Brass Thimble and the Feathered Bookmark. Together with the four Marginalia, they show Elio a third way to repaint the final lock as a shared door.

## 2. Cast

| Character ID | Name | Role / function | Want / flaw / change | Personality | Visual description | Signature behaviour | Signature sound |
|---|---|---|---|---|---|---|---|
| `CH-01` | **Elio Vell** | Player character; apprentice restorer; grandson of Maren | Wants to understand why his grandmother vanished and prove he belongs in her studio; flaw: believes love means keeping everything exactly as it was; change: learns memories are tended and shared, not owned — he can open the door, keep it, or repaint it with room for others | Kind, observant, dryly funny when nervous, stubborn with a brush | 19, lean, tousled chestnut hair, cream rolled-sleeve shirt, indigo paint-flecked apron, pencil behind one ear, warm brown eyes | Hums while thinking; wipes paint from his thumb on his apron before speaking | `SFX-CH-001` two-note D4–F#4 hum, `SFX-CH-002` soft surprised breath |
| `CH-02` | **Maren Vell** | The Keeper of Memories; Elio's grandmother; the disappeared painter | Wants to protect Elio and the final family memory; flaw: carried the whole town's grief alone and decided for others what they could bear; change: learns to trust Elio and share the keeping | Warm, wry, patient, private; tired in the way of someone who has held too much for too long | 70s, silver braid over one shoulder, ochre cardigan, deep violet shawl, paint-stained fingers, gentle tired eyes | Touches a doorframe twice before entering; tilts her head when listening | `SFX-CH-003` warm low chuckle; felt-piano phrase in MUS-004 and MUS-008 |
| `CH-03` | **Wren** | Maren's former apprentice; source of the Colourless; memory-world figure | Wants to erase their grief after losing their family; flaw: believes forgetting is the only mercy and that keeping pain is cruelty; change: accepts that grief can be given a place to rest instead of being erased — in Ending C their apron regains colour | Guarded, sharp, exhausted, quietly kind under the armour | Mid-20s, cropped dark hair, grey apron fading into unpainted canvas at the edges, dry brush always in hand, wary eyes | Scrapes a dry brush against their palm when anxious; turns away before speaking | `SFX-CH-004` dry brush scrape |
| `CH-04` | **Nia** | Child of the Harbor memory; recurring guide inside memory worlds | Wants her father's lighthouse lamp to stay lit and her promise to be remembered; flaw: thinks forgetting a promise means she failed; change: learns a promise can be repainted and shared | Bright, literal, brave, bossy in a friendly way; counts things on her fingers | 10, dark braided hair, yellow raincoat, small brass bell at the collar, mud-flecked boots | Counts chalk marks with one finger; waves with whole arm | `SFX-CH-005` small brass bell with a distant gull |
| `CH-05` | **Mosskin** | Gentle guardian of the Sleeping Wood memory | Wants the wood to stay asleep and safe; flaw: assumes every visitor will tear the green; change: trusts Elio after the rent is mended and opens the path to the deeper memory | Shy, curious, deeply polite, fond of small flowers; speaks in short gentle sentences | Round bark-and-fern body, short moss antlers dotted with white flowers, lantern-like eyes, leafy tail, 1.9 m long | Peeks from behind a tree, antler flowers bouncing; bows with a leafy rustle | `SFX-CH-006` wood creak with leafy rustle |

**Memory figures (not main cast, no separate model):** Odile (the singer in *The Unfinished Portrait*, Maren's sister who asked to be painted quiet), the Dancer in *The Dancer in the Blue Hour*, the Cartographer, and the townspeople of the Winter Market. They appear as 2D painted figures inside memory-world overlays and speak only within their painting's second beat.

## 3. Story arc

| Story ID | Beat | Level range / chapter | What changes in the game world | Emotional purpose |
|---|---|---|---|---|
| `ARC-01` | **Hook — The dusty door** | `STB-001`..`STB-013`; Chapter 1 | Elio restores Harbor at Low Tide, the Portrait, the Sleeping Wood, the Quiet City, the Lighthouse and the Keeper's First Door; the first five studio zones begin to wake; Maren's voice says there is still time | Curiosity and wonder: paintings are doors; the studio is worth saving |
| `ARC-02` | **Rising action — The Colour Laboratory** | `STB-014`..`STB-025`, `STB-050`; Chapter 2 | Pale/Deep tones and bleed clues; the town's memories of Maren as a quiet keeper; the first grey handprint; the Colour Laboratory bench returns | Deepening mystery and competence; Maren looks less like a victim and more like someone who carried too much |
| `ARC-03` | **Midpoint twist — The Keeper's Apprentice** | `STB-026`..`STB-037`, `STB-051`; Chapter 3 | Double-wash and hidden layers; Elio discovers his own forgotten childhood painting; Wren is revealed as Maren's apprentice whose refused grief became the Colourless; the hidden alcove and the last canvas are named | Reframes the Colourless from monster to wound; raises the stakes from “restore paintings” to “what should be kept?” |
| `ARC-04` | **Complication — The Colourless** | `STB-038`..`STB-047`, `STB-052`; Chapter 4.01–04.05 | Rift chains show how erasure spreads; Wren's plea and Maren's apology; the garden where Elio laughed as a child; the wall opens onto the last canvas | Empathy for Wren and Maren; Elio's determination to restore the last memory without repeating Maren's mistake |
| `ARC-05` | **Climax — Elio, Age Seven** | `STB-048`, `STB-049`, `STB-053`; LVL-04-06 | Every mechanic combines in the final nine-bay painting; Maren explains she painted herself into the final family memory as its lock; the final choice opens on `SCR-CHOICE-01` | Awe, grief and agency: the player chooses what keeping means |
| `ARC-06` | **Resolution and epilogue — A door with handles** | `STB-054`..`STB-057`; endings and credits | Ending A brings Maren home and lets the sanctuary dim; Ending B leaves her as the lock and Elio becomes Keeper; Ending C repaints the lock as a shared door with room for Wren; the studio shutters open in every ending | Warm, earned closure; every ending respects Maren's sacrifice and Elio's growth |

## 4. Story delivery

**Rules applied:** every beat is two short lines maximum, skippable via an always-visible Skip button, stored under `story.stb_<NNN>.line_1` / `line_2`, and replayable from `SCR-THREAD-01`. “A” beats appear on the painting's preview / memory-echo card; “B” beats appear inside the memory world after the Memory Focus. No beat is timed, auto-advanced or used to pressure the player.

| Story beat ID | Level or screen | Character / line | Exact text (max 2 short lines) | Skippable? | Emotional purpose | Difficulty pairing |
|---|---|---|---|---|---|---|
| `STB-001` | `SCR-STUDIO-01` (Chapter 1 opening) | NARRATOR | Vell Atelier has waited twelve years for a hand. / The dust moves aside for Elio. | Yes | Hook; quiet wonder | Before LVL-01-01 (Tutorial) |
| `STB-002` | `SCR-PREVIEW-01` — LVL-01-01 | ELIO | A harbor with no boats. / No — the boats are there, under the grey. | Yes | Curiosity; first clue that damage hides, not destroys | Tutorial |
| `STB-003` | `SCR-WORLD-01` — LVL-01-01 | NIA | You brought the sun back! / Papa said the tide only forgets when nobody looks. | Yes | First living memory; warmth | After Tutorial |
| `STB-004` | `SCR-PREVIEW-01` — LVL-01-02 | ELIO | Someone painted over her face. / Why would Grandmother hide a person she loved? | Yes | Mystery; empathy | Easy — overpaint new |
| `STB-005` | `SCR-WORLD-01` — LVL-01-02 | ODILE | I asked Maren to make me quiet. / She painted my song instead, so I could choose when to hear it. | Yes | Maren as Keeper; consent and care | After overpaint tutorial |
| `STB-006` | `SCR-PREVIEW-01` — LVL-01-03 | ELIO | The trees are torn straight through. / Something curled up in the middle and stayed. | Yes | Gentle protectiveness | Easy relief — weave new |
| `STB-007` | `SCR-WORLD-01` — LVL-01-03 | MOSSKIN | You mended the green. / I will keep the path open for you, small painter. | Yes | Relatedness; guardianship | After weave tutorial |
| `STB-008` | `SCR-PREVIEW-01` — LVL-01-04 | ELIO | A whole city, hushed in one colour. / Where did all the noise go? | Yes | Mystery; scale of loss | Medium — combined |
| `STB-009` | `SCR-WORLD-01` — LVL-01-04 | NARRATOR | The bell tower rings once. / For a breath, the streets remember their names. | Yes | Awe; restoration as return | After combined painting |
| `STB-010` | `SCR-PREVIEW-01` — LVL-01-05 | ELIO | Seven chalk marks by the lamp. / Someone counted the nights her father came home. | Yes | Empathy; small human detail | Medium — bleed clue new |
| `STB-011` | `SCR-WORLD-01` — LVL-01-05 | NIA | I thought I forgot the promise. / I only forgot where I painted it. | Yes | Hope; memory can be recovered | After bleed clue |
| `STB-012` | `SCR-PREVIEW-01` — LVL-01-06 | ELIO | The grey reaches the doorframe. / Grandmother's note says to open the door she painted for me. | Yes | Urgency without panic; trust | Chapter 1 finale |
| `STB-013` | `SCR-WORLD-01` — LVL-01-06 | MAREN (voice) | If you are reading this, the colours still answer you. / Good. Then there is still time. | Yes | Relatedness; Maren is alive in some way | After Chapter 1 finale |
| `STB-014` | `SCR-PREVIEW-01` — LVL-02-01 | ELIO | Frost on the orchard, but the peaches are glowing. / Grandmother always said a peach needs both sun and patience. | Yes | Warm childhood memory; tone as feeling | Tutorial+ — tones new |
| `STB-015` | `SCR-WORLD-01` — LVL-02-01 | NIA | You remembered the pale ones! / They taste like the morning before school. | Yes | Playful warmth; sensory memory | After tone tutorial |
| `STB-016` | `SCR-PREVIEW-01` — LVL-02-02 | ELIO | The letters are bleeding into each other. / Every ink stain points to a neighbour. | Yes | Curiosity; clue as story | Medium — bleed chain |
| `STB-017` | `SCR-WORLD-01` — LVL-02-02 | NARRATOR | A hundred letters, all addressed to someone who needed to be remembered. / The last one is addressed to Elio. | Yes | Turning point: Maren left this for him | After bleed chain |
| `STB-018` | `SCR-PREVIEW-01` — LVL-02-03 | ELIO | Two blues, one claim. / One of them must be hiding under that overpaint. | Yes | Curiosity; critical reading | Medium relief — conflict clue |
| `STB-019` | `SCR-WORLD-01` — LVL-02-03 | DANCER | Paint me the hour after the music stops. / That is when I was happiest. | Yes | Quiet beauty; memory of stillness | After conflict clue |
| `STB-020` | `SCR-PREVIEW-01` — LVL-02-04 | ELIO | A glasshouse full of lemons and a child's height marks. / The leaves are hiding the next colour. | Yes | Anticipation; family warmth | Medium — three-vial bleed |
| `STB-021` | `SCR-WORLD-01` — LVL-02-04 | NIA | Mama said I grew a whole hand that summer. / You grew too, Elio. You just forgot to mark it. | Yes | Bittersweet; time passing | After three-vial painting |
| `STB-022` | `SCR-PREVIEW-01` — LVL-02-05 | ELIO | This map has a country with no border. / The compass needle keeps turning to the studio. | Yes | Mystery deepens; the map points home | Hard — map clue; KT-02 |
| `STB-023` | `SCR-WORLD-01` — LVL-02-05 | NARRATOR | A country inside the last canvas. / Maren left no legend, only an open gate. | Yes | Wonder; the final painting is named obliquely | After hard painting |
| `STB-024` | `SCR-PREVIEW-01` — LVL-02-06 | ELIO | A grey handprint on the inside of the glass. / It is small. It is asking to be let in. | Yes | Unease without horror; empathy for the Colourless | Chapter 2 finale |
| `STB-025` | `SCR-STORY-01` — LVL-02-06 | MAREN (voice) | The Colourless is not a monster, Elio. / It is what happens when grief is told to stay outside. | Yes | Reframes the antagonist with compassion | After Chapter 2 finale |
| `STB-026` | `SCR-PREVIEW-01` — LVL-03-01 | ELIO | A wedding table set for nobody. / Two colours in every cup. | Yes | Melancholy and curiosity | Tutorial+ — double-wash new |
| `STB-027` | `SCR-WORLD-01` — LVL-03-01 | MAREN (memory) | It was never painted because I could not decide which day to keep. / So I kept both: the leaving and the staying. | Yes | Empathy for Maren's impossible choices | After double-wash tutorial |
| `STB-028` | `SCR-PREVIEW-01` — LVL-03-02 | ELIO | A child's birds, covered by a careful grey sky. / This looks like my brushwork. | Yes | Recognition; personal stake | Medium — overpaint + glaze |
| `STB-029` | `SCR-WORLD-01` — LVL-03-02 | NARRATOR | In the corner of one wing: a small painted E. / Elio remembers the summer he stopped believing doors could open. | Yes | Personal history; foreshadows the final canvas | After double-wash painting |
| `STB-030` | `SCR-PREVIEW-01` — LVL-03-03 | ELIO | Three stalls share one clue. / The baker, the lantern-maker, the woman selling stars. | Yes | Community; shared memory | Medium relief — shared clue |
| `STB-031` | `SCR-WORLD-01` — LVL-03-03 | NIA | Everyone brought one memory to keep warm. / Grandmother sat up all night painting them home. | Yes | Gratitude; Maren's quiet heroism | After shared-clue painting |
| `STB-032` | `SCR-PREVIEW-01` — LVL-03-04 | ELIO | An apprentice stands at Grandmother's bench. / She is painting the door, and she is crying. | Yes | Mystery; empathy for a stranger | Hard — full double-wash; KT-03 |
| `STB-033` | `SCR-WORLD-01` — LVL-03-04 | WREN | I asked her to burn my grief. / She refused. She said it was the last thing I still owned. | Yes | Midpoint twist: the Colourless has a human origin | After hard painting |
| `STB-034` | `SCR-PREVIEW-01` — LVL-03-05 | ELIO | Two doors in one house. / The second one has no handle — only a keyhole shaped like a brush. | Yes | Anticipation; the hidden canvas | Hard — hidden clue |
| `STB-035` | `SCR-WORLD-01` — LVL-03-05 | NARRATOR | Behind the false wall, a fresh canvas waits. / On the stretcher, in Maren's hand: 'For Elio, when he is ready.' | Yes | Wonder and longing; Maren planned for him | After hard painting |
| `STB-036` | `SCR-PREVIEW-01` — LVL-03-06 | ELIO | Wren's face is all grey now. / Only her brush still holds colour. | Yes | Sorrow; the cost of refused grief | Chapter 3 finale |
| `STB-037` | `SCR-STORY-01` — LVL-03-06 | WREN | She kept the memory I begged her to burn. / I turned the empty place into something that eats. | Yes | Tragic understanding; no cartoon villainy | After Chapter 3 finale |
| `STB-038` | `SCR-PREVIEW-01` — LVL-04-01 | ELIO | The sea is unpainted, but the little boat is still folded. / Someone kept it from sinking. | Yes | Determination; small hope | Tutorial+ — rifts new |
| `STB-039` | `SCR-WORLD-01` — LVL-04-01 | NIA | The grey tide is only tired water. / If we paint the source, the rest can remember. | Yes | Hope; rules of the Colourless made gentle | After rift tutorial |
| `STB-040` | `SCR-PREVIEW-01` — LVL-04-02 | ELIO | An archive where every book is closed. / The feathered bookmark marks Wren's handwriting. | Yes | Curiosity; compassion for Wren | Hard — two rift chains; KT-04 |
| `STB-041` | `SCR-WORLD-01` — LVL-04-02 | WREN | I wrote 'let me forget' a thousand times. / She wrote back once: 'Let me remember with you.' | Yes | Grief acknowledged; Maren's answer | After hard painting |
| `STB-042` | `SCR-PREVIEW-01` — LVL-04-03 | ELIO | A woman waits at a table set for two. / The tea has gone cold, then warm, then cold again. | Yes | Empathy; Maren's own loss | Hard relief — rift + glaze |
| `STB-043` | `SCR-WORLD-01` — LVL-04-03 | MAREN (memory) | I kept the whole town's memories and missed one supper with my own child. / I am sorry, Elio. I thought keeping was the same as loving. | Yes | Maren's flaw named; reconciliation begins | After hard painting |
| `STB-044` | `SCR-PREVIEW-01` — LVL-04-04 | ELIO | Snow over a garden that has not given up. / A child's mitten points to a half-built lantern. | Yes | Tender anticipation | Hard — pale rift chain |
| `STB-045` | `SCR-WORLD-01` — LVL-04-04 | NIA | You laughed here. I heard it through the paint. / It is still a good sound, Elio. | Yes | Comfort before the finale | After hard painting |
| `STB-046` | `SCR-PREVIEW-01` — LVL-04-05 | ELIO | The door in the wall is wet with new paint. / Two fingerprints: Grandmother's and someone small. | Yes | Awe; the final painting is near | Hard — complex rift + glaze |
| `STB-047` | `SCR-WORLD-01` — LVL-04-05 | NARRATOR | The hidden alcove opens. / A portrait of Elio at seven looks back, and the painted door behind him is open. | Yes | Revelation image; quiet wonder | After hard painting |
| `STB-048` | `SCR-PREVIEW-01` — LVL-04-06 | ELIO | The last canvas. / Grandmother, Elio, a kitchen table, and all seven colours. | Yes | Reverence; personal stakes peak | Finale — Expert |
| `STB-049` | `SCR-WORLD-01` — LVL-04-06 | MAREN | I did not disappear, Elio. / I painted myself into the lock so the Colourless could not take our last morning. | Yes | The truth; love and sacrifice | After final painting |
| `STB-050` | `SCR-STUDIO-01` (Chapter 2 opening) | ELIO | The Colour Laboratory wakes at a touch. / Pale, deep — Grandmother mixed feelings, not just colours. | Yes | New chapter wonder; tone theme | After LVL-01-06; before LVL-02-01 |
| `STB-051` | `SCR-STUDIO-01` (Chapter 3 opening) | ELIO | A second coat changes everything. / First the undercoat, then the glaze — like a truth and how we tell it. | Yes | Reflective mastery; double-wash theme | After LVL-02-06; before LVL-03-01 |
| `STB-052` | `SCR-STUDIO-01` (Chapter 4 opening) | ELIO | The Rift Lens shows thin grey rivers between the colours. / Restore the source first, then follow the arrow. | Yes | Determination; rifts understood | After LVL-03-06; before LVL-04-01 |
| `STB-053` | `SCR-CHOICE-01` | MAREN | You can open the door and bring me home, or leave me to keep it shut. / And if you found every keepsake, there may be a third brushstroke. | Yes | Autonomy; ending choice stated plainly | After LVL-04-06 memory |
| `STB-054` | `SCR-ENDING-01` — Ending A | NARRATOR | Elio turns the painted handle. Maren steps out, paint on her sleeves. / The sanctuary dims, but her hand is warm. | Yes | Bittersweet homecoming; letting the magic rest | Ending A |
| `STB-055` | `SCR-ENDING-01` — Ending B | NARRATOR | Elio leaves the door closed and hangs a new sign: Keeper. / Every week he brings fresh pigment and tells her about the world. | Yes | Legacy; love expressed as care | Ending B |
| `STB-056` | `SCR-ENDING-01` — Ending C | ELIO then MAREN | We do not have to choose who carries it alone. Paint the door with two handles. / Two keys. One memory. Wren, there is room for your grief at this table too. | Yes | Shared burden; reconciliation and community | Ending C (KT-01..04 + LVL-X-01..04) |
| `STB-057` | `SCR-ENDING-01` / credits | NARRATOR | Vell Atelier opens its shutters. / The paintings are still breathing, softly, like a house full of sleepers. | Yes | Warm closure; the studio lives | All endings |
| `STB-058` | `SCR-THREAD-01` — KT-01 reflection | ELIO | The dock bell clapper fits a bell that is gone. / Some things remain useful after their whole world changes. | Yes | Reflection on continuity after loss | After collecting KT-01 in LVL-01-04 |
| `STB-059` | `SCR-THREAD-01` — KT-02 reflection | ELIO | The compass needle points to the studio, not north. / Grandmother wanted me to find my way back here. | Yes | Reflection on home and guidance | After collecting KT-02 in LVL-02-05 |
| `STB-060` | `SCR-THREAD-01` — KT-03 reflection | ELIO | Wren's thimble has a dent on one side. / She held on longest right where it hurt. | Yes | Compassion for Wren | After collecting KT-03 in LVL-03-04 |
| `STB-061` | `SCR-THREAD-01` — KT-04 reflection | ELIO | The feathered bookmark is warm between the pages. / Wren asked to forget. Grandmother answered with a place to rest. | Yes | Understanding Wren and Maren; Ending C seed | After collecting KT-04 in LVL-04-02 |

**Optional Echo notes:** every painting except LVL-04-06 has one optional echo line stored in `data/paintings.json` under `echo` (27 notes). They are observational, never mandatory, never reveal a mystery-box answer before its chapter, and are read in `SCR-THREAD-01`. The 4 Keepsake paintings (LVL-01-04, LVL-02-05, LVL-03-04, LVL-04-02) award a Keepsake Thread and a reflection beat above.

## 5. Mystery boxes

| World / chapter | Mystery question | Planted at | Recalled at | Answered at |
|---|---|---|---|---|
| Chapter 1 — The Dust and the Door | “Why did Maren disappear, and what is the Colourless?” | `LVL-01-01` (`STB-003`; Nia says the tide forgets when nobody looks) | `LVL-01-06` (`STB-012`, `STB-013`; grey at the doorframe and Maren's note) | `LVL-04-06` (`STB-049`, Maren: she painted herself into the lock) and `STB-025` earlier for the nature of the Colourless |
| Chapter 2 — The Colour Laboratory | “What is the Colourless, and why is there a small grey handprint on the inside of the glass?” | `LVL-02-06` (`STB-024`, first grey handprint) | `LVL-03-04` (`STB-032`, `STB-033`, Wren's tears and refused grief) | `LVL-03-06` (`STB-037`, Wren: “I turned the empty place into something that eats”) and `LVL-04-02` (`STB-041`, Wren's plea) |
| Chapter 3 — The Keeper's Hand | “Who is the apprentice in the studio painting, and what did Maren keep behind the second door?” | `LVL-02-06` (the small handprint echoes an apprentice's presence) and `LVL-03-04` (`STB-032`, apprentice at the bench) | `LVL-03-05` (`STB-034`, the second door; `STB-035`, “For Elio, when he is ready”) | `LVL-03-06` (`STB-036`, `STB-037`, Wren named and the Colourless explained) |
| Chapter 4 — The Colourless | “What is the last memory Maren protects, and can Elio bring her back without destroying it?” | `LVL-03-05` (`STB-035`, the hidden fresh canvas) | `LVL-04-05` (`STB-046`, `STB-047`, the wall opens on Elio at seven) | `LVL-04-06` (`STB-049`, Maren explains the lock) and `STB-053`–`STB-056` (the three endings) |

## 6. How the world visibly changes

| Milestone | Visible world change | Story delivery |
|---|---|---|
| Start of game | Studio dusty, shutters half-closed, frames facing the wall, no restored paintings on the rail; Studio Morning MUS-001-A only | `STB-001` |
| Each painting completed | Its restored canvas hangs on the Studio Wall and in `SCR-JOURNAL-01`; small living details animate in the painting; a thread spool appears in the Keeper's cabinet once UP-08 is restored | `STB-...B` memory beat |
| LVL-01-03 / LVL-01-06 | Chapter 1 closing beat; Colour Laboratory tone bench and vial rack light up; LVL-X-01 appears on the Studio Wall | `STB-013`, `STB-050` |
| Chapter 2 midpoint / end | Family shelf and drying rack return (if bought); the grey handprint motif appears on the studio window; LVL-X-02 unlocks | `STB-024`, `STB-025`, `STB-051` |
| Chapter 3 mid / end | Keeper's cabinet, piano and reading nook return; the hidden alcove is revealed in the studio wall art; LVL-X-03 unlocks | `STB-035`, `STB-037`, `STB-052` |
| Chapter 4 approach / end | Memory map fills with threads; inner atelier door opens (UP-12); the whole studio is a living gallery; LVL-X-04 unlocks; Ending C paints Wren's apron edge in colour in the credits illustration | `STB-047`, `STB-049`, `STB-056` |
| Studio restorations | Each UP-01..12 overlay visibly changes one zone of the studio (`AST-ENV-021..032`); UP-09 adds MUS-001-B | Toast “Front window restored” and permanent ambient change |

## 7. Dialogue, localization and narrative state

- **String keys:** every line uses `story.stb_<NNN>.line_<1|2>` for beats, `lvl.<nnn>.title`, `lvl.<nnn>.clue.<bay>`, `lvl.<nnn>.echo`, `ui.*`, `tutorial.*`, `hint.*`, `ending.<a|b|c>.title`, `ending.<a|b|c>.body`. No story text is baked into images; the single exception is the approved game logo lockup (`AST-UI-024`).
- **Text constraints:** story lines are authored short (target ≤ 84 characters per line) and UI allows 35% expansion even though English is the only launch language. Fonts (Fraunces, Atkinson Hyperlegible) cover English and punctuation; no RTL language at launch.
- **State variables (saved):** `story_beats_seen` (set of `STB` IDs), `keepsake_threads` (set of `KT-01..04`), `marginalia_completed` (set of `LVL-X-01..04`), `ending_a_seen`, `ending_b_seen`, `ending_c_unlocked`, `ending_choice` (`END-A`/`END-B`/`END-C` or none), `tutorial_complete`, `gentle_guidance`.
- **Continuity rules:** a B beat is only shown after the painting's Memory Focus is claimed; an Echo note does not reveal a Mystery Box answer before the chapter that answers it; Keepsake reflection beats fire only once when the Keepsake is first collected and are re-readable from the Journal. No beat contradicts the world rules in §1.
- **Validation:** `tools/validate_package.py` checks 61 beats exist, every beat has ≤ 2 lines, every painting has two unique beats, every `STB` reference resolves, and every Mystery Box has all four fields populated. A localization key extraction test (`TC-NAR-004`) checks every displayed string resolves and no image asset except the logo contains text.

## 8. Endings (complete, no “bad” ending)

| Ending ID | Name | Availability | What Elio chooses | What happens | Thematic meaning |
|---|---|---|---|---|---|
| `END-A` | **Bring Maren Home** | Always available at `SCR-CHOICE-01` | Turns the painted handle from inside and brings Maren out | Maren returns to the studio, older and tired but alive. The memory worlds dim into beautiful, ordinary paintings; the Colourless loses its grip because the last morning is now remembered by living people. Elio reopens the studio as an ordinary restorer; Maren sits by the window and teaches him to listen. | Keeping can mean letting the magic rest; love embodied in a person, not a vault |
| `END-B` | **Keep the Door Painted** | Always available at `SCR-CHOICE-01` | Closes the door gently and takes up the Keeper's brush | Maren remains the lock of the final memory; the sanctuary survives and the Colourless cannot take it. Elio becomes the new Keeper of Vell Atelier, tending the gallery and visiting Maren through the canvas. The last image is Elio hanging a new sign: Keeper. | Keeping can mean carrying the work with care; legacy and commitment |
| `END-C` | **Paint a Shared Door** | Unlocked when `keepsake_threads` contains `KT-01..04` and all four Marginalia (`LVL-X-01..04`) are restored | Repaints the lock with two handles, using the Keepsake Threads as threads for the shared door | Maren can step out for ordinary evenings and return to tend the sanctuary; Wren's grey apron regains colour as their grief is given a place at the table; Elio, Maren and Wren share the keeping. The studio becomes a living gallery open to the town. | Memories are safest when tended together; rest, legacy and sharing are not mutually exclusive |

Ending C is never hinted as “the true ending” in store copy or UI beyond the honest in-game unlock note (“Shared Door unlocked” / “2 Keepsakes still hidden”); all three endings are equally complete, equally warm and equally valid (ethics rule 6: no guilt or over-promising). After any ending, `SCR-ENDING-01` offers chapter-select replay from the Journal without erasing unlocks; seeing all three endings adds a small “Three Doors” journal stamp.

## 9. Acceptance checklist

- [x] Every main character (5) has a want, flaw and change.
- [x] Every beat (61) maps to a level/screen, is skippable, and is max two short lines.
- [x] Every chapter's Mystery Box is planted, recalled and answered.
- [x] Story text uses localization keys, not baked art (single approved logo exception).
- [x] Characters have animation and sound references (`ANM-CHAR-001..021`, `SFX-CH-001..006`).
- [x] No guilt, shame, panic or horror beyond the 10+ audience; the Colourless and Wren are treated with empathy.
- [x] Endings are complete, warm and accessible; Ending C is earned by optional exploration, never payment or randomness.

**Compliance note:** This file satisfies `modules/narrative-and-world.md` at Standard depth. All 61 beats are original text written for this package; no external IP, quotes or copied lyrics are used. Spoiler-heavy reveals are kept out of store copy in `release-legal.md`.
