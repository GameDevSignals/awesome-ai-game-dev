# 3D assets, meshes and textures

Which representation can a game engine actually import, light and display within its budget?

[All research topics](README.md)

## Papers in this topic

- [TRELLIS](#paper-2412-01506)
- [Hunyuan3D 2.0](#paper-2501-12202)
- [MeshAnything](#paper-2406-10163)
- [Wonder3D](#paper-2310-15008)

<a name="paper-2412-01506"></a>

## Structured 3D Latents for Scalable and Versatile 3D Generation

Jianfeng Xiang et al. · 2024 · arXiv v3

A structured latent representation supports decoding a generated asset into several 3D formats. Inspect the mesh decoder if the downstream deliverable is a conventional engine asset.

**Suggested test.** Generate one asymmetric prop, export its mesh and compare the unseen side, silhouette and file size after importing it into the target engine.

[Paper](https://arxiv.org/abs/2412.01506v3) · [Code](https://github.com/microsoft/TRELLIS)

<a name="paper-2501-12202"></a>

## Hunyuan3D 2.0: Scaling Diffusion Models for High Resolution Textured 3D Assets Generation

Zibo Zhao et al. · 2025 · arXiv v5

The system separates shape generation and texture synthesis. This makes it possible to inspect the untextured mesh before deciding whether a visual defect lies in geometry or paint.

**Suggested test.** Render an untextured turntable and a textured turntable of the same mesh under fixed lighting. Check one thin handle and one texture seam in both.

[Paper](https://arxiv.org/abs/2501.12202v5)

<a name="paper-2406-10163"></a>

## MeshAnything: Artist-Created Mesh Generation with Autoregressive Transformers

Yiwen Chen et al. · 2024 · arXiv v2

A shape-conditioned autoregressive model generates meshes modeled on artist-created topology. The paper's wireframes are relevant when the face budget matters more than a flattering render.

**Suggested test.** Compare the generated wireframe with a decimated version at a similar face count. Inspect a narrow bevel and a hole from three camera distances.

[Paper](https://arxiv.org/abs/2406.10163v2)

<a name="paper-2310-15008"></a>

## Wonder3D: Single Image to 3D using Cross-Domain Diffusion

Xiaoxiao Long et al. · 2023 · arXiv v3

The method predicts multi-view colors and surface normals from one image and fuses them into geometry. Intermediate views help locate where single-view ambiguity enters the reconstruction.

**Suggested test.** Use a prop with a mark on only one side. Compare the predicted normal maps, color views and final mesh for a duplicated mark or an invented bump.

[Paper](https://arxiv.org/abs/2310.15008v3)
