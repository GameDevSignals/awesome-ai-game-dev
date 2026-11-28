# NPCs, gameplay agents and playtesting

What can a character learn or remember, and which parts of a level do simulated players actually visit?

[All research topics](README.md)

## Papers in this topic

- [Generative Agents](#paper-2304-03442)
- [Voyager](#paper-2305-16291)
- [Procedural personas for playtesting](#paper-1802-06881)
- [Playtesting beyond fixed personas](#paper-2107-11965)
- [TextWorld](#paper-1806-11532)

<a name="paper-2304-03442"></a>

## Generative Agents: Interactive Simulacra of Human Behavior

Joon Sung Park et al. · 2023 · arXiv v2

The simulation uses memory, reflection and planning for social agents. Read how information spreads between characters to design tests of what an NPC could plausibly know.

**Suggested test.** Tell a secret to one NPC and log every later conversation. Label the first moment a second character could legitimately repeat it.

[Paper](https://arxiv.org/abs/2304.03442v2)

<a name="paper-2305-16291"></a>

## Voyager: An Open-Ended Embodied Agent with Large Language Models

Guanzhi Wang et al. · 2023 · arXiv v2

An agent plays Minecraft using a curriculum, a reusable skill library and feedback from the environment. Inspect which learned routines transfer to a fresh game state.

**Suggested test.** Teach one collecting routine, reset to a new world and record successful reuse, retries and any assumptions about the old location.

[Paper](https://arxiv.org/abs/2305.16291v2) · [Code](https://github.com/MineDojo/Voyager)

<a name="paper-1802-06881"></a>

## Automated Playtesting with Procedural Personas through MCTS with Evolved Heuristics

Christoffer Holmgård et al. · 2018 · arXiv v1

Archetypal players are implemented with Monte Carlo tree search and evolved decision heuristics. Different preferences can expose different routes through the same content.

**Suggested test.** Run a reward seeker and an exit seeker through a small dungeon with the same search budget. Mark rooms visited by just one of them.

[Paper](https://arxiv.org/abs/1802.06881v1)

<a name="paper-2107-11965"></a>

## Playtesting: What is Beyond Personas

Sinan Ariyurek, Elif Surer, Aysu Betin-Can · 2021 · arXiv v2

The paper explores playtesters whose goals can change and how memory of earlier runs affects exploration. Look at coverage across repeated sessions.

**Suggested test.** Run a tester three times with persistent memory and three times with resets. Compare newly discovered routes at equal action budgets.

[Paper](https://arxiv.org/abs/2107.11965v2)

<a name="paper-1806-11532"></a>

## TextWorld: A Learning Environment for Text-based Games

Marc-Alexandre Côté et al. · 2018 · arXiv v2

The generator builds a world and a quest whose conditions the game can check. A repeatable text adventure gives an agent developer a way to compare action sequences against the resulting world state.

**Suggested test.** Use the same quest seed for both runs. Have one agent skip a required pickup and record whether its success message agrees with the game's own completion signal.

[Paper](https://arxiv.org/abs/1806.11532v2) · [Author repository](https://github.com/microsoft/TextWorld)
