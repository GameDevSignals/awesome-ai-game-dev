# Coding agents in game engines

What proves that an AI-authored feature works when the game runs, including on a second client?

[All research topics](README.md)

## Papers in this topic

- [GameDevBench](#paper-2602-11103)
- [GameCraft-Bench](#paper-2606-17861)
- [GameEngineBench](#paper-2607-03525)
- [SWE-Game](#paper-2609-33678)

<a name="paper-2602-11103"></a>

## GameDevBench: Evaluating Agentic Capabilities Through Game Development

Wayne Chi et al. · 2026 · arXiv v2

Tutorial-derived tasks ask coding agents to work on game projects with visual assets. The comparisons using image and video feedback are directly relevant to editor automation.

**Suggested test.** Give an agent one sprite-transition bug. Replay identical inputs with a text log alone and with a play-mode capture, then verify the transition in the engine.

[Paper](https://arxiv.org/abs/2602.11103v2)

<a name="paper-2606-17861"></a>

## GameCraft-Bench: Can Agents Build Playable Games End-to-End in a Real Game Engine?

Tongxu Luo et al. · 2026 · arXiv v1

This benchmark asks for complete playable Godot games and evaluates replayed interactions against a rubric. Read the criteria for both functional behavior and player feedback.

**Suggested test.** Specify a small pick-up-and-exit game. Replay the intended route and save separate checks for item collection, visible feedback and completion.

[Paper](https://arxiv.org/abs/2606.17861v1) · [Author project](https://tongxuluo.github.io/gamecraft-bench-website/)

<a name="paper-2607-03525"></a>

## GameEngineBench: Full-Session Verification of Coding Agents in a Networked Game Engine

Brian La et al. · 2026 · arXiv v3

Tests run inside Unreal Engine 5 sessions and can inspect authoritative and replicated client state. The full-session verification section shows how a feature can compile and still fail for another player.

**Suggested test.** Trigger one networked action with two clients. Assert server state and the second player's observable state, then save the first tick on which they agree.

[Paper](https://arxiv.org/abs/2607.03525v3)

<a name="paper-2609-33678"></a>

## SWE-Game: Can Coding Agents Build the Games We Want?

Xiaoyu Chen et al. · 2026 · arXiv v3

Executable Godot reference games ground tasks such as repair and porting. The useful design choice is to pair engine-state checks with a visual rubric and replayable inputs.

**Suggested test.** Introduce a regression into a reference game. After agent repair, replay two previously working inputs as well as the failing one and compare state traces.

[Paper](https://arxiv.org/abs/2609.33678v3)
