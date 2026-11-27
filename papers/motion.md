# Character motion, skeletons and rigging

How do you drive a character, keep a foot planted and reach a pose on the intended tick?

[All research topics](README.md)

## Papers in this topic

- [Animate Anyone](#paper-2311-17117)
- [Wan-Animate](#paper-2509-14055)
- [Wan-Animate-2](#paper-2608-06009)
- [RigNet](#paper-2005-00559)
- [Robust Motion In-betweening](#paper-2102-04942)
- [DeepMimic](#paper-1804-02717)
- [Human Motion Diffusion Model](#paper-2209-14916)

<a name="paper-2311-17117"></a>

## Animate Anyone: Consistent and Controllable Image-to-Video Synthesis for Character Animation

Li Hu et al. · 2023 · arXiv v3

ReferenceNet carries appearance from the source image while a pose sequence drives the character. The architecture is a starting point for tracing identity loss during large movements.

**Suggested test.** Replay one lunge with an identical pose guide for two costumes. Track a cuff and a scarf across the point where the wrists overlap.

[Paper](https://arxiv.org/abs/2311.17117v3)

<a name="paper-2509-14055"></a>

## Wan-Animate: Unified Character Animation and Replacement with Holistic Replication

Gang Cheng et al. · 2025 · arXiv v1

The animation and replacement modes use different conditioning. Body skeletons and facial features guide movement, while the paper describes an auxiliary relighting adapter for character replacement.

**Suggested test.** Drive a flat-colored character with a source actor under colored light. Sample the costume on several frames and record which mode or adapter was enabled.

[Paper](https://arxiv.org/abs/2509.14055v1)

<a name="paper-2608-06009"></a>

## Wan-Animate-2: Pushing the Application Boundaries of Character Animation

Guangyuan Wang et al. · 2026 · arXiv v2

The revised approach consumes the driving video directly and introduces text-conditioned viewpoint control. Compare that input design with the explicit motion extraction in Wan-Animate.

**Suggested test.** Use a driving clip in which an arm briefly crosses the torso. Request a fixed side view and inspect the hidden elbow and camera angle through the crossing.

[Paper](https://arxiv.org/abs/2608.06009v2)

<a name="paper-2005-00559"></a>

## RigNet: Neural Rigging for Articulated Characters

Zhan Xu et al. · 2020 · arXiv v2

RigNet predicts a skeleton and skinning weights for an input 3D character mesh. Inspect the joint placement and weight assignment as separate sources of deformation.

**Suggested test.** Rig a plain mannequin, display its weights, and bend an elbow through 90 degrees. Save the joint positions and a close-up of the inner bend.

[Paper](https://arxiv.org/abs/2005.00559v2)

<a name="paper-2102-04942"></a>

## Robust Motion In-betweening

Félix G. Harvey et al. · 2021 · arXiv v1

A recurrent motion model bridges sparse 3D keyframes using time-to-arrival information. Read the transition-length experiment if an action must reach a pose on a specific game tick.

**Suggested test.** Keep the start and impact poses fixed and request two transition lengths. Check the actual contact tick and accumulated foot slide in both clips.

[Paper](https://arxiv.org/abs/2102.04942v1)

<a name="paper-1804-02717"></a>

## DeepMimic: Example-Guided Deep Reinforcement Learning of Physics-Based Character Skills

Xue Bin Peng et al. · 2018 · arXiv v3

A physics-based character learns a control policy from reference motion and task rewards. Read the motion tracking and recovery examples for the trade-off between imitation and balance.

**Suggested test.** Give the simulated character the same small push at three phases of one motion. Record whether the planted foot slides or the character recovers balance.

[Paper](https://arxiv.org/abs/1804.02717v3)

<a name="paper-2209-14916"></a>

## Human Motion Diffusion Model

Guy Tevet et al. · 2022 · arXiv v2

MDM generates skeletal human motion and supports conditioning and motion editing. Its geometric losses make foot contact and joint trajectories worth inspecting before rendering a character.

**Suggested test.** Generate several motions from one action description and draw the root and ankle trajectories. Mark the planted intervals before comparing the rendered clips.

[Paper](https://arxiv.org/abs/2209.14916v2)
