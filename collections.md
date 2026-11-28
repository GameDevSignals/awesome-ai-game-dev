# Related community collections

[Field guide](README.md) · [Papers](papers/README.md) · [Assets and hosted services](resources.md)

These lists helped us find projects, papers and asset packs. The discovery links point to the revisions we read. The right column takes you to the people who made the work.

| When you need to… | Community collection and discovery link | Where to go next |
|---|---|---|
| Pose the same drawn character across frames or evaluate a lost outline | MarkMoHR's **Awesome 2D Animation** lists [keypoint reposing](https://github.com/MarkMoHR/Awesome-2D-Animation/blob/27d59927872586e60af0f655b0b6a356f8944c5e/README.md#L91) and [animation correspondence](https://github.com/MarkMoHR/Awesome-2D-Animation/blob/27d59927872586e60af0f655b0b6a356f8944c5e/README.md#L51). | [CharacterGAN](https://github.com/tohinz/CharacterGAN) needs several labeled drawings of one character. [AnimeRun](https://lisiyao21.github.io/projects/AnimeRun) supplies annotated frame pairs for testing a tracker. |
| Take generated art or dialogue into an engine | SubmitGame's **Awesome AI Game Dev Tools** points to [pixel-grid recovery](https://github.com/SubmitGame/awesome-ai-game-dev-tools/blob/91c743867a167d499063b08b9fc5e8c7eac8e9ac/README.md#L268) and a [Unity dialogue integration](https://github.com/SubmitGame/awesome-ai-game-dev-tools/blob/91c743867a167d499063b08b9fc5e8c7eac8e9ac/README.md#L244). | [Pixel Snapper](https://github.com/Hugo-Dz/spritefusion-pixel-snapper) exposes grid size and palette controls. [LLM for Unity](https://github.com/undreamai/LLMUnity) gives you an engine-level place to measure NPC response time. |
| Try one reference image as input to two different pipelines | SeeleAI's **Awesome Game Dev AI** lists [pose-driven motion](https://github.com/SeeleAI/awesome-game-dev-ai/blob/e3a3d8321fe0b1e49ce604889f6fa4b0de6f5abc/README.md#L129) and [single-image 3D reconstruction](https://github.com/SeeleAI/awesome-game-dev-ai/blob/e3a3d8321fe0b1e49ce604889f6fa4b0de6f5abc/README.md#L104). | Use a movement clip with [MimicMotion](https://github.com/Tencent/MimicMotion) for a character video. Use [TripoSR](https://github.com/VAST-AI-Research/TripoSR) for a mesh you can turn around. |
| Decide whether a level generator makes meaningfully different content | Scriptwonder's **Awesome Game Generation** has a [procedural content benchmark section](https://github.com/Scriptwonder/awesome-game-gen/blob/680af6174dea40b874631adf28ca6aad2fd6b191/README.md#L505-L512). | The [authors' framework](https://github.com/amidos2006/pcg_benchmark) exposes quality, diversity and control as separate results. A [worked example](#one-maze-four-orientations) below shows why this matters. |
| Check whether an agent actually completed a quest | Eurekaleo's **Awesome AI for Games** indexes [TextWorld under game-playing environments](https://github.com/Eurekaleo/awesome-ai-for-games/blob/f54bf7c0333773b499d1c540ae40bc862b4e48ef/README.md#L855). | [Microsoft's TextWorld](https://github.com/microsoft/TextWorld) exposes the state of generated text adventures, so you can check an agent's success report against the game. |
| Fit movement or a gesture into an authored timeline | Borsuczyna's **Awesome AI Game Dev** includes an [animation handbook](https://github.com/borsuczyna/awesome-ai-game-dev/blob/5d4702380bfa50295e77706b5218e4833ad06194/handbook/animation/guide.md) and a runnable example. | The [timeline example](https://github.com/borsuczyna/awesome-ai-game-dev/blob/5d4702380bfa50295e77706b5218e4833ad06194/examples/timeline_fit.py) selects a gait for an arrival deadline and fits gestures around their timing anchors. |
| Choose a documented hosted art service | projectkraenk's **Awesome AI Game Dev Tools** lists [pixel art and reference-guided generation](https://github.com/projectkraenk/Awesome-AI-Game-Dev-Tools/blob/65eb97b6db08b814c6c36dbc16e77268244f429f/README.md#L83-L87) and [3D creation](https://github.com/projectkraenk/Awesome-AI-Game-Dev-Tools/blob/65eb97b6db08b814c6c36dbc16e77268244f429f/README.md#L67). | Our [hosted creation guide](resources.md#hosted-creation-services) pairs PixelLab, Scenario and Meshy with their official documentation and an import check for each type of output. |
| Pick a palette before comparing two sprite outputs | Siilwyn's **Awesome Pixel Art** points to a [palette collection](https://github.com/Siilwyn/awesome-pixel-art/blob/720818e85240dea3c42c98fcde530ffcb3fb3a25/readme.md#L68). | [Lospec's palette list](https://lospec.com/palette-list) includes artist and palette information. Record the palette name and RGB values when checking color drift. |
| Locate a free pack and check the creator's terms | TMHSDigital's **Free Game Dev Assets** indexes [0x72's DungeonTileset II](https://github.com/TMHSDigital/Free-Game-Dev-Assets/blob/12fddaaf97320c8df4c374785dbe135ecf9beba9/catalog/2d/ox72-dungeontileset-ii.md) and [environment art sources](https://github.com/TMHSDigital/Free-Game-Dev-Assets/blob/12fddaaf97320c8df4c374785dbe135ecf9beba9/README.md#L69-L85). | Follow [0x72's original download](https://0x72.itch.io/dungeontileset-ii) for the pack license and [Poly Haven](https://polyhaven.com/license) for the terms of its environment assets. |

The same collections offer two routes into audio. Compare [projectkraenk’s music generation entries](https://github.com/projectkraenk/Awesome-AI-Game-Dev-Tools/blob/65eb97b6db08b814c6c36dbc16e77268244f429f/README.md#L148-L154) with [TMHSDigital’s downloadable audio sources](https://github.com/TMHSDigital/Free-Game-Dev-Assets/blob/12fddaaf97320c8df4c374785dbe135ecf9beba9/catalog/audio/README.md#L13-L22). Our [music guide](resources.md#music-for-games) links to composers’ own downloads, licensing pages and generation tools.

## One maze, four orientations

We ran the authors' `binary-v0` task on a 14×14 maze. Four copies of one maze scored **1.00 for quality and 0.25 for diversity**. Four rotations of the same maze scored **1.00 and 1.00**. The measured path length stayed **103** on every input. Rotating tiles changed the diversity score even though a player would follow the same route. A team promising different level layouts can add a rotation-invariant comparison before publishing that claim. [Benchmark source at the tested revision](https://github.com/amidos2006/pcg_benchmark/tree/657aec8b3ad06b033bde4d88f02c3145bb7848fe)

To repeat this comparison from a checkout of that revision with NumPy and Pillow installed, run the following Python code in the repository root. We used Python 3.12.16, NumPy 2.5.5 and Pillow 13.0.0 on Apple silicon.

```python
import numpy as np
import pcg_benchmark

task = pcg_benchmark.make("binary-v0")
maze = np.zeros((14, 14), dtype=int)
for row in range(0, 14, 2):
    maze[row, :] = 1
    if row < 12:
        connector = 13 if row % 4 == 0 else 0
        maze[row + 1, connector] = 1

batches = {
    "copies": [maze.copy() for _ in range(4)],
    "rotations": [np.rot90(maze, turn).copy() for turn in range(4)],
}
for label, batch in batches.items():
    quality, diversity, _, _, infos = task.evaluate(batch, {"path": 95})
    print(label, quality, diversity, [int(info["path"]) for info in infos])
```

We also ran the handbook's timeline self-checks on Python 3.12.16. Its 5 m example meets a 3 s deadline with a jog taking 2.42 s. The same gait on a 50 m path misses that deadline by 14.42 s. These values describe timing feasibility. Assessing the movement itself requires playing a rendered character. [Runnable example](https://github.com/borsuczyna/awesome-ai-game-dev/blob/5d4702380bfa50295e77706b5218e4833ad06194/examples/timeline_fit.py)
