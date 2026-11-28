# Level design and procedural content

Can generated levels satisfy design constraints, remain solvable and still play differently?

[All research topics](README.md)

## Papers in this topic

- [Procedural content generation via machine learning](#paper-1702-00539)
- [PCGRL](#paper-2001-09212)
- [MarioGPT](#paper-2302-05981)
- [Illuminating Mario scenes](#paper-2007-05674)
- [PCG Benchmark](#paper-2503-21474)

<a name="paper-1702-00539"></a>

## Procedural Content Generation via Machine Learning (PCGML)

Adam Summerville et al. · 2017 · arXiv v3

This survey organizes functional game content by representation, training data and generation method. Its design questions still help choose how a level or card should be encoded.

**Suggested test.** Represent one small level as tiles and as a connectivity graph. List which constraints each makes easy to express, including one-way drops and reachable exits.

[Paper](https://arxiv.org/abs/1702.00539v3)

<a name="paper-2001-09212"></a>

## PCGRL: Procedural Content Generation via Reinforcement Learning

Ahmed Khalifa et al. · 2020 · arXiv v3

Procedural content generation becomes a sequence of edits by an agent. The representation of an edit and the reward both shape the levels that emerge.

**Suggested test.** Keep the map size and edit budget fixed. Change only the weight for path length and measure solved fraction and actual route length with the same solver.

[Paper](https://arxiv.org/abs/2001.09212v3)

<a name="paper-2302-05981"></a>

## MarioGPT: Open-Ended Text2Level Generation through Large Language Models

Shyam Sudhakaran et al. · 2023 · arXiv v3

The authors generate tile levels from text and combine that approach with novelty search. The evaluation separates requested features from the behavior of a player path.

**Suggested test.** Request two levels differing only in enemy count. Count tile features, then replay an identical controller to compare reachable routes.

[Paper](https://arxiv.org/abs/2302.05981v3)

<a name="paper-2007-05674"></a>

## Illuminating Mario Scenes in the Latent Space of a Generative Adversarial Network

Matthew C. Fontaine et al. · 2020 · arXiv v4

Quality-diversity search catalogs playable scenes by designer-selected gameplay measures. Read how the archive is organized to see which combinations remain unexplored.

**Suggested test.** Build a small grid indexed by jump count and enemy count. Fill each cell with a solver-verified level and inspect the empty cells.

[Paper](https://arxiv.org/abs/2007.05674v4)

<a name="paper-2503-21474"></a>

## The Procedural Content Generation Benchmark: An Open-source Testbed for Generative Challenges in Games

Ahmed Khalifa et al. · 2025 · arXiv v2

Each task defines what counts as valid content, how two outputs differ and how a designer can specify a target. Inspect the maze's tile-distance metric before treating a diversity score as evidence of different player experiences.

**Suggested test.** Pass an identical maze four times, then rotate that maze three times to form a second batch. Compare diversity with the measured path lengths in both batches.

[Paper](https://arxiv.org/abs/2503.21474v2) · [Author repository](https://github.com/amidos2006/pcg_benchmark)
