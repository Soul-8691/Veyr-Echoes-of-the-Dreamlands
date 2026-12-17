# Veyr: Echoes of the Dreamlands

A low-poly 3D action-adventure with Soulslike combat and Metroid Prime-style exploration. You play **Veyr-07**, a field researcher for the Asterion Concord. With a living, biomechanical sword called the **Echoblade**, you scan the dangerous creatures of the ancient planet Veyr so that they can be destroyed. Below Veyr lie the **Dreamlands**, where ritual offerings open the way into procedurally generated dungeons. Those dungeons hold the ruins and mistaken faiths of civilizations long gone. Little by little, you come to understand what your research has been used for.

Built with pygame-ce, ModernGL (OpenGL 4.3) and NumPy.

## Inspirations

- **Bloodborne:** its Chalice Dungeons and the rituals that open them, and its bosses with disturbing second phases.
- **Metroid Prime 1 and 2:** small rooms gated by upgrades, backtracking, scanning, and two worlds that share one map (Echoes).
- **Dark Souls I:** weighty combat and an interlocking world that loops back on itself through shortcuts.
- **The Legend of Zelda** (especially *A Link to the Past* and *Twilight Princess*) and **The Lord of the Rings:** a Christian structure told through the world rather than preached, a fallen land that is still good, and a light world paired with a shadow world.
- **H. P. Lovecraft's Dreamlands**, especially *The Dream-Quest of Unknown Kadath*: dream geography, impossible architecture and alien inhabitants.
- **Shadow of the Colossus:** the tragedy of destroying something good without knowing it.
- **The Elder Scrolls III: Morrowind:** genuinely alien cultures and religions, and the look of its models.

## Pillars

1. **Interconnected exploration.** Rooms are joined by locked doors that need upgrades you find later, and old places open up from new angles.
2. **Two realities.** Veyr has a Light World and a Shadow World, and below both lie the Dreamlands.
3. **Biomechanical combat.** One living sword is your weapon, your key, your scanner and your research instrument.
4. **Scientific investigation in a fantasy world.** You catalogue creatures, ruins and civilizations through scans and contracts.
5. **Cosmic mystery.** The universe is far stranger than the Concord believes.

The game leans heavily on **combat and puzzle-solving**. Lore is moderate: it's present and rewarding, but never so heavy that it gets in the way.

## The world

### Veyr

Veyr is an ancient planet far from human space. Its peoples live in kingdoms, city-states, monasteries, tribal lands and nomadic settlements, and their technology is medieval. The planet's natural history, though, is alien. Some of what you find there:

- structures that seem grown rather than built
- mountains that shift
- forests that speak in light
- dead civilizations whose machines still run

The inhabitants make no distinction between science, biology, religion and magic. Civilizations have risen and fallen many times. Some worship the technology left behind; others fear it as cursed.

The world is fallen but still good. Corruption is a sickness on a world meant to be bright, and its monsters are twisted creatures, never stand-ins for real-world peoples.

### The Sleeper and the Shadowing

The **Sleeper** is an immense being beyond the Dreamlands whose dreams shape physical reality. It is created, not the Creator, though many cultures worship it as a god. The Sleeper is waking, and Veyr itself may be its dream:

- If it wakes, Veyr may end.
- If it dies, the Dreamlands may collapse.
- If it keeps dreaming, the world grows less stable.

The **Shadowing** is the Dreamlands bleeding into Veyr. Every place in the waking world exists in two states:

- **The Light World** is Veyr as it was.
- **The Shadow World** is Veyr where the dream has taken over. It has the Dreamlands' palette, impossible geometry, sounds and dream-born inhabitants.

The world's true **Source** is good and mostly unseen. It works through grace and providence. The Lovecraftian horror is what reality looks like when it is cut off from that Source.

### The Asterion Concord

An interstellar scientific organization that studies anomalous planets and contains threats to existence. It speaks in a soft vocabulary and never says "kill". Instead it says *resolve*, *retire*, *sanitize* and *close the file*, and killing is "specimen retrieval".

The Concord sends its orders through the Echoblade itself. Most of its staff believe in its rational mission, but its leadership has a hidden purpose for Veyr, which is revealed at the climax.

### Peoples and factions

Every species on Veyr is genuinely alien, and each may be an ally, indifferent, or opposed to the Concord.

| People | Description |
|---|---|
| **Vaelith** | Tall, translucent scholars of monasteries and observatories. They believe dreams underlie all existence, and they wrongly believe the Sleeper made Veyr. |
| **Kharuun** | Reptilian warrior clans built on hunting and ancestry, who resent the Concord's culling of creatures. Fights with them end in defeat, not death. |
| **Mycori** | A fungal collective sharing millennia of memory through an underground network. |
| **Nhal** | Aquatic people of the subterranean oceans who sense dimensional disturbances. |
| **Somnari** | The dream-born: natives of the Dreamlands with unstable bodies who reshape memory and perception. |

Factions cut across the peoples:

- **The Remnants**, survivors who are rebuilding.
- **The Veiled**, who have adapted to the Shadow World.
- **The Ascendants**, who welcome the Shadowing as a transformation.
- **The Wardens**, ancient regional guardians.
- **The Asterion Concord** itself.

Each region and civilization explains the Shadowing in its own way.

## The protagonist

**Veyr-07** is a skilled Concord operative, officially a field researcher and in practice a hunter. They are one numbered asset among many, with no prophecy and no special bloodline, and on Veyr they are an outsider out of their depth. Their gear is part exoskeleton, part living organism and part ancient weapon.

Veyr-07 begins as a detached professional. Over the game they become humbled and changed, and the player's choices decide how far that change goes.

## The Echoblade

The Echoblade is a living sword bonded to the arm. It fights, scans, opens doors and talks to ancient technology, and it visibly evolves as it is upgraded. It is made of two parts:

- **The living blade**, which belongs to the hunter.
- **An ancient technological core**, grafted in by the Concord. The core grants the strongest powers, "suggests" itself at your weakest moments, and quietly reports on you. It is the game's burden, the tempting object with a will of its own.

### Energy types

Each energy type has a use in combat and a use in exploration, and each opens matching color-coded door seals. Late in the game, combination locks need two energies in sequence. Some enemies wear layered defenses, for example a shell you freeze with Frost and then strike with Pyre.

| Energy | Uses |
|---|---|
| **Aether** | The starting beam; activates machinery |
| **Pyre** | Burns organic barriers; melts frozen mechanisms |
| **Verdance** | Interacts with organisms; wakes biological machinery |
| **Volt** | Powers generators; stuns machines; disables shields |
| **Solace** | Reveals hidden architecture; makes temporary bridges; weakens shadow creatures |
| **Umbral** | Manipulates Shadow World structures; passes dimensional barriers |
| **Frost** | Freezes objects and liquids |

### Upgrades and abilities

You start with little and grow through recovered technology and biological adaptation. Artifacts come in three tiers:

- **Major artifacts** unlock energy types and abilities.
- **Minor artifacts** give permanent boosts and are the main source of extra health.
- **Relics** are rare and carry lore.

Abilities move you, and the beams open the world:

| Ability | Effect |
|---|---|
| **Spectral Sight** | Reveals hidden things while scanning |
| **Kinetic Dash** | Crosses gaps and evades attacks |
| **Phase Step** | A dodge through enemies or thin barriers |
| **Gravity Anchor** | Traverses unusual surfaces |
| **Biological Resonance** | A scan effect that communicates with or activates organisms |
| **Astral Projection** | Sends your mind into the other world for specific puzzles while your body stays behind |

The Echoblade's upgrades are found in the waking world, not in the Dreamlands dungeons.

## The waking world

The waking world is a small, hand-built world. Like Dark Souls I, it is interconnected around the Concord's field station, nearby ruins and the lamp shrines, with shortcuts that loop back on themselves. The story, the NPCs and the major reveals all take place here.

- **Rooms** are relatively small, and each has a purpose. Room types include combat, puzzle, exploration, boss, safe, traversal, archive, transition and hunting rooms. Locked doors lead from room to room.
- **Every room exists in both worlds** with the same footprint and door positions, as in Metroid Prime 2. What changes is everything inside: objects, platforms, hazards, enemies, water, lighting and materials.
- **Crossing between worlds** happens only at fixed portals: ancient mirrors and dream-inducing organisms.
- **The worlds affect each other.** A route blocked in one world may open through the other, some creatures exist or can be harmed in only one world, and memory architecture reshapes itself to open new paths. Actions in one world occasionally echo in the other.
- **Each area has its own identity:** a look, an ecosystem, a civilization and history, a central mystery, and a major creature.
- **The world changes as the story advances.** As the Sleeper stirs, places you revisit are altered. There is no timer; the change follows the story.
- **The map** shows rooms, connections and colored door seals, with separate Light and Shadow layers, a combined view and custom markers.

## The Dreamlands dungeons

Below the waking world, the Dreamlands hold the ruins of civilizations that are gone. These dungeons are procedurally generated, so each playthrough is different, and **all of them are optional**. Each dungeon exists in a single state: switching between the Light and Shadow Worlds belongs to the waking world.

### Opening the way

- **Dreaming Vessels.** You open a dungeon by placing an ancient urn, a Dreaming Vessel, at a lamp shrine and making an offering into it. The vessel decides which civilization you enter and how deep the dungeon goes; the offering decides whether the way opens. One vessel opens one dungeon.
- **What you offer is what you took.** Offerings are made from the species you have scanned and killed: specimen samples, relics and biological energy. The Concord calls them "calibration samples". Late in the story you realize that every door into the Dreamlands has been opened with the dead.
- **Stewardship, not payment.** An offering should feel like giving something up, not buying a ticket. The Concord's offerings are transactions. The last offering of the game is a gift.
- **Rites.** Extra offerings add optional rites that make a dungeon harder in exchange for better finds. Examples:
  - **Rite of Fasting:** no healing drops.
  - **Rite of Silence:** no map.
  - **Rite of Shadow:** the dungeon starts in its Shadow World state.
  - **Rite of the Hunt:** an apex creature stalks you from room to room.
- **Dream sigils.** Each dungeon has a short sigil you can write down, so you can open it again in a later playthrough or share it with friends.

### Inside a dungeon

- **Layered descents.** Each dungeon has three or four layers, and each layer ends in a boss or guardian. The deeper you go, the older the age of the civilization you're in. The dungeons take biblical shapes without biblical names:
  - a beast's belly
  - a drowned city
  - a furnace where a fourth figure walks beside you
  - a final harrowing
- **Sealed vaults.** A dungeon stays as it was generated. Wings sealed with energy types you don't yet have hold its best rewards, so a new energy makes old dungeons worth revisiting.
- **Puzzles** are contained within single rooms, so any layout works. They use energy seals, scanning for hidden mechanisms, and each civilization's own symbols.

### Civilizations and their faiths

Every dungeon civilization has its own beliefs, values and religion. Each one worshipped something real but saw it wrongly. The Sleeper was taken for a creator; ancient technology was taken for holy relics. By comparing what different peoples believed, the player works out what really happened.

- **Architecture shows belief.** Sleeper-worshippers dug downward toward the dream; technology-worshippers raised cathedrals around machines. You should be able to guess a people's faith from a single room.
- **Bosses are what a people worshipped:** the creature they took for a god, their high priest, the guardian of their holiest place. Facing a boss means meeting the truth behind a religion, and that truth is often sadder or stranger than its believers thought.
- **One small civilization saw rightly.** It looked past the Sleeper to the unseen Source. Its dungeons are the plainest of all, and the most beautiful.
- **Each civilization fits on one page:** what its people worshipped, what they valued, how they fell, what they got wrong, and one sentence of what was actually true.

## Combat

Combat is a deliberate, weighty Soulslike. The sword feels powerful, but enemies are dangerous enough that positioning and observation matter. The game is played in **third person**. It switches to **first person** only while you scan.

- **Moveset:** a light attack, an energy-infused heavy attack, a charged crescent of light that serves as the ranged attack, an energy switch, a parry and a dodge. Fallen enemies burst into health and ammo pickups.
- **Enemies:**
  - The families are the Shadowborn, Organics, Sentinels, Echoforms, Apex Predators and the Collectors, who are rival hunters.
  - Enemies stalk, play dead, flee, call for help, hunt in packs, follow you between rooms, and behave differently in each world.
  - Some creatures are met long before you can beat them, and some cosmic entities aren't hostile at all.
  - A simple ecosystem has creatures hunting each other and returning to their nests.
- **Bosses** are discoveries rather than health bars: colossal beasts, ancient guardians, organisms with organs to destroy, dimensional entities, rival hunters and machine intelligences. Many of them have disturbing second phases.
  - Some bosses are the last of their kind, fought in their own homes among nests and graves.
- **The Echo Doppelganger** is the secondary antagonist. It is an echo of the hunter: glimpsed at first, later met as a rival. It is also the pursuer you can choose to spare, and it warns you about your own power.
- **Fusion-style set pieces** include labs full of failed Echoblade replicas, creatures that mimic scanned signatures, and stretches where you lose some of your abilities.

## Scanning, contracts and mercy

- **Scanning** drops you into first person with the Echoblade raised, sending out pulses. You can't dodge or block while you scan, so scanning a boss means finding a safe window in its pattern. Scans reveal anatomy, weaknesses, inscriptions, architecture, hazards, history and customs, and some secrets can only be found by scanning.
- **Completing a scan sends the file.** The Concord sets the creature's threat class and sends back an order to exterminate it. Your own research is what condemns each species. Early in the game that feels like progress; later it feels like signing a warrant.
- **Concord contracts** are a core mechanic. Each one lists the target, its last known location, its threat class, its known biology, research objectives and the reward. Contracts target creatures, never people, and before the climax every contract is scan-and-kill.
- **The Hunter's Journal** collects sketches, observations, maps and notes that change as you learn more.
- **Mercy unlocks at the climax.** Once the Concord's true purpose is revealed, you can spare creatures and redeemable bosses. A few acts of mercy grant extra health.

### The tragedy

Like Shadow of the Colossus, the game lets you help drive a benevolent race to extinction without knowing it. It never says these creatures are good; it shows them:

- They don't attack first.
- They shield something when they're hit.
- They return to their dead.
- Their death music mourns.
- The light dims a little each time one falls.

Their inscriptions can only be fully read after the climax, when it is too late.

## Shrines and death

**Echo Anchors** are small wayside shrines built around an ancient lamp that steadies the boundary between worlds. They are quiet and beautiful.

- Lighting a new one spreads a little light into the area around it.
- They save, heal, offer fast travel and Echoblade upgrades, and receive Dreaming Vessels.
- Resting at one respawns ordinary enemies.
- Ammo you offer at a shrine is restored when you revive.

When you die, you wake at the last shrine you rested at, with the world as it was when you saved. Waking is framed as being raised, not as a game over, and you drop no currency.

## Story and endings

- **Arrival:** Veyr-07 lands on Veyr to work through the Concord's contracts.
- **The Concord's voice:** orders arrive through the sword. Later come messages the Concord denies sending, and the discovery that it has been collecting data on you.
- **A looming catastrophe without a timer:** disturbances spread, NPCs shift their routines, and a sign in the sky grows clearer as the story advances.
- **Cryptic NPCs** become understandable as you learn more.
- **Echoes of the past:** scanning residue makes the Echoblade project translucent reconstructions of past events. They give clues and lore only. Some figures are distorted or missing, and returning to a place can reveal another fragment.
- **Environmental storytelling:**
  - a village barricaded from the inside
  - clocks all stopped at the same hour
  - a battlefield where the dead lie in one world and soldiers still fight in the other
  - an ancient machine that recognizes you
- **The idolatry knight:** a sincere knight chases a created light instead of its Source, and can only be saved by being found.

### Endings

Which ending you reach depends on how you played, not on a final dialogue choice.

| Ending | What happens |
|---|---|
| **Preservation** | Obey the Concord and use the Echoblade's full power to suppress the Sleeper. The world survives, but the cycle continues. |
| **Awakening** | Seize the core's power for yourself. The dream collapses. |
| **True ending** | Lay down the Echoblade's ancient technology. The final offering is the core itself, the one thing you were told never to give up. You may fail at the brink alone. If you spared the doppelganger, it helps you, and deliverance arrives from outside you. |

The true ending is a eucatastrophe: the sudden joyful turn when all seems lost. It is earned by a catastrophe that is real. In it, the ritual that fed on the dead all game ends with the player giving away their own power.

## Faith and theme

The game has a Christian structure, told through a Protestant (Baptist) lens. It follows Tolkien's method of applicability rather than allegory, and Zelda's habit of building visible in-world religions.

- **Two layers of religion.** On the surface, Veyr's cultures have constructed religions, with temples, priests and rites, and none of them preaches to the player. Underneath, the Christian meaning lives in the mechanics, the symbols and the ending, and is never stated outright.
- **Faith is in what you do,** not in the set dressing. For every system, ask what doing it a hundred times teaches.
- **Grace from outside.** The game uses the Souls structure of a dying world caught in a loop, then breaks the loop. The way through is self-giving, not seizing power, and victory belongs to God, not to the player.
- **The hero is small,** and never a Christ figure.
- **Providence with freedom.** Unseen guidance sets up choices without making them.
- **Generosity over hoarding.** What you give away is kept.
- **Sacred acts are always optional,** and no enemy is ever built on a real religion or people.
- **Inner consistency.** Rules, languages, history and physics stay consistent, and there's no modern slang.

## Art and audio

- **Style:** low-poly models in the manner of Morrowind, with atmospheric lighting, strong silhouettes and carefully chosen textures. Ordinary things such as bread, water, light and trees are made to look wondrous.
- **Moral states are visible.** Blessed places get warm light and names with open vowels. Corrupted places get harsh sounds and choking shadow.
- **The Light World:** muted greens, browns, grays and blues, heavy fog, strong directional light and sparing glows. Lighting is warm, vegetation is overgrown, buildings are stone and wood, and water reflects.
- **The Shadow World and the Dreamlands:** deep purples, pale blues, desaturated pinks, unnatural greens and near-black spaces. Vegetation is black and bioluminescent, architecture is fused and organic, and water is black and sometimes hangs in the air. Only the Dreamlands have impossible geometry.
- **Audio:**
  - The Light World has low orchestral drones, medieval instruments, wind, wildlife and biomechanical sounds.
  - The Dreamlands have reversed textures, distant choirs, unusual percussion, melodies that shift when you revisit, and stray sounds from the waking world.
  - Each area has one theme, with a version for each world that crossfades when you switch.

## Project files

- [docs/TO-DO.md](docs/TO-DO.md): the design work still to do.
- [docs/SHADOW_ECHOES.md](docs/SHADOW_ECHOES.md): a detailed design summary (dated 15 December 2026; it doesn't yet include the Dreamlands dungeons).
- [docs/CHRISTIANITY.md](docs/CHRISTIANITY.md): the faith and theme research behind the game.
- [design/ideas.json](design/ideas.json) and [design/conflicts.json](design/conflicts.json): the idea queue and the resolved design conflicts. Open them with `python tools/idea_tracker.py` and `python tools/conflict_resolver.py`.
