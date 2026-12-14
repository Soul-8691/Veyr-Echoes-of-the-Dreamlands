# Veyr: the current plan

A summary of where the design stands on 14 December 2026. It's built from the **approved ideas** in [design/ideas.json](../design/ideas.json) and the **resolved conflicts** in [design/conflicts.json](../design/conflicts.json). Numbers like (#98) are idea IDs, and (C5) marks the conflict whose resolution settled a point, so every statement can be traced back to the trackers. The trackers are the source of truth; [DREAMLANDS.md](DREAMLANDS.md) is out of date.

All 18 conflicts between approved ideas have been resolved, and a fresh scan finds no new ones. The forks that remain are ideas still **pending** in the tracker, and a few loose ends the resolutions left behind. They're marked **Still open** below and collected in [§15](#15-still-open).

## Contents

1. [The game in one paragraph](#1-the-game-in-one-paragraph)
2. [Guiding principles](#2-guiding-principles)
3. [Setting](#3-setting)
4. [The protagonist](#4-the-protagonist)
5. [The Echoblade](#5-the-echoblade)
6. [The Light World and the Shadow World](#6-the-light-world-and-the-shadow-world)
7. [World structure and exploration](#7-world-structure-and-exploration)
8. [Combat, enemies and bosses](#8-combat-enemies-and-bosses)
9. [Contracts, scanning and mercy](#9-contracts-scanning-and-mercy)
10. [Checkpoints and death](#10-checkpoints-and-death)
11. [Story, antagonist and endings](#11-story-antagonist-and-endings)
12. [Faith and theme](#12-faith-and-theme)
13. [Art and audio](#13-art-and-audio)
14. [Technology](#14-technology)
15. [Still open](#15-still-open)
16. [Ruled out](#16-ruled-out)
17. [Next steps](#17-next-steps)

---

## 1. The game in one paragraph

A low-poly 3D action-adventure Metroidvania. **Veyr-07**, a numbered hunter for the Asterion Concord, arrives on the ancient, alien, medieval planet Veyr. They're armed with the **Echoblade**, a living sword bonded to their arm whose energy beams fight enemies, open color-coded doors and solve puzzles. Veyr exists as a **Light World** and a **Shadow World**: the Shadow World is Veyr where the Dreamlands, the dream of a vast being called the Sleeper, have taken over. The hunter crosses between the two at mirrors and dream-inducing organisms, scans creatures and works through kill contracts. Slowly they discover that the Concord has a hidden agenda and that the Echoblade's ancient core is a temptation. The true ending asks them to lay that power down. Beneath it all sits a Christian structure told Tolkien's way, through the world and the mechanics, never preached. The main inspirations are Metroid Prime 1/2, Zelda: Twilight Princess, Dark Souls, Lovecraft's Dreamlands, Morrowind and Tolkien.

> **Still open: the title.** C1 made "Light World" and "Shadow World" the names the player sees, which fits *Veyr: Shadow Echoes*, the repository's name. The idea queue is still titled *Veyr: Echoes of the Dreamlands*. Pick one and rename the other.

## 2. Guiding principles

- **Keep it simple.** Your review consistently cut complexity: no skill trees (#132), no species research sets (#128), no reality-bending artifacts (#134), no investigate-before-kill loop (#151), no online co-op (C18), and kill contracts before the climax (#61, C8). Use this as a test for new ideas.
- **Science, biology, religion and magic are intertwined.** Veyr's inhabitants don't distinguish between them (#1).
- **Tone:** dark science-fantasy plus dark fairy-tale in the Light World; cosmic Lovecraftian weirdness in the Shadow World (#2–#5, C1).
- **Five pillars** (#7–#11):
  1. Interconnected exploration.
  2. Two interconnected realities.
  3. Biomechanical combat.
  4. Scientific investigation in a fantasy world.
  5. Cosmic mystery and atmosphere.
- **The Echoblade is the centerpiece of every system:** weapon, key, scanner and research tool (#97, C16).
- **Faith lives in the mechanics, not the set dressing** (#165, #166). See [§12](#12-faith-and-theme).
- **Inner consistency:** keep rules, languages, history and physics consistent (#171).

## 3. Setting

**Veyr** is an ancient planet far from human civilization (#12). Its peoples are medieval in technology but the planet is alien in its natural history. They live in kingdoms, city-states, monasteries, tribal lands and nomadic settlements. Unexplained phenomena are everywhere (#13):
- structures that seem grown rather than built
- mountains that shift position
- forests that talk in light
- dead civilizations whose machines still run

Civilizations have risen and fallen many times. Some worship leftover technology as gods; others fear it as cursed (#14). Each region has its own explanation of the Shadowing, and the factions disagree about what should happen to the two worlds (#150).

The world is **fallen but still good**. Corruption is a sickness on a world meant to be bright, and monsters are twisted creatures, not stand-ins for real-world peoples (#168).

### Cosmology (C6)

**The Sleeper is created, not the Creator** (#199). It is an immense created being, or a fallen power, whose dreams warp Veyr.
- Many cultures mistake it for a god, and the Vaelith wrongly believe it made Veyr.
- The world's true **Source** is good and mostly unseen. It acts through grace, providence and the final eucatastrophe.
- The Lovecraftian horror of the Dreamlands is what reality looks like when it is cut off from that Source.
- References to "the gods" (as in your #180 note) are the people's mistaken worship, or are replaced with the single unnamed Source.

### Religion (C7)

**Two layers** (#200):
- **The surface:** Veyr's cultures have visible, constructed religions in the Zelda style, with temples, priests and rites. Some worship ancient technology or the Sleeper. None of them preaches to the player.
- **The structure:** the Christian meaning, through a Protestant (Baptist) lens (#190), lives in the mechanics, symbols and ending (Tolkien's way, #166). The lamp shrines are the one quiet, simple exception.
- **Sacred acts are always optional** (#176).

### Peoples (#35–#40)

Every species is genuinely alien. Each one may be an ally, indifferent, or opposed to the Concord.

| People | Summary | Role |
|---|---|---|
| **Vaelith** | Tall, translucent-skinned scholars of monasteries and observatories; believe dreams underlie physical existence, and name the Shadow's source "the Dreamlands" | Allies and sources of lore; some see you as an invader |
| **Kharuun** | Reptilian warrior clans built on hunting and ancestry | Both enemy and ally; fights against them end in defeat, not death (C8) |
| **Mycori** | Fungal collective sharing millennia of memory through an underground network | Neutral |
| **Nhal** | Aquatic people of the subterranean oceans who sense dimensional disturbances | Mysterious, possibly hostile |
| **Somnari** | Dream-born natives of the Shadow World with unstable bodies who manipulate memory and perception | Ally, hostile or incomprehensible |

*Still open:* a second set of factions from the Shadow Echoes session: the Remnants, the Veiled, the Ascendants, the Wardens and the Unbound (#137).

### The Asterion Concord (C4)

The interstellar scientific organization that employs the hunter (#16). Its objectivity creates moral tension: a "dangerous" organism may be sacred to a native culture (#17).

- **Rational front, hidden agenda** (#197). Publicly, and to most of its own staff, the Concord is a rational scientific body. Its leadership has a hidden purpose for Veyr, revealed at the climax. From then on the player can resist it, and mercy becomes possible.
- **It talks through the sword.** The Concord sends orders through the Echoblade's interface. Later come messages it denies sending, and the discovery that it has been using the sword to collect data on the hunter (#155).

> **Still open:** what the hidden agenda actually is. #197 suggests capturing the Sleeper, or harvesting the Echoblade's data on the hunter.

## 4. The protagonist

**Veyr-07: a replaceable asset, not a chosen one** (#202, C9). The protagonist is a skilled, licensed Concord hunter: part bounty hunter, xenobiologist, relic investigator and monster hunter (#18, #93). But they are only one of many numbered operatives, with no prophecy or special bloodline.

On Veyr they are an outsider out of their depth. Their arc moves from detached professional (#6) to someone humbled and changed, and the player's choices decide how far that change goes. This fits the faith principle of a small hero who is never the Christ figure (#170).

Their gear is part exoskeleton, part living organism, part ancient weapon (#19). They start with few abilities and grow through recovered technology and biological adaptation (#48).

*Still open:* expanding the backstory (#89, an approved follow-up task).

## 5. The Echoblade

A living sword surgically bonded to the arm (#96). It switches between energy configurations, gains abilities from components found while exploring (#20), and visibly evolves as it's upgraded (#135). **The Echoblade does the scanning** (C16): the scanner's sensory organ (#55) is part of the blade, not the armor.

### Two parts: the blade and the burden (C12)

**The Echoblade's ancient core is the burden** (#205). The Echoblade is two things:
- **The living blade**, bonded to the hunter.
- **An ancient technological core**, grafted in by the Concord. The core:
  - grants the most powerful abilities
  - "suggests" itself at weak moments (#186)
  - reports on the hunter to the Concord (#155)

In the final act the player may purge the core. That is the path to the true ending, and it leaves them a humbler living blade. The blade itself never feeds on kills (#24 stays denied).

### Seven energy types (C14)

The decision in C14 was to use these names everywhere (#206). Each type opens a matching color-coded door seal, and each has both a combat use and an exploration use (#98, #115).

| Type | Color | Uses |
|---|---|---|
| **Aether** | — | Starting beam; activates machinery |
| **Pyre** | Red | Burns organic barriers; melts frozen mechanisms |
| **Verdance** | Green | Interacts with organisms; wakes biological machinery |
| **Volt** | Yellow/purple | Powers generators; stuns machines; disables shields |
| **Solace** | White/gold | Reveals hidden architecture; temporary bridges; weakens shadow enemies |
| **Umbral** | Black | Manipulates Shadow World structures; passes dimensional barriers |
| **Frost** | White | Freezes objects and liquids |

- **Combination locks:** late-game doors need two energies in sequence (#115).
- **Layered defenses:** enemies that need more than one energy, e.g. freeze an armored shell with Frost, then strike with Pyre (#59, #206).

### Ranged attack (C13)

**Crescent swing only.** Swinging the blade releases a crescent of light (#23), and the charged attack is a ranged crescent (#58). The blade doesn't transform into a separate ranged form.

*Still open:* the upgrade list (#99), Biological Assimilation (#133), and designing the upgrade system itself (#91, an approved follow-up task).

## 6. The Light World and the Shadow World

### What the Shadow World is (C1)

**The Shadow World is the Dreamlands overtaking Veyr** (#195).
- **The Light World** is Veyr as it was.
- **The Shadow World** is Veyr after **the Shadowing** (#95), the Dreamlands (the Sleeper's dream) bleeding into reality (#34).
- The Shadow World takes everything that was planned for the Dreamlands: palette, impossible geometry, soundscape, dream-born inhabitants, and the influence of *The Dream-Quest of Unknown Kadath* (#25, #72, #75, #88).
- "Dreamlands" survives as the in-world name scholars such as the Vaelith use for the source of the Shadow.
- Neither world is safe.

### Room layout (C2)

**Rooms share a footprint across the worlds** (#196). Every room exists in both worlds with the same footprint and door positions, as in Metroid Prime 2: Echoes (#73).

Everything inside the room differs: objects, platforms, hazards, enemies, water levels, lighting and materials (#101). Counterpart pairs, such as upside-down forests and impossible palaces (#26), and shared landmarks (#33) come from those differences, not from different geography.

### Switching worlds (C3)

**Only at fixed portals:** mirrors, and dream-inducing organisms placed in rooms (#27). There is no switch-anywhere upgrade. **Astral Projection** (#54) is a limited exception for specific puzzles: your body stays behind while your mind crosses over.

### How the worlds interact

- A place blocked in one world can open up through the other (#28).
- Actions in one world can affect the other, used sparingly and with a lore reason (#105).
- Each world is reachable only from within itself, so nothing is shot through the boundary (your note on #100).
- Some enemies exist or can be harmed in only one world (#30).
- Memory architecture reshapes to open new routes (#29).
- A door may lead somewhere different depending on which way you approach it (#31).

## 7. World structure and exploration

- **Interconnected, not open world:** a large world that unfolds region by region, like Metroid Prime 1/2. Rooms connect through doors with gated locks (#41).
- **Region template:** every region has (#42):
  - its own look and ecosystem
  - a civilization and history
  - a central mystery
  - several interconnected areas
  - a major creature or boss
  - a Shadow World version
- **Room types:** combat, puzzle, exploration, boss, safe, traversal, archive, transition, and hunting rooms (#114).
- **Shortcuts** loop back to region entrances, in the style of Souls and Prime (#116).
- **Regions change on revisits** as the Sleeper's influence escalates. The change is driven by plot progress, not time spent (#64, and your note on denied #32).
- **The map** shows rooms and connections, with colored door icons, separate Light and Shadow layers plus a combined view, and custom markers. There's no "Echo Map" (#117).
- **Artifact tiers** (#131):
  - Major artifacts unlock energy types and abilities.
  - Minor artifacts are the main source of permanent stat boosts, including max health (C8).
  - Rare relics carry lore.
- **Scan-only secrets:** some things are only found by scanning (#130).

### Abilities: abilities move you, beams open the world (C15)

| Ability | Role |
|---|---|
| **Spectral Sight** | A visor mode for scanning hidden things (#49) |
| **Kinetic Dash** | Crosses gaps and evades attacks (#50) |
| **Phase Step** | A dodge through enemies or thin barriers (#51) |
| **Gravity Anchor** | Traverses unusual surfaces (#52) |
| **Biological Resonance** | A scan effect on organisms (#53) |
| **Astral Projection** | Limited, puzzle-specific crossing into the Shadow World (#54) |

The energy beams handle doors and puzzle objects.

*Still open:* the region list. There are two competing sets:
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

Also open are the overworld chain linking regions (#113) and the cathedral bell puzzle (#103).

## 8. Combat, enemies and bosses

- **Deliberate and weighty:** positioning and observation matter more than acrobatics (#57).
- **Moveset:** light attack, energy-infused heavy attack, charged crescent, configuration switch, parry and dodge. There's **no finisher**, and defeated enemies burst into health and ammo pickups, as in Metroid Prime (#58 and your note).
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
- **Echo Doppelgangers** are the secondary antagonist, like Dark Samus (#153). Echoes of the hunter first appear as glimpses, then as rivals with their own upgrades. The doppelganger is also the pursuer you can spare: it warns you about your own power, and in the true ending it helps you purge the core (#187).
- **Fusion-style set pieces:** labs of failed Echoblade replicas, mimics, and areas where some abilities are temporarily lost (#157).

## 9. Contracts, scanning and mercy

- **Concord contracts** are a core mechanic. Each lists the target's ID, last known location, threat class, known biology, research objectives and reward (#60).
- **The Hunter's Journal** replaces a dry database with sketches, observations, maps and personal notes that change as you learn (#78).
- **Scanning** is done by the Echoblade. It analyzes anatomy, weaknesses, inscriptions, architecture, hazards, anomalies, history and customs (#55, C16).

### Mercy unlocks at the climax (C8, #201)

- **Contracts target creatures, never people.** Before the climax, every contract is scan-and-kill (#61).
- **Humanoid fights:** encounters with the Kharuun (#37) and with rival hunters, the Collectors (#119), are duels that end in defeat rather than death, or are against corrupted individuals. This fits "fight corruption, not people" (#191).
- **After the Concord's agenda is revealed,** the player can spare creatures and redeemable bosses.
- **Max health** comes mainly from minor artifacts (#131). Acts of mercy after the climax grant a few extra health upgrades.

## 10. Checkpoints and death

### Echo Anchor lamp shrines (C11, #204)

Checkpoints are small wayside shrines built around an ancient lamp, the Echo Anchor, which stabilizes the boundary between worlds. They are quiet and beautiful, not churchy.
- Lighting a new one spreads a little light into the surroundings.
- They save, heal, offer fast travel and Echoblade upgrades.
- Resting respawns ordinary enemies.
- They are not portals between worlds (C3).

### Death reloads the last checkpoint (C10, #203)

- On death you wake at the last shrine, with the world state of that save.
- Waking is framed visually as being raised rather than a game over (#178), but that is framing only: NPCs don't remember your deaths.
- There's no despair dimming and no dropped currency.
- **Stewardship** (#180): ammo you offer at shrines is restored when you revive. The game keeps a generosity-over-hoarding theme while staying simple.

## 11. Story, antagonist and endings

### The Sleeper

- **The Sleeper** (#62, #199) is a vast created being whose dreams warp Veyr. The Vaelith wrongly think it created Veyr; the Concord thinks it's a planet-destabilizing organism.
- **It is waking, and Veyr may be its dream** (#63):
  - If it wakes, Veyr may end.
  - If it dies, the Shadow World may collapse.
  - If it keeps dreaming, the world grows unstable.

### How the story unfolds

- **A looming catastrophe without a timer** (#148), in the spirit of Majora's Mask:
  - regional disturbances
  - NPCs whose routines shift
  - a celestial sign that grows more visible as the story advances
- **Important NPCs speak cryptically** at first, then become understandable as you learn more (#149).
- **Environmental storytelling** (#144):
  - a village barricaded from the inside
  - a battlefield that holds the dead in the Light World and soldiers still fighting in the Shadow World
  - clocks all stopped at the same time
  - an ancient machine that recognizes you
- **Echoes of the past** (C17, #207): scanning residue makes the Echoblade project translucent reconstructions of past events or people. They give only clues and lore; they never fight or deceive. Some figures are distorted or missing, and revisiting a place can reveal another fragment. This one system replaces both Dream Echoes and Echo Recordings.

### Endings (C5, #198)

The Echoblade's core is the burden, and the Sleeper is what's at stake. Which endings are available depends on choices made during play, not on a final dialogue choice (#69).

| Ending | What happens |
|---|---|
| **Preservation** | Obey the Concord and use the Echoblade's full power to suppress the Sleeper. The world survives, but the cycle continues. |
| **Awakening** | Seize the core's power for yourself. The dream collapses. |
| **True ending** (replaces Severance) | Lay down the Echoblade's ancient technology. You may fail at the brink alone. If you spared the doppelganger, it helps you, and deliverance arrives from outside you: the eucatastrophe (#169, #175, #182). |

*Still open:*
- the act structure: five acts (#65) or four (Collector, Echoes, Origin, Unbound; #158)
- extra endings: Convergence, Inheritance and Unbound (#159)
- the twist that the sword and the organization caused the catastrophe (#160)
- the side quests (#138–#143)
- outlining the early-game missions (#90)

## 12. Faith and theme

The Christian layer follows [CHRISTIANITY.md](CHRISTIANITY.md), through a Protestant (Baptist) lens (#190), and is realized through the decisions above: cosmology (C6), religion (C7), the burden (C12), mercy (C8) and the endings (C5).

- **Theology lives in the mechanics.** For every system, ask what doing it a hundred times teaches (#165).
- **Applicability, not allegory.** No sermons and no one-to-one "this character is Jesus" figures (#166).
- **Break the loop with grace from outside.** The way through is laying down power, not seizing it (#167). This is the true ending.
- **An earned eucatastrophe.** The catastrophe must be real, and the player should nearly fail (#169).
- **The hero is small and never the Christ figure** (#170, #202).
- **Providence with freedom.** Unseen guidance sets up choices without making them (#174).
- **Victory belongs to God, not the player** (#175).
- **Never force sacred acts, and never base enemies on real-world peoples or faiths** (#176).
- **Ordinary things made wondrous:** bread, water, light, trees (#172).
- **Visible souls:** spiritual states shown through light, color, sound and posture. Blessed places get open vowels in their names; corrupted ones get harsh sounds (#173).
- **Dungeons as descents** with biblical shapes but no biblical names: a beast's belly, a drowned city, a furnace with a fourth figure, a final harrowing (#184).
- **The idolatry knight:** a sincere knight chases a created light and is saved only by being found (#185).
- **Write the mythology first:** a creation and fall myth, the previous age, and the origin of the burden. Reveal them in Souls-style fragments (#192).

### Fellowship (C18)

**There is no online co-op.** Companions are NPCs only. Field exploration stays solitary, in the spirit of Shadow of the Colossus and Metroid Prime (#7, #86).

> **Still open:** the fellowship idea itself (#183) is marked **Revisit**. Decide whether NPC companions whose friendships deepen stay in the game, now that co-op is gone.

## 13. Art and audio

- **Style:** low-poly, Morrowind-like models with atmospheric lighting, strong silhouettes and carefully chosen textures (#70 and your note).
- **Light World:** muted greens, browns, grays and blues, heavy fog, strong directional light, and only deliberate glows (#71). Lighting is warm and natural, vegetation green and overgrown, architecture stone and wood, water reflective (#161).
- **Shadow World:** the Dreamlands palette (#72, C1).
  - Deep purples, pale blues, desaturated pinks, unnatural greens and near-black spaces.
  - Black and bioluminescent vegetation; fused, organic architecture; black water that is sometimes suspended (#161).
  - **Only the Shadow World has impossible geometry**, as a nod to Lovecraft.
- **Shared geometry:** both worlds reuse the same room footprints with different objects and materials (#73, #196).
- **Audio:**
  - The Light World has orchestral drones, medieval instruments, wind and wildlife, and biomechanical sounds (#74).
  - The Shadow World has the Dreamlands soundscape: reversed textures, distant choirs, melodies that shift on revisits (#75), and stray sounds from the Light World (#77).
  - Each region has one theme with a version for each world, crossfading when you switch (#162). Music plays throughout, since you denied #76.

## 14. Technology

- **Stack:** pygame-ce, ModernGL (OpenGL 4.3) and NumPy. You've ruled out switching to Godot (#194).
- **Asset tools** (from [text/notes.txt](../text/notes.txt)): Tripo3D, Meshy and PixelLab for art, and ElevenLabs for voice.
- **Still open:**
  - data-driven rooms that store both world states and share geometry (#163); this fits the shared-footprint decision (C2)
  - two candidate vertical slices: a corner of the Verdant Expanse (#164), or a faith-themed slice (#193). The faith slice included a death-dimming loop and a home village, which are now cut (C10, #188), so it needs trimming if chosen.

## 15. Still open

There are no open conflicts. What remains is undecided:

| Area | Open item |
|---|---|
| Title | *Shadow Echoes* (fits C1) or *Echoes of the Dreamlands* (the idea queue's name) |
| Story | Five-act (#65) or four-act (#158) structure; extra endings (#159); the twist (#160); early missions (#90); what the Concord's hidden agenda is (#197) |
| Regions | Two competing region sets (#43–#47 or #106–#112); overworld chain (#113) |
| Quests and factions | Six side quests (#138–#143); Shadow Echoes factions (#137) |
| Echoblade | Upgrade list (#99); Biological Assimilation (#133) |
| Economy | Research specimens instead of currency (#127) |
| Puzzles | The cathedral bell puzzle (#103) |
| Companions | The fellowship idea (#183, marked Revisit) |
| Production | Data-driven rooms (#163); vertical slice (#164 or #193) |

### Loose ends from the resolutions

These won't change the plan, but they will keep the trackers in step with it:
- **#21 and #22**, the old five-configuration set, are still **pending**. C14 decided to deny them.
- **#55, #59 and #115** still have their old text. Their notes record the decisions ("the Echoblade scans", "Frost/Pyre example", "add a Frost seal"), and #206 carries the final version.

## 16. Ruled out

These ideas were denied, with your reasons or the conflict that settled them, so they don't creep back in:

- **The weapon:**
  - a sword with a biological cost that feeds on kills (#24)
  - a sword made from an earlier hunter (#67)
  - a transforming ranged mode (#126, C13)
  - a final evolution choice (#136)
  - Echo Stagger (#118)
- **The worlds:**
  - switching worlds anywhere (#102, C3)
  - dream corruption that grows with time spent (#32); distortion follows the plot instead
  - shots through the world boundary (#100)
  - Echo Imprinting (#104)
- **Progression and research:**
  - max health mainly from mercy (#181, C8: mostly from artifacts instead)
  - scans that reveal more over time (#56)
  - species research sets (#128: too complex)
  - unreliable organization data (#129)
  - skill trees (#132: none)
  - reality-bending artifacts (#134: too complicated)
- **Death and checkpoints:**
  - despair dimming (#179, C10)
  - dropping currency on death (#147)
  - separate Echo Anchors and wayside chapels (#146, #177), merged into #204
  - sacramental gift items (#189)
- **Story and setting:**
  - separate Dream Echoes and Echo Recordings (#82, #145), merged into #207
  - the lost-hunters twist (#66)
  - a protagonist from a hostile alien species (#92)
  - the Mnemonic Authority (#94)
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
  - online co-op (C18)
  - music that isn't always playing (#76)
  - Eternal Darkness and Hyper Light Drifter as study references (#84, #85)
  - Godot (#194)

## 17. Next steps

1. **Tidy the trackers:** deny #21 and #22, and update the old text of #55, #59 and #115 (see [§15](#15-still-open)).
2. **Pick the title.**
3. **Define the Concord's hidden agenda** (#197). The climax, mercy and the endings all hinge on it.
4. **Choose the act structure and the region set** (#65/#158, #43–#47/#106–#112), using the region template (#42).
5. **Write the mythology** (#192): the creation and fall, the previous age, the Sleeper's origin, and where the Echoblade's core came from.
6. **Design the Echoblade upgrade system** (#91) around the seven energy types and the core/blade split. Write the protagonist's backstory (#89).
7. **Pick and build a vertical slice** (#164, or a trimmed #193).

Tools:

```sh
python tools/idea_tracker.py         # approve or deny ideas
python tools/conflict_resolver.py    # settle conflicts between approved ideas
```
