# Transparency, matting and segmentation

Do you need an alpha channel from generation, a matte for existing footage, or a silhouette to track?

[All research topics](README.md)

## Papers in this topic

- [Wan-Alpha](#paper-2509-24979)
- [LayerDiffuse](#paper-2402-17113)
- [Robust Video Matting](#paper-2108-11515)
- [SAM 2](#paper-2408-00714)

<a name="paper-2509-24979"></a>

## Video Generation with Stable Transparency via Shiftable RGB-A Distribution Learner

Haotian Dong et al. · 2025 · arXiv v3

The paper studies joint RGB and alpha generation for video, including how it separates their distributions during training and sampling. Check the project's released input modes when a character reference is required.

**Suggested test.** Write down the checkpoint and its supported inputs. On a short clip inspect the raw alpha, then composite three frames on black and white and count partial-alpha pixels inside opaque costume regions.

[Paper](https://arxiv.org/abs/2509.24979v3) · [Author project](https://donghaotian123.github.io/Wan-Alpha/)

<a name="paper-2402-17113"></a>

## Transparent Image Layer Diffusion using Latent Transparency

Lvmin Zhang, Maneesh Agrawala · 2024 · arXiv v4

The paper represents transparency in the latent space of an image diffusion model and examines layered image generation. Its experiments concern still images.

**Suggested test.** Composite a generated still with translucent glass over black, white and a saturated color. Compare its edges with an opaque icon from the same run settings.

[Paper](https://arxiv.org/abs/2402.17113v4)

<a name="paper-2108-11515"></a>

## Robust High-Resolution Video Matting with Temporal Guidance

Shanchuan Lin et al. · 2021 · arXiv v1

A recurrent model uses information across frames for human video matting. Human footage is the paper's domain, so painted edges and narrow accessories make useful transfer tests.

**Suggested test.** Use a short clip with a visible gap between sleeve and body. Compare the matte with a hand-labeled frame at the widest gap and after it closes.

[Paper](https://arxiv.org/abs/2108.11515v1) · [Code](https://github.com/PeterL1n/RobustVideoMatting)

<a name="paper-2408-00714"></a>

## SAM 2: Segment Anything in Images and Videos

Nikhila Ravi et al. · 2024 · arXiv v2

Prompted video segmentation propagates an object's mask through time. Its output answers which pixels belong to the object. A separate compositing test is needed to judge partial opacity.

**Suggested test.** Click the scarf on the first frame, let it cross the torso, and count correction clicks and frames until the intended silhouette returns.

[Paper](https://arxiv.org/abs/2408.00714v2) · [Code](https://github.com/facebookresearch/sam2)
