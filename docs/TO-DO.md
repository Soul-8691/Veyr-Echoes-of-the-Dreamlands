# Veyr: design to-do

What's left to decide and write before the design is complete. Programming is left out on purpose. Numbers like #226 are idea IDs in the [idea tracker](../design/ideas.json), and C21 is a conflict in the [conflict list](../design/conflicts.json). Work roughly from top to bottom: the earlier sections unblock the later ones.

Last updated 17 December 2026.

## 1. Clear up contradictions in the tracker

These approved ideas still disagree with later decisions. Fix each one in the tracker, either by editing the idea or by denying it.

- [ ] **Deny #208 (both cameras).** C20 chose third person with first person only for scanning (#249), but #208 is still marked approved.
- [ ] **Decide whether Rite of Shadow (#228) is kept.** It starts a dungeon in its Shadow World state, but C22 says dungeons have only one state. Either drop this rite or let it be the single exception.
- [ ] **Edit #246 (puzzles that work in any arrangement).** It lists Light/Shadow switching as a dungeon puzzle, which C22 rules out.
- [ ] **Name the benevolent race.** #235 and #240 call it the Wardens, but #234 (the Wardens as that race) is denied, and the Wardens are also a faction of guardians (#137). Pick a race, either an existing one or a new one, and update #235 and #240 to match.
- [ ] **Decide how extinction works when enemies respawn.** Resting respawns ordinary enemies (#203, #204, and your note on #233). Decide which creatures can actually die out (perhaps contract targets and bosses only), and how the player can tell that a species is gone (#217, #236).
- [ ] **Decide what dungeons reward.** C21 removed upgrades from the dungeons, but sealed vaults still hold "the best rewards" (#222), and rites give "better finds" (#228). Candidates include relics and lore, Dreaming Vessels, offering materials, and new journal entries.
- [ ] **Decide how much lore goes in each dungeon room.** Your note on #243 says one piece per room isn't enough, while #214 asks for moderate lore. Set a rough amount per room or per layer.
- [ ] **Check that "small waking world" (#248) fits #41 and #42.** Those ideas describe a large world of full regions, each with its own civilization, ecosystem and boss. Decide how many areas the waking world has.

## 2. Settle the pending ideas

- [ ] **Areas of the waking world.** Two sets of regions are still pending: #43–#47 and #106–#112. C19's note said they would become story-dungeon themes, but story dungeons are now cut. Decide whether each one becomes:
  - an area of the waking world
  - a Dreamlands civilization
  - or nothing at all
- [ ] **The overworld chain (#113).** Rewrite it for a small Dark Souls I-style hub, or deny it.
- [ ] **The side quests (#138–#143).** Before the climax every contract is scan-and-kill (#201), so quests built on a spare-or-kill choice (#141, #142) have to come after it. The Missing Expedition (#140) overlaps the Echo Doppelganger (#153): merge them, or keep them distinct on purpose.
- [ ] **The cathedral bell puzzle (#103).** It needs a mirror or organism portal in the room or next to it.
- [ ] **Early-game missions (#90).** Outline them once the story spine exists (see §3).

## 3. Story foundation

- [ ] **The Concord's hidden agenda (#197).** It must:
  - hide behind a rational front
  - be revealed at the climax
  - make the Preservation ending a win for the Concord
  - make purging the core an act of resistance
  - explain why the core reports on the hunter (#155)

  It should also explain why the Concord wants the Dreamlands opened with offerings (#227).
- [ ] **The mythology bible (#192).** Write a short `docs/MYTHOLOGY.md` before designing any level. It covers:
  - creation by the Source
  - the fall
  - the Sleeper's origin (#199)
  - the earlier ages of civilizations (#14)
  - who built the Echoblade's core
  - the first Shadowing, and why it is spreading now
  - what the Dreaming Vessels are, and who made them
- [ ] **The story spine.** Both act proposals were denied, so the game needs a new structure. Decide:
  - how many acts there are
  - where the climax falls, given that mercy (#201) only matters if there is real play after it
  - what fills the time after the climax
- [ ] **How the tragedy unfolds.** Decide:
  - when the player first sees signs that the benevolent race is good (#235)
  - when the hero learns the truth
  - when the player realizes that offerings are made from the dead (#227)
- [ ] **Ending conditions (#69, #198).** Pick the two or three things the game tracks to decide between Preservation, Awakening and the true ending. Examples: following the Concord's final order, how often you used the core, and whether you spared the doppelganger.
- [ ] **Protagonist backstory (#89).** Veyr-07's training, earlier assignments, why they were sent to Veyr, and what they don't know about the core.
- [ ] **Naming and language guide (#171, #173).** Naming patterns for each people. Open vowels for blessed places, harsh sounds for corrupted ones. A glossary of in-world terms: the Shadowing, Echo Anchor, Echoblade, Dreaming Vessel, and the Vaelith word for the Dreamlands.

## 4. The waking world

- [ ] **The hub layout.** Sketch the field station, the ruins and the shrines on paper, showing how the areas loop back through shortcuts (#116, #248).
- [ ] **Progression and gating chart (#91).** Upgrades now come only from the waking world (C21), so make a table of:
  - where each major artifact is found (#131)
  - which energy type it grants (#206)
  - where each traversal ability is found (#49–#54)
  - which door seals gate each area (#115)

  The chart must pass these checks:
  - Aether is the starting energy, and the other six (including Frost) each have a source.
  - The player can't get stuck in either world.
  - Each energy is needed for at least one fight and one puzzle.
  - Combination locks appear only once both of their energies are available.
- [ ] **Portal and shrine placement.** Place the mirrors and dream organisms (#27), and the lamp shrines that receive Dreaming Vessels (#204, #226).
- [ ] **Light and Shadow states.** For each room, a short note on what changes between the two worlds (#196), and which routes exist in only one of them (#28).
- [ ] **How the world changes over the story (#64, #148).** Which areas change, at which story beats, and what the sign in the sky looks like at each stage.

## 5. The Dreamlands dungeons

- [ ] **The civilizations (#239).** Six to eight one-page profiles, each covering:
  - what its people worshipped and valued
  - how they fell
  - what they got wrong
  - one sentence of what was actually true (#240)
  - its architecture (#242)

  One of them is the small civilization that saw rightly (#241).
- [ ] **Bosses for each civilization (#245).** For each one: its gods, high priests and guardians; which bosses are the last of their kind (#236); and each boss's second phase (#123).
- [ ] **The descents (#184, #223).** Match each biblical shape (beast's belly, drowned city, furnace, harrowing) to a civilization or a layer depth.
- [ ] **Dreaming Vessels (#226).** Decide:
  - where they are found
  - how many there are
  - how a vessel shows which civilization and depth it opens
- [ ] **Offerings (#227, #230).** List the offering materials and what each dungeon costs. The offering should feel like giving something up, not buying a ticket.
- [ ] **Rites (#228).** Finalize the list, decide what each one costs to add, and settle Rite of Shadow (see §1).
- [ ] **Dream sigils (#225).** Decide how many symbols a sigil has and what they look like. They could use the art of the civilization they open.
- [ ] **Room and puzzle catalogue (#246).** List the puzzle kinds each civilization uses: energy seals, scan puzzles, and its own symbols.

## 6. Combat, creatures and scanning

- [ ] **Enemy roster.** For each waking-world area and each civilization, choose:
  - two or three enemy types drawn from the families (#119)
  - which world each type lives in (#30)
  - which energy breaks each layered defense (#59)
- [ ] **Contract list (#60).** One contract for each major creature, plus a few minor ones. Creatures only. Mark which contracts gain a spare option after the climax (#201).
- [ ] **The core's temptations (#186, #205).** Decide:
  - what it offers, keeping it to one or two powers
  - when it offers them
  - how its use counts toward the Awakening ending
  - what is lost when the core is purged, so that the kit you have left still works
- [ ] **The scan cycle (#231, #232).** What one scan reveals, what the Concord sends back, and what reward the player gets for a new entry.
- [ ] **The Echo Doppelganger (#153, #187).** List its appearances, the moments where you can spare it, and how it helps in the true ending.

## 7. Art and audio direction

- [ ] **A one-page art bible.** Palettes for the Light World, the Shadow World and the Dreamlands (#71, #72, #161), with Morrowind-style model references (#70).
- [ ] **Concept sketches:**
  - Veyr-07
  - each stage of the Echoblade's evolution (#135)
  - one room shown in both worlds
  - a lamp shrine
  - a Dreaming Vessel
  - one dungeon room for each civilization
- [ ] **Music plan (#162).** One theme for each area, with a Light version and a Shadow version. Separate themes for the Dreamlands (#75).
- [ ] **Sound palette.** The sound of the Light World (#74), and the death sounds and music for the benevolent race (#235).

## 8. Faith review and documentation

- [ ] **Mechanics-to-meaning map (#165, #192).** For every core system, what doing it a hundred times teaches: shrines, death, offerings, scanning, mercy, the core.
- [ ] **Theology review (#190).** Have a pastor or theologian read the mythology bible and the meaning map.
- [ ] **Update [SHADOW_ECHOES.md](SHADOW_ECHOES.md).** It still describes two player cameras and doesn't cover the Dreamlands dungeons, offerings or civilizations.
- [ ] **Retire or update [DREAMLANDS.md](DREAMLANDS.md).** It predates most of these decisions.
