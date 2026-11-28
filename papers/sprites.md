# 2D sprites and pixel animation

Which parts of a character can a reference image, a pose sequence, a neighboring frame or a fixed palette preserve?

[All research topics](README.md)

## Papers in this topic

- [Sprite Sheet Diffusion](#paper-2412-03685)
- [Missing poses and palette quantization](#paper-palette-imputation)
- [Pixel-art in-betweening](#paper-2610-16423)
- [Previous, middle or next sprite frame](#paper-2610-27253)
- [ToonCrafter](#paper-2405-17933)
- [Portrait to sprite sheet](#paper-surrey-sprites)
- [CharacterGAN](#paper-2102-03141)

<a name="paper-2412-03685"></a>

## Sprite Sheet Diffusion: Generate Game Character for Animation

Cheng-An Hsieh, Jing Zhang, Ava Yan · 2024 · arXiv v2

Sections 3.1–3.3 follow a reference character and a sequence of poses from pose extraction through temporal generation. Read them in order to see where a bad joint can propagate into the sheet.

**Suggested test.** Move only the sword wrist in the pose guide. At the contact frame, compare the wrist, sword tip and hat width against the unchanged version at native sprite scale.

[Paper](https://arxiv.org/abs/2412.03685v2) · [Author project](https://chenganhsieh.github.io/spritesheet-diffusion/)

<a name="paper-palette-imputation"></a>

## Imputation of missing pixel art character poses with differentiable palette quantization

Flávio Coutinho, Lucas G.S. Chaves, Luiz Chaimowicz · 2025 · Entertainment Computing

The authors infer a missing directional view of a pixel character and integrate palette quantization into learning. The palette experiments are especially relevant when the same coat must keep its accent colors across views.

**Suggested test.** Hide one artist-drawn facing. Compare the generated facing to the withheld sprite, counting off-palette foreground pixels and checking which shoulder carries the costume accent.

[Paper](https://doi.org/10.1016/j.entcom.2025.101021) · [Publisher](https://www.sciencedirect.com/science/article/abs/pii/S1875952125001016)

<a name="paper-2610-16423"></a>

## Low-Cost Deep Learning for Automated Keyframe Interpolation in Sprite Animation

Kenneth Alonso, Gustavo Patow · 2026 · arXiv v1

The authors adapt an interpolation network to RGBA sprites and gate blending with alpha. Their comparison uses 42 test triplets, a useful scale to keep in mind when interpreting the reported advantage.

**Suggested test.** Remove the middle image from an authored three-frame attack. Compare the reconstruction with a repeated frame and an optical-flow baseline. Inspect thin edges on black and white.

[Paper](https://arxiv.org/abs/2610.16423v1)

<a name="paper-2610-27253"></a>

## Neural Controlled Directional Frame Generation for Sprite Animation

Kenneth Alonso, Gustavo Patow · 2026 · arXiv v1

Three related networks reconstruct a previous, middle or next frame from two neighbors. The paper reports 280 training triplets and 42 test triplets. Read it alongside the same lead author's interpolation paper.

**Suggested test.** From one held-out sequence, hide each position in turn. Track the sword-tip error separately for anticipation, impact and recovery.

[Paper](https://arxiv.org/abs/2610.27253v1)

<a name="paper-2405-17933"></a>

## ToonCrafter: Generative Cartoon Interpolation

Jinbo Xing et al. · 2024 · arXiv v1

Two drawn keyframes guide cartoon interpolation. The dual-reference decoder and optional sketch guidance are useful when a limb disappears behind clothing and later reappears.

**Suggested test.** Fix two endpoint drawings with a hand hidden by a cape. Add a single sketch at the difficult crossing and compare hand identity and cape layering.

[Paper](https://arxiv.org/abs/2405.17933v1)

<a name="paper-surrey-sprites"></a>

## Sprite Sheet Generation using a Diffusion Model

Hei Lit Wong, Marco Volino · 2025 · CVMP poster

This one-page author paper compares applying a pixelation filter after animating a portrait with putting pixelation earlier in the pipeline. The architecture diagram identifies appearance, pose and temporal inputs.

**Suggested test.** Give both routes the same portrait and pose sequence. Compare silhouette, palette size and recognition of the face after reducing both outputs to game resolution.

[Paper](https://marcovolino.github.io/docs/papers/2025-wong-cvmp.pdf) · [Author poster](https://marcovolino.github.io/docs/posters/2025-wong-cvmp.pdf)

<a name="paper-2102-03141"></a>

## CharacterGAN: Few-Shot Keypoint Character Animation and Reposing

Tobias Hinz et al. · 2021 · arXiv v3

The drawings, animator-chosen joints and layer order all belong to the same character and viewpoint. The layer order matters when one limb passes in front of another. The examples make the cost of preparing those drawings visible.

**Suggested test.** Withhold one pose. Mark the joints on that drawing and use them to drive the trained character. Compare the hand silhouette and the front-to-back order at a crossing.

[Paper](https://arxiv.org/abs/2102.03141v3) · [Author repository](https://github.com/tohinz/CharacterGAN)
