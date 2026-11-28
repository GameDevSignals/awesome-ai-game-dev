# Awesome AI Game Dev

<picture>
  <source media="(prefers-reduced-motion: no-preference)" srcset="assets/sprite-workbench.gif">
  <img src="assets/sprite-workbench.png" width="1200" alt="A pixel artist’s workbench with an arcade joystick, character poses on a CRT and a small audio monitor.">
</picture>

A field guide to making games with AI. Find a tool, try it in a scene, and see what survives contact with the game engine.

**[25 projects](#project-directory)** · **[51 papers](papers/README.md)** · **[Free game assets](resources.md#free-game-assets)** · **[Game music](resources.md#music-for-games)**

<a name="three-experiments-to-start-with"></a>

## Pick a side quest

<details>
<summary><strong>🎞️ Catch the wandering hat</strong> · Character animation</summary>

Your swordsman looks right at rest. At full reach, the brim doubles in width. Pin the camera, canvas and seed, then step through the contact frame and the recovery. Composite the result on black and white and check the timing in the engine.

[Sprite research](papers/sprites.md) · [Motion and rigging](papers/motion.md) · [Hosted animation tools](resources.md#hosted-creation-services)

</details>

<details>
<summary><strong>🎧 Find the seam</strong> · Game audio</summary>

Put an eight-bar battle loop in a room and stay for three repeats. Can you hear where the track restarts? Switch to exploration on the next bar and listen for a late beat or a chopped reverb tail.

[Music downloads and AI composition](resources.md#music-for-games) · [Game audio research](papers/audio.md)

</details>

<details>
<summary><strong>🗺️ Try to fool a maze score</strong> · Procedural levels</summary>

Give a benchmark four copies of one maze, then four rotations. Predict which score changes before opening the run. It takes a short Python snippet to check your guess.

[The maze, code and measured scores](collections.md#one-maze-four-orientations)

</details>

<a name="browse-by-task"></a>

## Project directory

Every project links to its authors. Each entry suggests a first test.

[Engine and editor automation](#engine-and-editor-automation) · [Character art and animation](#character-art-and-animation) · [3D assets](#3d-assets) · [Audio and dialogue](#audio-and-dialogue) · [Gameplay agents](#gameplay-agents) · [Runtime and evaluation](#runtime-and-evaluation) · [Procedural level design](#procedural-level-design)

### Engine and editor automation

- **[Unity MCP](https://github.com/CoplayDev/unity-mcp)** — Connect an assistant to the Unity Editor to work with scenes, assets and scripts.<br>
  *Try it.* Create a scene on a disposable branch, enter Play Mode, and save the resulting diff and editor log.
- **[Godot MCP](https://github.com/Coding-Solo/godot-mcp)** — Launch a Godot project, run it and capture its debug output from an MCP client.<br>
  *Try it.* Run a tiny project with one intentional script error. Check that the agent can report the exact file and line.
- **[Blender MCP](https://github.com/ahujasid/mcp-for-blender)** — Give an assistant access to Blender scene operations.<br>
  *Try it.* Create and export one prop, reimport it, and check scale, axes, material slots and origin.

### Character art and animation

- **[ControlNet](https://github.com/lllyasviel/ControlNet)** — Condition image diffusion on inputs such as poses or edges.<br>
  *Try it.* Hold one character reference steady across three poses and compare costume landmarks.
- **[AnimateDiff](https://github.com/guoyww/AnimateDiff)** — Add motion modules to compatible image diffusion pipelines.<br>
  *Try it.* Repeat the same short action with three seeds. Inspect the transition into the final pose.
- **[Wan 2.2](https://github.com/Wan-Video/Wan2.2)** — Generate video using the image- or text-conditioned variant appropriate to the task.<br>
  *Try it.* Test a side-on action on a flat background. Save frame count, model revision, GPU and warm runtime.
- **[SAM 2](https://github.com/facebookresearch/sam2)** — Propagate prompted object masks through a video.<br>
  *Try it.* Track a scarf across a body crossing. Inspect the mask on black and white backdrops at native scale.
- **[CharacterGAN](https://github.com/tohinz/CharacterGAN)** — Repose one illustrated character using a few same-view drawings, labeled joints and a layer order.<br>
  *Try it.* Hold one drawing out of training. Recreate its pose and inspect the wrist when it crosses the torso.
- **[Sprite Fusion Pixel Snapper](https://github.com/Hugo-Dz/spritefusion-pixel-snapper)** — Recover a pixel grid and constrain a raster image to a palette. The CLI accepts a fixed pixel size for a batch.<br>
  *Try it.* Process the same eight frames with automatic and fixed grid size. Compare canvas size, one-pixel outlines and transparency against the originals.
- **[MimicMotion](https://github.com/Tencent/MimicMotion)** — Drive a reference character with poses from a motion clip to generate human movement.<br>
  *Try it.* Reuse one reference and a short sidestep. Flag foot slides and frames where the far elbow disappears behind the torso.

### 3D assets

- **[TRELLIS](https://github.com/microsoft/TRELLIS)** — Generate structured 3D representations from reference material.<br>
  *Try it.* Use a prop with an asymmetric handle; inspect hidden faces, normals and the exported asset in-engine.
- **[Hunyuan3D 2](https://github.com/Tencent-Hunyuan/Hunyuan3D-2)** — Explore shape generation and texture synthesis for 3D assets.<br>
  *Try it.* Put a generated prop beside an authored asset under identical lighting. Record mesh density and texture size.
- **[TripoSR](https://github.com/VAST-AI-Research/TripoSR)** — Reconstruct an object mesh from one view as a starting point for a 3D prop.<br>
  *Try it.* Photograph an asymmetric prop. Keep a rear view out of the input and compare it to a turntable of the mesh.

### Audio and dialogue

- **[AudioCraft](https://github.com/facebookresearch/audiocraft)** — Explore music and sound generation, including AudioGen and MusicGen.<br>
  *Try it.* Generate a short ambience, listen across a loop boundary, and read the terms for the exact weights before shipping.
- **[whisper.cpp](https://github.com/ggml-org/whisper.cpp)** — Run speech recognition locally for dialogue tools and accessibility prototypes.<br>
  *Try it.* Record five lines with invented character names and compare transcripts and latency on the target CPU.
- **[LLM for Unity](https://github.com/undreamai/LLMUnity)** — Run a language model in a Unity game and give an NPC local dialogue.<br>
  *Try it.* Build a scene with one quest giver. Disconnect the network after setup, ask five questions with known answers and time the first token on the target device.

### Gameplay agents

- **[Unity ML-Agents](https://github.com/Unity-Technologies/ml-agents)** — Train policies or imitation agents inside Unity environments.<br>
  *Try it.* Train on one layout and evaluate on unseen layouts; retain the random seeds and the failure replay.
- **[OpenSpiel](https://github.com/google-deepmind/open_spiel)** — Build controlled experiments with game-theoretic environments and algorithms.<br>
  *Try it.* Compare a policy to a fixed opponent across both player positions and held-out seeds.
- **[Video PreTraining](https://github.com/openai/Video-Pre-Training)** — Study a policy trained from video and interaction data for Minecraft.<br>
  *Try it.* Read the environment and action representation before adapting the evaluation to another game.
- **[TextWorld](https://github.com/microsoft/TextWorld)** — Generate text adventures with quests and game states for repeatable agent tests.<br>
  *Try it.* Replay a fixed-seed quest with and without picking up the required item. Compare the final quest state and the agent's report.

### Runtime and evaluation

- **[OpenVINO](https://github.com/openvinotoolkit/openvino)** — Optimize and run exported models on supported hardware.<br>
  *Try it.* Compare outputs before and after export, then measure p50 and p95 on the target device.
- **[llama.cpp](https://github.com/ggml-org/llama.cpp)** — Run local language models for tools or dialogue experiments.<br>
  *Try it.* Measure time to first token and peak memory with an actual scene prompt and context size.
- **[VBench](https://github.com/Vchitect/VBench)** — Evaluate dimensions of video generation such as subject consistency and motion.<br>
  *Try it.* Pair general video scores with a game-specific contact frame, loop seam and silhouette check.
- **[AnimeRun](https://github.com/lisiyao21/AnimeRun)** — Evaluate frame correspondence in drawn-style footage using reference flow and segment matches derived from 3D scenes.<br>
  *Try it.* Score visible region matches separately from unmatched regions where a surface becomes hidden. Then inspect a sleeve crossing on a game sprite.

### Procedural level design

- **[PCG Benchmark](https://github.com/amidos2006/pcg_benchmark)** — Score generated game content on task-specific quality, diversity and control targets.<br>
  *Try it.* Give the maze task four copies of a layout, then four rotations. Inspect which scores change even though the route through the maze is the same.

## At the test bench

- **Editor agents.** Start from a clean commit, request one scene edit, enter Play Mode and ask the agent to undo its change. Keep the diff and the capture. [Engine-agent research](papers/engine-agents.md)
- **Inference speed.** Time a cold start and warm runs separately on the shipping device. Match input, output size and quality setting, and count failed attempts. [Efficiency papers](papers/efficiency.md)

## How entries are selected

We look for a primary source, a game-development use case and a result another developer can inspect. Published runs identify the version, inputs, hardware and measurements. [Community collections and run records](collections.md)

Check the terms for the exact code, weights, training data or output you plan to use. [Assets and licenses](resources.md#free-game-assets)

Have a failure case or a better test? Include the project revision and what happened in the game. Contributors and maintainers disclose when they built or fund a listed project. [Contribution guide](CONTRIBUTING.md)
