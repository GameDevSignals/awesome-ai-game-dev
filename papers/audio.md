# Sound effects, Foley and music

Can an impact land on the correct frame, an ambience loop cleanly and a melody survive a new arrangement?

[All research topics](README.md)

## Papers in this topic

- [FoleyCrafter](#paper-2407-01494)
- [MMAudio](#paper-2412-15322)
- [AudioGen](#paper-2209-15352)
- [MusicGen](#paper-2306-05284)

<a name="paper-2407-01494"></a>

## FoleyCrafter: Bring Silent Videos to Life with Lifelike and Synchronized Sounds

Yiming Zhang et al. · 2024 · arXiv v1

Video-conditioned sound generation separates what a scene should sound like from when a sound event should happen. Timing control is especially useful for sparse events.

**Suggested test.** Use a silent clip with two clearly marked foot contacts and a long pause. Measure each onset offset and count unwanted sounds during the pause.

[Paper](https://arxiv.org/abs/2407.01494v1)

<a name="paper-2412-15322"></a>

## MMAudio: Taming Multimodal Joint Training for High-Quality Video-to-Audio Synthesis

Ho Kei Cheng et al. · 2024 · arXiv v2

Video and optional text condition sound synthesis. The synchronization module aligns video information to the audio timeline, useful when two events look alike but differ in timing.

**Suggested test.** Move one of two visible impacts later by three frames and regenerate sound. Record whether its sound moves with it and whether the other onset stays put.

[Paper](https://arxiv.org/abs/2412.15322v2) · [Code](https://github.com/hkchengrex/MMAudio)

<a name="paper-2209-15352"></a>

## AudioGen: Textually Guided Audio Generation

Felix Kreuk et al. · 2022 · arXiv v2

Descriptive text conditions environmental sound generation. Listen to how multiple named sources coexist when a game mix will require precise cues.

**Suggested test.** Generate rain alone and rain with one bell. Compare how often the bell is audible and whether ambience remains usable across a loop boundary.

[Paper](https://arxiv.org/abs/2209.15352v2)

<a name="paper-2306-05284"></a>

## Simple and Controllable Music Generation

Jade Copet et al. · 2023 · arXiv v3

MusicGen models several streams of audio tokens and supports text or melody conditioning. The conditioning comparisons are useful for keeping a motif across variations.

**Suggested test.** Use the same short melody with two instrumentation prompts. Listen for preserved contour and test both clips at the game's loop point.

[Paper](https://arxiv.org/abs/2306.05284v3)
