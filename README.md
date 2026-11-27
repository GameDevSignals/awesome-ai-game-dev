# Awesome AI Game Dev

A field guide for game developers choosing AI tools and research to try in production. Each tool entry links to its primary repository and suggests a small test.

[Research library](papers/README.md) · 47 papers across 11 topics, with reading notes and suggested experiments.

## Browse by task

- [Engine and editor automation](#engine-and-editor-automation)
- [Character art and animation](#character-art-and-animation)
- [3D assets](#3d-assets)
- [Audio and dialogue](#audio-and-dialogue)
- [Gameplay agents](#gameplay-agents)
- [Runtime and evaluation](#runtime-and-evaluation)

## Three experiments to start with

- **Generate a usable attack sprite.** Fix the starting pose, camera, canvas and seed. Inspect the weapon on the contact frame, composite every frame on black and white, then test the delivered timings inside the game.
- **Let an agent edit a scene.** Record a clean starting commit, let it perform one change, run the project, and ask it to revert. Save the diff and a play-mode capture.
- **Benchmark inference on the shipping device.** Log the cold start separately, keep failed runs in the report, and compare warm latency for the same input, output size and quality setting.

## Engine and editor automation

| Project | What it does | First test |
|---|---|---|
| Unity MCP · [repository](https://github.com/CoplayDev/unity-mcp) | Connect an assistant to the Unity Editor to work with scenes, assets and scripts. | Create a scene on a disposable branch, enter Play Mode, and save the resulting diff and editor log. |
| Godot MCP · [repository](https://github.com/Coding-Solo/godot-mcp) | Launch a Godot project, run it and capture its debug output from an MCP client. | Run a tiny project with one intentional script error. Check that the agent can report the exact file and line. |
| Blender MCP · [repository](https://github.com/ahujasid/mcp-for-blender) | Give an assistant access to Blender scene operations. | Create and export one prop, reimport it, and check scale, axes, material slots and origin. |

## Character art and animation

| Project | What it does | First test |
|---|---|---|
| ControlNet · [repository](https://github.com/lllyasviel/ControlNet) | Condition image diffusion on inputs such as poses or edges. | Hold one character reference steady across three poses and compare costume landmarks. |
| AnimateDiff · [repository](https://github.com/guoyww/AnimateDiff) | Add motion modules to compatible image diffusion pipelines. | Repeat the same short action with three seeds. Inspect the transition into the final pose. |
| Wan 2.2 · [repository](https://github.com/Wan-Video/Wan2.2) | Generate video using the image- or text-conditioned variant appropriate to the task. | Test a side-on action on a flat background. Save frame count, model revision, GPU and warm runtime. |
| SAM 2 · [repository](https://github.com/facebookresearch/sam2) | Propagate prompted object masks through a video. | Track a scarf across a body crossing. Inspect the mask on black and white backdrops at native scale. |

## 3D assets

| Project | What it does | First test |
|---|---|---|
| TRELLIS · [repository](https://github.com/microsoft/TRELLIS) | Generate structured 3D representations from reference material. | Use a prop with an asymmetric handle; inspect hidden faces, normals and the exported asset in-engine. |
| Hunyuan3D 2 · [repository](https://github.com/Tencent-Hunyuan/Hunyuan3D-2) | Explore shape generation and texture synthesis for 3D assets. | Put a generated prop beside an authored asset under identical lighting. Record mesh density and texture size. |

## Audio and dialogue

| Project | What it does | First test |
|---|---|---|
| AudioCraft · [repository](https://github.com/facebookresearch/audiocraft) | Explore music and sound generation, including AudioGen and MusicGen. | Generate a short ambience, listen across a loop boundary, and read the terms for the exact weights before shipping. |
| whisper.cpp · [repository](https://github.com/ggml-org/whisper.cpp) | Run speech recognition locally for dialogue tools and accessibility prototypes. | Record five lines with invented character names and compare transcripts and latency on the target CPU. |

## Gameplay agents

| Project | What it does | First test |
|---|---|---|
| Unity ML-Agents · [repository](https://github.com/Unity-Technologies/ml-agents) | Train policies or imitation agents inside Unity environments. | Train on one layout and evaluate on unseen layouts; retain the random seeds and the failure replay. |
| OpenSpiel · [repository](https://github.com/google-deepmind/open_spiel) | Build controlled experiments with game-theoretic environments and algorithms. | Compare a policy to a fixed opponent across both player positions and held-out seeds. |
| Video PreTraining · [repository](https://github.com/openai/Video-Pre-Training) | Study a policy trained from video and interaction data for Minecraft. | Read the environment and action representation before adapting the evaluation to another game. |

## Runtime and evaluation

| Project | What it does | First test |
|---|---|---|
| OpenVINO · [repository](https://github.com/openvinotoolkit/openvino) | Optimize and run exported models on supported hardware. | Compare outputs before and after export, then measure p50 and p95 on the target device. |
| llama.cpp · [repository](https://github.com/ggml-org/llama.cpp) | Run local language models for tools or dialogue experiments. | Measure time to first token and peak memory with an actual scene prompt and context size. |
| VBench · [repository](https://github.com/Vchitect/VBench) | Evaluate dimensions of video generation such as subject consistency and motion. | Pair general video scores with a game-specific contact frame, loop seam and silhouette check. |

## How entries are selected

We look for a primary source, a concrete game-development use case, and a result someone else can inspect. The tests above are suggestions. Published test results will identify the version, input, hardware and measurements.

Code, checkpoints, training data and outputs can have different terms. Follow the upstream documents for the exact artifact you plan to use.

Corrections, counterexamples and reproducible comparisons are welcome. Include a disclosure if you built or fund the project you are submitting. The same rule applies to maintainers. [Contribution guide](CONTRIBUTING.md)
