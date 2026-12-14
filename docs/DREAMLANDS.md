# Veyr: Echoes of the Dreamlands

A low-poly 3D sci-fi/fantasy action-adventure game about a bounty hunter for a scientific organization that studies the paranormal, equipped with a biomechanically attached sword that sends out beams. Inspired by Metroid Prime 1/2, LoZ: Twilight Princess, and H.P. Lovecraft's Dreamlands cycle. Made using pygame-ce and moderngl (OpenGL 4.3).

> **Status:** in design. The features below are the planned design, not a list of what is implemented.

## Contents

- [Vision](#vision)
- [Setting](#setting)
- [The hunter](#the-hunter)
- [Gameplay](#gameplay)
- [The Dreamlands](#the-dreamlands)
- [Peoples of Veyr](#peoples-of-veyr)
- [Story (spoilers)](#story-spoilers)
- [Art and audio](#art-and-audio)
- [Influences](#influences)
- [Project](#project)

## Vision

On Veyr, science, biology, religion and magic are so intertwined that the inhabitants don't distinguish between them. The physical world blends dark science-fantasy with dark fairy-tale; in the Dreamlands, cosmic Lovecraftian weirdness takes over.

The game rests on five pillars:

1. **Interconnected exploration:** linked regions, hidden passages, ability-gated areas and environmental storytelling.
2. **Two interconnected realities:** the physical world and the Dreamlands have different geography, inhabitants and mechanics, but directly influence one another.
3. **Biomechanical combat:** a unique sword whose energy configurations and upgrades affect both combat and exploration.
4. **Scientific investigation in a fantasy world:** bounty hunting, biological scanning, alien civilizations and ancient technology.
5. **Cosmic mystery and atmosphere:** a universe far stranger than the protagonist first understands.

## Setting

**Veyr** is an ancient planet far from human civilization, medieval in technology and culture but fundamentally alien in its natural history. Its people live in kingdoms, city-states, monasteries, tribal territories and nomadic settlements. Around them are things they can't fully explain: structures that seem grown rather than built, mountains that change position, forests that communicate through light, and dead civilizations whose machinery still works. Civilizations have risen and vanished here many times. Some cultures worship the remains of their technology as gods; others fear them as cursed. Veyr itself may be the physical manifestation of something much larger.

**The Asterion Concord** is the interstellar scientific organization that investigates unusual planets, biological anomalies and reality-threatening phenomena. Its aims are largely rational, but an organism it labels dangerous may be sacred to a native civilization, and an "anomalous infection" may be essential to an ecosystem. Is the hunter protecting the universe, or enforcing the interests of an organization that doesn't understand it?

## The hunter

The protagonist is a licensed Concord hunter: part bounty hunter, xenobiologist, relic investigator, monster hunter and field operative. They arrive as a detached professional and gradually become invested in the civilizations and creatures they were sent to investigate or eliminate, as the line between monster, civilization and ecosystem blurs.

Their gear is a mix of exoskeleton, living organism and ancient weapon. The arm-attached sword is at least partly biological, can change its energy configuration, and gains capabilities from biological and technological components found while exploring.

## Gameplay

### Exploration

Veyr is a large interconnected world that unfolds gradually, rather than a conventional open world. Rooms connect through doors, some with locks that require keys. Each region has its own visual identity, ecosystem, civilization and history, central environmental mystery, interconnected areas, major creature or boss, and Dreamlands version.

The hunter starts with few abilities and gains more through lost technology and biological adaptation:

| Ability | Use |
| --- | --- |
| Spectral Sight | Reveals hidden entities and structures |
| Kinetic Dash | Crosses large gaps and evades attacks |
| Phase Step | Passes temporarily through certain barriers |
| Gravity Anchor | Allows traversal along unusual surfaces |
| Biological Resonance | Communicates with or activates certain organisms |
| Astral Projection | Leaves the body behind to explore a limited Dreamlands area, for puzzles where changing one world changes the other |

### Combat

Combat is deliberate and weighty; positioning and observation matter more than acrobatics.

- **Moveset:** light attack, energy-infused heavy attack, charged attack, configuration switch, parry and dodge.
- **Crescent beam:** swinging the sword releases a crescent of light, the charged ranged attack.
- **Layered defenses:** some enemies need more than one energy configuration, such as one to break a shell and another to strike the exposed body.
- **Pickups:** defeated enemies release biological energy that restores health and ammo.

### Contracts and scanning

Concord contracts are a core mechanic. Each is a scan-and-kill job listing the target's ID, last known location, threat class, known biology, research objectives and reward. Some are simple; others need deep investigation. In *Contract 017: The Warden of the Marches*, for example, the "dangerous anomaly" turns out to be guarding a dormant organism within its ecosystem.

The scanner is a biological sensory organ built into the armor. It analyzes anatomy, weaknesses, inscriptions, architecture, hazards, dimensional anomalies, history and customs.

The **Hunter's Journal** collects sketches, biological observations, maps and personal notes, and changes as the protagonist learns more.

## The Dreamlands

The Dreamlands are a real parallel reality with their own geography, ecosystems, inhabitants, history and physical rules, not a dream sequence.

- **Fixed transitions:** the hunter crosses over only at specific places, through ancient mirrors and giant organisms that induce shared dreams.
- **Shared room spaces:** both worlds use the same underlying room spaces with different objects and environments. Forests grow upside down, ruined castles become impossible palaces, caverns become oceans of darkness, and abandoned villages are inhabited by memories. The world beyond them is not a one-to-one mirror.
- **Cross-world routes:** a place that can't be reached physically may open up through its Dreamlands counterpart.
- **Memory architecture:** buildings and paths formed from ancient memories can be reshaped to open new routes.
- **Spatial inconsistency:** a door may lead somewhere different depending on the direction of approach.
- **World-exclusive creatures:** some enemies can't be harmed in the physical world; others exist only there.
- **Dream Echoes:** encounters with remembered people, creatures or events that offer clues.

Over time, the Dreamlands bleed into the physical world, which may depend on them more than it first appears.

## Peoples of Veyr

Veyr's inhabitants are genuinely alien. Some are allies, some are indifferent, and some actively oppose the Concord.

| People | Description | Role |
| --- | --- | --- |
| **Vaelith** | Tall, translucent-skinned scholars of monasteries and observatories who believe dreams are the foundation of physical existence | Potential allies and sources of lore; some see the hunter as an invader |
| **Kharuun** | Powerful reptilian warrior clans built on hunting, combat and ancestry, who see dangerous creatures as natural | Both enemies and allies |
| **Mycori** | A fungal collective sharing millennia of memory through an underground network, speaking in chemicals, vibration and bioluminescence | Neutral |
| **Nhal** | Aquatic people of the subterranean oceans who sense dimensional disturbances and commune with entities of the deepest Dreamlands | Mysterious, potentially hostile |
| **Somnari** | Dream-born natives of the Dreamlands with unstable bodies, who manipulate memory and perception | Allies, hostiles or incomprehensible |

## Story (spoilers)

<details>
<summary>The Sleeper and the endings</summary>

The main antagonist is **the Sleeper**, an enormous entity beyond the Dreamlands, beyond good and evil and not conventionally alive, whose dreams shape physical reality. The Vaelith think it created Veyr; the Concord thinks it is an extradimensional organism that can destabilize planets.

The Sleeper is waking, and Veyr may be its dream. If it wakes, Veyr may cease to exist. If it dies, the Dreamlands may collapse. If it keeps dreaming, the world grows unstable. Some civilizations depend on it, and the Concord may want to capture and study it. Its influence begins with strange dreams, celestial phenomena and mutations, then changes whole regions, so revisited places have altered geography, inhabitants and conditions.

There are three endings, determined by discoveries, faction relationships and decisions throughout the game rather than by a final dialogue choice:

- **Preservation:** the Sleeper is kept from waking. The physical world is saved, but the Dreamlands stagnate.
- **Awakening:** the Sleeper wakes, transforming Veyr.
- **Severance:** the worlds are separated. Both are saved, but their inhabitants are fundamentally changed.

</details>

## Art and audio

| | Physical world | Dreamlands |
| --- | --- | --- |
| **Palette** | Muted greens, browns, grays and blues, with limited, deliberate glow | Deep purples, pale blues, desaturated pinks, bright whites, unnatural greens and near-black spaces with isolated lights |
| **Forms** | Ancient and tangible: angular rocks, stylized vegetation, large architectural silhouettes, heavy fog and strong directional light | Ancient and unnatural: angular mountains, castles stretching into the sky, oceans suspended overhead |
| **Sound** | Low orchestral drones, medieval-inspired instruments, wind and wildlife, metallic and biomechanical sounds, sparse melodies | Reversed textures, distant choirs, unusual percussion, melodies that change on revisits, and stray sounds from the physical world |

Low-poly models in the style of *Morrowind* are paired with atmospheric lighting, strong silhouettes and carefully chosen textures. Impossible geometry, a nod to Lovecraft, appears only in the Dreamlands.

## Influences

- **Metroid Prime 1/2:** interconnected exploration, scanning and paired worlds
- **The Legend of Zelda: Twilight Princess:** dark fairy-tale tone and paired worlds
- **H.P. Lovecraft's Dreamlands cycle**, especially *The Dream-Quest of Unknown Kadath*: dream geography, strange cities and alien inhabitants
- **The Elder Scrolls III: Morrowind:** alien cultures, ecology, architecture and religions, and model style
- **Dark Souls II:** interconnected world design, unusual kingdoms and remnants of ancient civilizations
- **Shadow of the Colossus:** isolation, monumental architecture, the hunter/hunted relationship and betrayal of the natural order

## Project

Next design steps are the protagonist's backstory and the sword's upgrade system.

Design ideas and their approval state live in [design/ideas.json](design/ideas.json), managed with the idea tracker:

```sh
python tools/idea_tracker.py                                # open the GUI
python tools/idea_tracker.py list --status approved --full  # list approved ideas
```

See [credits.txt](credits.txt) for credits.
