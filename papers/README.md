# Research papers for game developers

51 papers in 11 topics. Start with a production question or browse a topic. Each entry pairs a reading note with a small experiment you can try in a game project.

[Tool directory](../README.md) · [Machine-readable paper catalog](catalog.json)

## Choose a reading path

**Keep a character on-model during an attack**

Follow the reference and pose inputs, see how palette constraints work, then inspect a held-out in-between.

[Sprite Sheet Diffusion](sprites.md#paper-2412-03685) → [Missing poses and palette quantization](sprites.md#paper-palette-imputation) → [Pixel-art in-betweening](sprites.md#paper-2610-16423)

**Deliver a clean transparent animation**

Compare native RGBA video, temporal human matting and prompted mask tracking. Decide which output your compositor needs.

[Wan-Alpha](transparency.md#paper-2509-24979) → [Robust Video Matting](transparency.md#paper-2108-11515) → [SAM 2](transparency.md#paper-2408-00714)

**Reduce latency while protecting motion quality**

Compare fewer sampling steps with caching, then choose motion and identity checks before timing a production run.

[Progressive distillation](efficiency.md#paper-2202-00512) → [TeaCache](efficiency.md#paper-2411-19108) → [VBench](evaluation.md#paper-2311-17982)

**Verify what an AI developer shipped**

Start with visual feedback for one edit, then inspect replay of a full game and verification on a second client.

[GameDevBench](engine-agents.md#paper-2602-11103) → [GameCraft-Bench](engine-agents.md#paper-2606-17861) → [GameEngineBench](engine-agents.md#paper-2607-03525)

## Browse all topics

| Topic | Papers | Question |
|---|---:|---|
| [2D sprites and pixel animation](sprites.md) | 7 | Which parts of a character can a reference image, a pose sequence, a neighboring frame or a fixed palette preserve? |
| [Character motion, skeletons and rigging](motion.md) | 7 | How do you drive a character, keep a foot planted and reach a pose on the intended tick? |
| [Transparency, matting and segmentation](transparency.md) | 4 | Do you need an alpha channel from generation, a matte for existing footage, or a silhouette to track? |
| [Animation and video quality evaluation](evaluation.md) | 3 | Which measurements reveal appearance drift, weak motion or implausible anatomy in a clip? |
| [Model adaptation and inference speed](efficiency.md) | 4 | Should you train an adapter, distill the sampler, cache computations or stream a clip? |
| [3D assets, meshes and textures](assets-3d.md) | 4 | Which representation can a game engine actually import, light and display within its budget? |
| [Level design and procedural content](levels.md) | 5 | Can generated levels satisfy design constraints, remain solvable and still play differently? |
| [Coding agents in game engines](engine-agents.md) | 4 | What proves that an AI-authored feature works when the game runs, including on a second client? |
| [NPCs, gameplay agents and playtesting](play-agents.md) | 5 | What can a character learn or remember, and which parts of a level do simulated players actually visit? |
| [Sound effects, Foley and music](audio.md) | 4 | Can an impact land on the correct frame, an ambience loop cleanly and a melody survive a new arrangement? |
| [Interactive video and world models](worlds.md) | 4 | Does an environment respond to input and remember what changed after it leaves the screen? |

## Reading the evidence

Reading notes summarize the cited authors' work. Each suggested test is an editorial proposal. Claims of independent reproduction require a run record with inputs, versions, outputs and measurements.

For arXiv entries, the year is the first posting year and the link pins the revision used for this guide. The source label identifies the document cited. Publisher and conference entries use the publication year.

[How to suggest a paper](../CONTRIBUTING.md#research-papers)
