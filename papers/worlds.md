# Interactive video and world models

Does an environment respond to input and remember what changed after it leaves the screen?

[All research topics](README.md)

## Papers in this topic

- [Genie](#paper-2402-15391)
- [GameNGen](#paper-2408-14837)
- [GameGen-X](#paper-2411-00769)
- [From Pixels to States](#paper-2607-14076)

<a name="paper-2402-15391"></a>

## Genie: Generative Interactive Environments

Jake Bruce et al. · 2024 · arXiv v1

The method learns latent actions from unlabeled videos and generates interactive observations. Study how those actions are discovered and how consistently they take effect.

**Suggested test.** In an available implementation or recorded rollout, repeat the same latent action near two similar ledges. Compare displacement and whether the action still clears each ledge.

[Paper](https://arxiv.org/abs/2402.15391v1)

<a name="paper-2408-14837"></a>

## Diffusion Models Are Real-Time Game Engines

Dani Valevski et al. · 2024 · arXiv v2

Action-conditioned diffusion is trained on DOOM gameplay to simulate subsequent observations. The paper's long interactive rollouts make persistence a concrete evaluation question.

**Suggested test.** Collect an item, turn away and return. Record whether it stays collected and whether the HUD value remains consistent across the trip.

[Paper](https://arxiv.org/abs/2408.14837v2)

<a name="paper-2411-00769"></a>

## GameGen-X: Interactive Open-world Game Video Generation

Haoxuan Che et al. · 2024 · arXiv v3

The paper studies open-world game video generation and instruction-controlled continuation. Its controls concern the future video content, which should be tested separately from executable rules.

**Suggested test.** Continue one clip twice with opposite movement instructions. Compare direction of travel and which landmarks persist in both continuations.

[Paper](https://arxiv.org/abs/2411.00769v3)

<a name="paper-2607-14076"></a>

## From Pixels to States: Rethinking Interactive World Models as Game Engines

Zhen Li et al. · 2026 · arXiv v1

This review organizes interactive world models around action, state, observation and latency. It also describes data collection pairing player input and game state with rendered frames.

**Suggested test.** Instrument a small game to log position, inventory and input on each tick. Replay a route and find visually similar frames that correspond to different game states.

[Paper](https://arxiv.org/abs/2607.14076v1)
