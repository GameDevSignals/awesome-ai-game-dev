# Animation and video quality evaluation

Which measurements reveal appearance drift, weak motion or implausible anatomy in a clip?

[All research topics](README.md)

## Papers in this topic

- [VBench](#paper-2311-17982)
- [VBench-2.0](#paper-2503-21755)
- [AnimeRun](#paper-2211-05709)

<a name="paper-2311-17982"></a>

## VBench: Comprehensive Benchmark Suite for Video Generative Models

Ziqi Huang et al. · 2023 · arXiv v1

The benchmark breaks video quality into dimensions including subject consistency, motion smoothness and dynamic degree. The per-dimension results are useful for diagnosing a visually stable clip that barely moves.

**Suggested test.** Score a held pose, a smooth but off-model run and an authored run separately. See which dimensions distinguish the three before combining any scores.

[Paper](https://arxiv.org/abs/2311.17982v1)

<a name="paper-2503-21755"></a>

## VBench-2.0: Advancing Video Generation Benchmark Suite for Intrinsic Faithfulness

Dian Zheng et al. · 2025 · arXiv v2

This benchmark extends evaluation to capabilities including human fidelity, physics and controllability. Its fine-grained examples suggest failure cases for an art team's review set.

**Suggested test.** Prepare a clip with a duplicated limb and another with a sliding support foot. Compare automated scores with independent judgments from two animators.

[Paper](https://arxiv.org/abs/2503.21755v2)

<a name="paper-2211-05709"></a>

## AnimeRun: 2D Animation Visual Correspondence from Open Source 3D Movies

Li Siyao et al. · 2022 · arXiv v1

Rendering animated 3D scenes gives the authors frame pairs with known motion and region correspondence. The annotations let you distinguish following the wrong patch of flat color from losing a region that went out of sight.

**Suggested test.** Choose a pair containing an occlusion. Compare two trackers on matched visible regions, then count how often each assigns a match to a region labeled unmatched.

[Paper](https://arxiv.org/abs/2211.05709v1) · [Author repository](https://github.com/lisiyao21/AnimeRun)
