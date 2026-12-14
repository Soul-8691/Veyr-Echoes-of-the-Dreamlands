# Veyr: the current plan

A summary of where the design stands on 14 December 2026. It's built from the **131 approved ideas** in [design/ideas.json](../design/ideas.json) and the **19 open conflicts** in [design/conflicts.json](../design/conflicts.json). Numbers like (#98) are idea IDs and (C5) are conflict IDs, so every statement can be traced back to the tracker.

Where the approved ideas disagree, the plan doesn't pick a side. It shows a **Decision needed** block that lists the possibilities. When you settle a conflict in the Conflict Resolver, update the matching block here.

> **How to read this:** plain text is settled. **Decision needed** blocks are open forks. *Undecided* items are ideas still pending in the tracker. Ruled-out ideas are listed at the end so they don't creep back in.

## Contents

1. [The game in one paragraph](#1-the-game-in-one-paragraph)
2. [Guiding principles](#2-guiding-principles)
3. [Setting](#3-setting)
4. [The protagonist](#4-the-protagonist)
5. [The Echoblade](#5-the-echoblade)
6. [The two worlds](#6-the-two-worlds)
7. [World structure and exploration](#7-world-structure-and-exploration)
8. [Combat, enemies and bosses](#8-combat-enemies-and-bosses)
9. [Contracts, scanning and mercy](#9-contracts-scanning-and-mercy)
10. [Checkpoints and death](#10-checkpoints-and-death)
11. [Story, antagonist and endings](#11-story-antagonist-and-endings)
12. [Faith and theme](#12-faith-and-theme)
13. [Art and audio](#13-art-and-audio)
14. [Technology](#14-technology)
15. [Still undecided](#15-still-undecided)
16. [Ruled out](#16-ruled-out)
17. [Next steps](#17-next-steps)

---

## 1. The game in one paragraph

A low-poly 3D action-adventure Metroidvania. A licensed hunter for the Asterion Concord arrives on the ancient, alien, medieval planet Veyr, armed with the **Echoblade**, a living sword bonded to their arm whose energy beams fight enemies, open color-coded doors and solve puzzles. Veyr exists in two overlapping realities, and the hunter must cross between them to progress. Along the way they scan creatures, take on contracts, and slowly realize that neither the world nor the organization that sent them is what it seemed. Underneath sits a Christian structure (grace, laying down power, a "good catastrophe" ending) told Tolkien's way: through the world and the mechanics, never preached. The main inspirations are Metroid Prime 1/2, Zelda: Twilight Princess, Dark Souls, Lovecraft's Dreamlands, Morrowind and Tolkien.

> **Decision needed: the title.** The idea queue is named *Veyr: Echoes of the Dreamlands*, while the repository and the second ChatGPT session use *Veyr: Shadow Echoes*. The choice follows from C1: Dreamlands-led or Shadow-World-led.

## 2. Guiding principles

- **Keep it simple.** Your review consistently cut complexity: no skill trees (#132), no species research sets (#128), no reality-bending artifacts (#134), no investigate-before-kill loop (#151), and all contracts are scan-and-kill (#61). Use this as a test for new ideas.
- **Science, biology, religion and magic are intertwined.** Veyr's inhabitants don't distinguish between them, and the locals have their own explanations for things that are really scientific, biological or extradimensional (#1).
- **Tone:** dark science-fantasy plus dark fairy-tale in the ordinary world, with cosmic Lovecraftian weirdness reserved for the other world (#2–#5).
- **Five pillars** (#7–#11):
  1. Interconnected exploration.
  2. Two interconnected realities.
  3. Biomechanical combat.
  4. Scientific investigation in a fantasy world.
  5. Cosmic mystery and atmosphere.
- **The Echoblade is the centerpiece of every system:** weapon, key, scanner and research tool (#97).
- **Faith lives in the mechanics, not the set dressing** (#165, #166). See [§12](#12-faith-and-theme).
- **Inner consistency:** keep rules, languages, history and physics consistent. No modern slang, no lore that contradicts itself (#171).

## 3. Setting

**Veyr** is an ancient planet far from human civilization (#12). Its peoples are medieval in technology but the planet is alien in its natural history. They live in kingdoms, city-states, monasteries, tribal lands and nomadic settlements. Unexplained phenomena are everywhere (#13):
- structures that seem grown rather than built
- mountains that shift position
- forests that talk in light
- dead civilizations whose machines still run

Civilizations have risen and fallen many times. Some worship leftover technology as gods; others fear it as cursed (#14). Veyr may be the physical form of something far larger (#15). Each region has its own explanation of the great catastrophe, and the factions disagree about what should happen to the two worlds (#150).

The world is **fallen but still good**: corruption is a sickness on a world meant to be bright, and monsters are twisted creatures, not stand-ins for real-world peoples (#168).

### Peoples (#35–#40)

Every species is genuinely alien. Each one may be an ally, indifferent, or opposed to the Concord.

| People | Summary | Role |
|---|---|---|
| **Vaelith** | Tall, translucent-skinned scholars of monasteries and observatories; believe dreams underlie physical existence | Allies and sources of lore; some see you as an invader |
| **Kharuun** | Reptilian warrior clans built on hunting and ancestry | Both enemy and ally |
| **Mycori** | Fungal collective sharing millennia of memory through an underground network | Neutral |
| **Nhal** | Aquatic people of the subterranean oceans who sense dimensional disturbances | Mysterious, possibly hostile |
| **Somnari** | Dream-born natives with unstable bodies who manipulate memory and perception | Ally, hostile or incomprehensible |

*Undecided:* a second set of factions from the Shadow Echoes session: the Remnants, the Veiled, the Ascendants, the Wardens and the Unbound (#137).

### The Asterion Concord

The interstellar scientific organization that employs the hunter (#16). It studies unusual planets, contains dangerous organisms and recovers lost knowledge. Its objectivity creates moral tension: a "dangerous" organism may be sacred to a native culture, and an "infection" may be essential to an ecosystem (#17). It sends orders through the Echoblade instead of a radio. Later, the hunter receives messages the Concord denies sending, and discovers it has been using the sword to collect data on them (#155).

> **Decision needed: what the Concord really is (C4).**
> - **Rational front, hidden agenda:** most staff believe in its stated mission, but its leadership has a goal that the climax reveals, after which the player can resist it. This matches your notes on #186 and #191.
> - **Well-meaning but blind:** there is no secret villainy. The Concord is sincerely wrong, and the climax reveals the damage its objectivity causes.
>
> **Housekeeping (C19):** you chose the name "Asterion Concord" over "Mnemonic Authority" (#94), but #155 still says Mnemonic Authority. Update its text.

### Cosmology and religion

> **Decision needed: what sits at the top of the cosmos (C6).**
> The Lovecraftian ideas make the Sleeper "beyond good and evil", possibly Veyr's creator or its dreamer (#15, #62, #63). The faith ideas want a good Source, a world that has turned from it (#168), and final victory belonging to God (#175). Your chosen tradition is Protestant (Baptist) (#190). Your note on #180 also mentions "the gods".
> - **The Sleeper is created, not the Creator:** cultures and the Vaelith mistake it for a god. The true Source is mostly unseen and acts through grace and the ending. The Dreamlands' horror is what reality looks like when cut off from that Source.
> - **Keep the cosmos ambiguous:** the Christian layer is something players can apply for themselves, with no in-world Creator figure.

> **Decision needed: how visible religion is (C7).**
> #166 says no sermons and no institutional church. Your note on #190 says "both Tolkien's and Zelda's way".
> - **Two layers:** Veyr's cultures have visible, constructed religions (temples, priests, rites, some worshipping technology or the Sleeper), while the Christian meaning stays in the structure, mechanics and ending.
> - **Tolkien's way only:** minimal visible religion and no priesthoods.

## 4. The protagonist

A licensed Concord hunter: part bounty hunter, part xenobiologist, part relic investigator, part monster hunter (#18). They're known by the designation **Veyr-07** (#93). They begin as a detached professional and gradually become invested in the people and creatures they were sent to study or eliminate (#6). Their gear is part exoskeleton, part living organism and part ancient weapon (#19). They start with few abilities and grow through recovered technology and biological adaptation (#48).

> **Decision needed: small pilgrim or elite hunter? (C9)**
> #170 wants a humble, unchosen hero who is never a Christ figure, while #18 describes an elite operative. Your note on #170 says the game should branch on player choices.
> - **Elite to the Concord, small in the world:** Veyr-07 is a skilled but replaceable numbered asset, with no destiny, and out of their depth on Veyr.
> - **Drop the "small hero" principle:** keep #18 as written.

*Undecided:* expand the protagonist's backstory (#89, approved as a follow-up task).

## 5. The Echoblade

A living sword surgically bonded to the arm (#96). It is at least partly biological, it switches between energy configurations, and it gains abilities from components found while exploring (#20). It visibly evolves as it's upgraded: tendrils spread up the arm, energy channels and new blade shapes appear (#135).

### Energy types

Each type works as a weapon *and* as an exploration tool, and opens a matching color-coded door seal (#98, #115). Your note on #98 adds Frost.

| Type | Color | Uses |
|---|---|---|
| **Aether** | — | Starting beam; activates machinery |
| **Pyre** | Red | Burns organic barriers; melts frozen mechanisms |
| **Verdance** | Green | Interacts with organisms; wakes biological machinery |
| **Volt** | Yellow/purple | Powers generators; stuns machines; disables shields |
| **Solace** | White/gold | Reveals hidden architecture; temporary bridges; weakens shadow enemies |
| **Umbral** | Black | Manipulates other-world structures; passes dimensional barriers |
| **Frost** | White | Freezes objects |

In the late game, **combination locks** need two energies in sequence (#115). Enemies have **layered defenses** that need more than one type (#59).

> **Decision needed: energy names (C14).** #59's example still uses Lunar and Solar from the older five-configuration set (#21, pending), and the door-seal list (#115) leaves out Frost. The suggested fix is to use the seven names above everywhere and deny #21.

> **Decision needed: how the ranged attack works (C13).**
> - **Crescent swing only:** swinging releases a crescent of light (#23, #58), and there's no transforming mode.
> - **Transforming ranged form:** the blade shifts into a ranged configuration for beams (#126), and the crescent becomes the charged melee swing.

> **Decision needed: tool or temptation? (C12)**
> Your note on #186 makes the Echoblade the tempting object with a will, which you can strip of its ancient technology in the final act. You previously denied a sword that feeds on kills and isn't fully under your control (#24).
> - **The core is the burden, the blade remains:** the Concord-grafted ancient core grants the strongest powers, tempts you and reports on you. The true ending purges the core and leaves a humbler living blade.
> - **A separate burden object:** the Echoblade stays a trusted tool.

> **Decision needed: where scanning lives (C16).**
> - **In the Echoblade:** this fits #96 and #97, and #55's sensory organ becomes part of the blade.
> - **In the armor:** this is #55 as written.

*Undecided:* the upgrade list (#99), Biological Assimilation (#133), and designing the upgrade system itself (#91, an approved follow-up task).

## 6. The two worlds

This is the largest unresolved area. Approved ideas describe **two different second worlds**.

- **The Dreamlands model** (#8, #25–#34): a real parallel reality behind the physical world with its own geography, ecosystems, inhabitants and history. It isn't a dream sequence. Ideas in this model:
  - counterpart pairs: upside-down forests, impossible palaces, oceans of darkness (#26)
  - memory architecture that reshapes to open routes (#29)
  - doors that lead elsewhere depending on approach (#31)
  - creatures that exist in only one world (#30)
  - the Dreamlands slowly bleeding into reality (#34)
- **The Light/Shadow model** (#95, #101, #161, #162): the **Shadowing** created an overlapping reality. The Light World is the world before it, ruined but recognizable. The Shadow World is the same land distorted by hostile organisms and impossible phenomena. Neither world is safe.

Both models agree on these points:
- The worlds influence each other: a place blocked in one world can open through the other (#28).
- Actions in one world can affect the other, used sparingly and with a lore reason (#105).
- Shared landmarks change appearance and function between worlds (#33).
- Each world is only accessible from within itself, so there are no shots through the boundary (your note on #100).

> **Decision needed: what the second world is (C1).**
> - **The Shadow World is the Dreamlands overtaking Veyr:** "Light World" and "Shadow World" are the names the player sees. The Shadowing is the Sleeper's dream spilling into reality, so all the Dreamlands art, audio and creatures apply to the Shadow World. Scholars still call its source "the Dreamlands".
> - **Dreamlands only:** drop the Light/Shadow framing.
> - **Light/Shadow only:** the Shadow World has no dream origin.
> - **Three layers:** Light, then Shadow, then a deep late-game Dreamlands. This roughly triples the art workload for those rooms.

> **Decision needed: shared room layouts (C2).**
> #25 says the worlds aren't a 1:1 mirror, but your note on #73 says they should share the same "room spaces", like Metroid Prime 2: Echoes.
> - **Same footprint, different contents:** every room exists in both worlds with the same footprint and doors; everything inside differs.
> - **Mostly shared:** a few special rooms diverge.
> - **Independent maps** linked only at transition points.

> **Decision needed: when you can switch (C3).**
> #27 allows switching only at mirrors and dream-inducing organisms (your note). #102 adds switch-anywhere later, but you're unsure about the Phase Anchor. Astral Projection (#54) sends only your mind across.
> - **Fixed portals only:** mirrors and organisms, with Astral Projection as a limited puzzle exception.
> - **Fixed portals early, switch anywhere late.**
> - **Checkpoints double as switch points**, with mirrors and organisms in between.

## 7. World structure and exploration

- **Interconnected, not open world:** a large world that unfolds region by region, like Metroid Prime 1/2. Rooms connect through doors with gated locks (#41).
- **Region template:** every region has its own look, ecosystem, civilization and history, a central mystery, several interconnected areas, a major creature or boss, and an other-world version (#42).
- **Room types:** combat, puzzle, exploration, boss, safe, traversal, archive, transition, and hunting rooms (#114).
- **Shortcuts** loop back to region entrances, in the style of Souls and Prime (#116).
- **Regions change on revisits** as the story escalates. The change is driven by plot progress, not by time spent there (#64, and your note on denied #32).
- **The map** shows rooms and connections with colored door icons, separate Light and Shadow layers plus a combined view, and custom markers. There's no "Echo Map" (#117).
- **Traversal abilities** (#49–#54): Spectral Sight, Kinetic Dash, Phase Step, Gravity Anchor, Biological Resonance and Astral Projection.
- **Artifact tiers** (#131):
  - Major artifacts unlock energy types and abilities.
  - Minor artifacts give permanent stat boosts.
  - Rare relics carry lore.
- **Scan-only secrets:** some things are only found by scanning (#130).

> **Decision needed: abilities that copy energy types (C15).** Spectral Sight overlaps with Solace, Phase Step with Umbral, and Biological Resonance with Verdance.
> - **The beams do it:** drop the duplicate abilities.
> - **Split by job:** abilities move you (dodge, visor mode, scan effect), and beams open the world.

*Undecided:* the region list. There are two competing sets:
- **First ChatGPT session (#43–#47):**
  - Ashen Marches / Kingdom of Yesterday
  - Verdant Sepulcher
  - Drowned Basilica
  - Astral Monastery
  - Blackened Expanse
- **Shadow Echoes session (#106–#112):**
  - Verdant Expanse
  - Drowned Kingdom
  - Frostbound Reach
  - Ashen Meridian
  - Iron Depths
  - Umbral Cathedral
  - The Origin

Also undecided are the overworld chain linking regions (#113) and the cathedral bell puzzle (#103).

## 8. Combat, enemies and bosses

- **Deliberate and weighty:** positioning and observation matter more than acrobatics (#57).
- **Moveset:** light attack, energy-infused heavy attack, charged attack, configuration switch, parry and dodge. There's **no finisher**, and defeated enemies burst into health and ammo pickups, as in Metroid Prime (#58 and your note).
- **Enemy families:** Shadowborn, Organics, Sentinels, Echoforms, Apex Predators and Collectors, "plus more" (#119).
- **Behaviors:**
  - stalking from a distance and playing dead
  - fleeing, calling for help and hunting in packs
  - following you between rooms, and acting differently in each world
  - one that moves only when you aren't looking
  - one that mimics sounds

  These come from #120. There's also a simple ecosystem: creatures hunt each other, compete for territory and return to nests (#156).
- **Encounters:** some creatures are met long before you can beat them (#124). Some cosmic entities aren't hostile (#125). Some enemies and bosses take on new forms (#123).
- **Bosses as discoveries:** colossal beasts, ancient guardians, organisms with organs to destroy, dimensional entities exposed by switching worlds, rival hunters, and machine intelligences (#121).
- **Echo Doppelgangers** are the secondary antagonist, like Dark Samus. Echoes of the hunter first appear as glimpses, then as rivals with their own upgrades (#153 and your note).
- **Fusion-style set pieces:** labs of failed Echoblade replicas, mimics, and areas where some abilities are temporarily lost (#157).
- **Fight corruption, not people** (#191). Your note adds that sparing only becomes possible after the climax.

## 9. Contracts, scanning and mercy

- **Concord contracts** are a core mechanic. Each lists the target's ID, last known location, threat class, known biology, research objectives and reward (#60). **All contracts are scan-and-kill**, to keep the game simple (your note on #61).
- **Scanning** analyzes anatomy, weaknesses, inscriptions, architecture, hazards, anomalies, history and customs (#55). Its location is still open (C16).
- **The Hunter's Journal** replaces a dry database with sketches, observations, maps and personal notes that change as you learn (#78).

> **Decision needed: killing vs. mercy (C8).**
> - **What clashes:**
>   - Your notes make every contract scan-and-kill and allow sparing only after the climax.
>   - #191 says fight corruption, not people, yet #37 has a contract on a Kharuun warlord and #119 lists rival hunters as enemies.
>   - #181 wants most max-health growth to come from mercy, which would then only start late. #131 already gives health through artifacts.
> - **Option 1: kill creatures before the climax, mercy after.**
>   - Contracts target creatures only.
>   - Max health comes mainly from artifacts.
>   - After the climax, mercy grants a few extra health upgrades.
>   - Kharuun and rival-hunter fights end in defeat, not death.
> - **Option 2: allow some mercy from the start,** so #181 stays as written.

## 10. Checkpoints and death

- **Echo Anchors** are ancient structures that stabilize the boundary between worlds. They let you save, heal, fast travel, upgrade the Echoblade and read the archive. Resting respawns ordinary enemies (#146).
- **Wayside chapels:** small roadside shrines with a lamp, a bench and a spring. Resting is a vigil, and lighting a new lamp spreads a little light (#177). Your note says Echo Anchors could be these lamps.
- **On death you restart at your last save** (your note on denied #147). Nothing is dropped.
- **Stewardship:** you might give away ammo at shrines (your note says "to the gods"), and it's restored when you revive (#180 and your note). The overall loop teaches generosity rather than hoarding.

> **Decision needed: one checkpoint or two? (C11)** The suggested merge is **Echo Anchor lamp shrines**: quiet wayside shrines built around an ancient lamp that anchors the boundary between worlds.

> **Decision needed: what death means (C10).**
> #178 makes death part of the story, with NPCs remembering it. #179 dims the hunter after repeated deaths, with repentance automatic on respawn (your note). Both conflict with simply reloading a save.
> - **Reload the save, and keep the meaning in the presentation:** respawning is framed as being raised, with no NPC memory and no dimming.
> - **A persistent world:** respawn at the checkpoint with world state kept, so #178 and #179 work as written.

## 11. Story, antagonist and endings

### What's settled

- **The Sleeper** (#62) is an enormous entity beyond the Dreamlands whose dreams shape reality. The Vaelith think it created Veyr; the Concord thinks it's a planet-destabilizing organism.
- **The Sleeper is waking, and Veyr may be its dream** (#63):
  - If it wakes, Veyr may end.
  - If it dies, the Dreamlands may collapse.
  - If it keeps dreaming, the world grows unstable.
- **A looming catastrophe without a timer** (#148), in the spirit of Majora's Mask:
  - regional disturbances
  - NPCs whose routines shift
  - a celestial sign that grows more visible as the story advances
- **Important NPCs speak cryptically** at first, then become understandable as you learn more (#149).
- **Environmental storytelling** (#144):
  - a village barricaded from the inside
  - a battlefield that holds the dead in one world and soldiers still fighting in the other
  - clocks all stopped at the same time
  - an ancient machine that recognizes you
- **Echo Recordings** (#145): the Echoblade reconstructs past events as translucent projections, and revisiting a room can reveal a different one.
- **Dream Echoes** (#82): memories met as people or events. They give clues only.
- **The Sleeper endings** (#68):
  - **Preservation:** the Sleeper doesn't wake; the physical world is saved and the Dreamlands stagnate.
  - **Awakening:** Veyr is transformed.
  - **Severance:** the worlds are separated and their inhabitants changed.
- **Endings depend on choices made throughout play,** not a final dialogue choice (#69). Your note on #170 adds that there should be multiple paths.
- **The faith-shaped finale ideas:**
  - A ruler clings to a dying light; only laying power down breaks the loop (#182).
  - A eucatastrophe: rescue comes from outside the player when all seems lost (#169, #175).
  - The tempting object decides the ending (#186). Your note makes it the Echoblade, purged in the final act while you resist the Concord.
  - The pursuer you spared helps you at the end (#187). Your note makes this the doppelganger, which warns you about your own power and helps you rid yourself of the Echoblade's technology.

> **Decision needed: the shape of the finale (C5).**
> - **Unify:**
>   - **Preservation:** obey the Concord and use the Echoblade's full power to suppress the Sleeper. The world survives, but the cycle continues.
>   - **Awakening:** seize the power for yourself, and the dream collapses.
>   - **True ending (replaces Severance):** lay down the Echoblade's ancient technology. You may fail at the brink alone, but the spared doppelganger helps you and rescue arrives from outside you.
> - **Keep the Sleeper endings as written** and express the faith ideas only as the tone of the Severance ending.

> **Decision needed: one memory system or two? (C17)**
> - **Merge** Echo Recordings and Dream Echoes into one system of clue-only projections.
> - **Keep both:** Dream Echoes appear on their own in the other world, and Echo Recordings appear when you scan.

*Undecided:* the act structure. Options are five acts (#65) or four (Collector, Echoes, Origin, Unbound; #158). Also undecided:
- extra endings Convergence, Inheritance and Unbound (#159)
- the twist that the sword and the organization caused the catastrophe (#160)
- side quests #138–#143 (the Last Archivist, the Silent Village, the Missing Expedition, A Necessary Sacrifice, the False Classification, delayed consequences)
- outlining early-game missions (#90)

## 12. Faith and theme

The Christian layer follows [CHRISTIANITY.md](CHRISTIANITY.md). Your chosen lens is Protestant (Baptist) (#190).

- **Theology lives in the mechanics.** For every system, ask what doing it a hundred times teaches (#165).
- **Applicability, not allegory.** No sermons and no one-to-one "this character is Jesus" figures (#166).
- **Break the loop with grace from outside.** The way through is giving yourself up, not seizing power (#167).
- **An earned eucatastrophe.** The catastrophe must be real, and the player should nearly fail (#169).
- **The hero is small and never the Christ figure** (#170). See C9.
- **Providence with freedom.** Unseen guidance sets up choices without making them (#174).
- **Victory belongs to God, not the player** (#175).
- **Never force sacred acts, and never base enemies on real-world peoples or faiths** (#176).
- **Ordinary things made wondrous:** bread, water, light, trees (#172).
- **Visible souls:** spiritual states shown through light, color, sound and posture. Blessed places get open vowels in their names; corrupted ones get harsh sounds (#173).
- **Dungeons as descents** with biblical shapes but no biblical names: a beast's belly, a drowned city, a furnace with a fourth figure, a final harrowing (#184).
- **The idolatry knight:** a sincere knight chases a created light and is saved only by being found (#185).
- **Fellowship:** companions help but never replace you, and online co-op is wordless help (#183). Your note says this needs online co-op.
- **Write the mythology first:** a creation and fall myth, the previous age, and the origin of the burden. Reveal them in Souls-style fragments (#192).

> **Decision needed: isolation vs. fellowship (C18).**
> Shadow of the Colossus and Metroid Prime isolation (#7, #86) pull against #183.
> - **Alone in the field, fellowship at the edges:** companions are found at shrines and hubs, and online help is limited to wordless signs or boss summons.
> - **Drop online co-op** to keep the scope down.

Also see C6 (cosmology), C7 (visible religion) and C12 (the Echoblade as the burden) above.

## 13. Art and audio

- **Style:** low-poly, Morrowind-like models with atmospheric lighting, strong silhouettes and carefully chosen textures (#70 and your note).
- **The ordinary world:** muted greens, browns, grays and blues, heavy fog, strong directional light, and only deliberate glows (#71).
- **The other world:** deep purples, pale blues, desaturated pinks, unnatural greens and near-black spaces. **Only the other world has impossible geometry**, as a nod to Lovecraft (#72 and your note).
- **Shared geometry:** both worlds reuse the same room spaces with different objects and environments (#73 and your note).
- **The Light/Shadow visual table** (#161):

  | | Light | Shadow |
  |---|---|---|
  | **Lighting** | Warm, natural | Unnatural |
  | **Vegetation** | Green, overgrown | Black, bioluminescent |
  | **Architecture** | Stone and wood | Fused, organic |
  | **Water** | Reflective | Black, sometimes suspended |

  This palette overlaps #71/#72 and is resolved by C1.
- **Audio:**
  - The ordinary world has orchestral drones, medieval instruments, wind and wildlife, and biomechanical sounds (#74).
  - The other world has reversed textures, distant choirs, and melodies that shift on revisits (#75). It sometimes carries stray sounds from the ordinary world (#77).
  - Each region has one theme with a version for each world, crossfading when you switch (#162). Music plays throughout, since you denied #76.

## 14. Technology

- **Stack:** pygame-ce, ModernGL (OpenGL 4.3) and NumPy. You've ruled out switching to Godot (#194).
- **Asset tools** (from [text/notes.txt](../text/notes.txt)): Tripo3D, Meshy and PixelLab for art, and ElevenLabs for voice.
- *Undecided:*
  - data-driven rooms that store both world states and share geometry (#163)
  - two candidate vertical slices: a corner of the Verdant Expanse (#164), or a faith-themed slice with a home village, chapel, death loop and spare-or-kill choice (#193)

## 15. Still undecided

There are 34 ideas still pending in the tracker. The most consequential:

| Area | Pending ideas |
|---|---|
| Regions | Two competing region sets (#43–#47 vs. #106–#112); overworld chain (#113) |
| Story | Five-act (#65) vs. four-act (#158); extra endings (#159); the twist (#160); early missions (#90) |
| Quests and factions | Six side quests (#138–#143); Shadow Echoes factions (#137) |
| Echoblade | Older five-configuration set (#21, #22); upgrade list (#99); Biological Assimilation (#133) |
| Economy | Research specimens instead of currency (#127) |
| Puzzles | The cathedral bell puzzle (#103) |
| Production | Data-driven rooms (#163); vertical slice (#164 or #193) |

## 16. Ruled out

These ideas were denied, with your reasons where you gave one, so they don't creep back in:

- **The weapon:**
  - a sword with a biological cost that feeds on kills (#24)
  - a sword made from an earlier hunter (#67)
  - a final evolution choice (#136)
  - Echo Stagger (#118)
- **The worlds:**
  - dream corruption that grows with time spent (#32); distortion follows the plot instead
  - shots through the world boundary (#100); each world is only reachable from within itself
  - Echo Imprinting (#104)
- **Progression and research:**
  - scans that reveal more over time (#56)
  - species research sets (#128: too complex)
  - unreliable organization data (#129)
  - skill trees (#132: none)
  - reality-bending artifacts (#134: too complicated)
- **Death and economy:**
  - dropping currency on death (#147); you restart at your last save instead
  - sacramental gift items (#189)
- **Story and setting:**
  - the lost-hunters twist (#66)
  - a protagonist from a hostile alien species (#92)
  - the Mnemonic Authority (#94: use the Asterion Concord)
  - the Dreaming Statues (#79)
  - Living Technology (#80)
  - the Three Moons (#81)
  - a home village (#188)
- **Gameplay loops:**
  - investigate before you kill (#151: too complex)
  - roaming hunting grounds (#152)
  - the Memory Ecosystem (#154)
  - a mountain that's secretly an organism (#122)
- **Other:**
  - music that isn't always playing (#76)
  - Eternal Darkness and Hyper Light Drifter as study references (#84, #85)
  - Godot (#194)

## 17. Next steps

1. **Settle the foundational conflicts first.** C1 (the second world) decides the title, the art and the vocabulary used everywhere. C6 (cosmology) and C5 (the finale) set the story's spine. Then settle C12, C4 and C8, which follow from those choices.
2. **Clear the quick housekeeping conflicts:**
   - C11: merge the checkpoints.
   - C14: energy names.
   - C19: update the Concord name in #155.
   - C17: memory projections.
3. **Decide the pending region set and act structure** using the region template (#42).
4. **Write the mythology** (#192): the creation and fall myth, the previous age, and the origin of the burden.
5. **Design the Echoblade upgrade system** (#91) and the protagonist's backstory (#89).
6. **Pick and build a vertical slice** (#164 or #193).

Tools:

```sh
python tools/idea_tracker.py         # approve or deny ideas
python tools/conflict_resolver.py    # settle conflicts between approved ideas
```
