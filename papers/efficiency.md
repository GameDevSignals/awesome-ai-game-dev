# Model adaptation and inference speed

Should you train an adapter, distill the sampler, cache computations or stream a clip?

[All research topics](README.md)

## Papers in this topic

- [LoRA](#paper-2106-09685)
- [Progressive distillation](#paper-2202-00512)
- [TeaCache](#paper-2411-19108)
- [CausVid](#paper-2412-07772)

<a name="paper-2106-09685"></a>

## LoRA: Low-Rank Adaptation of Large Language Models

Edward J. Hu et al. · 2021 · arXiv v2

The original LoRA paper explains freezing base weights and learning low-rank updates in language models. Its rank and placement experiments help design an adapter comparison for a separate video model.

**Suggested test.** Hold the base checkpoint, training budget and test characters fixed. Compare a shared adapter with style-specific adapters on both pixel-art and painted holdouts.

[Paper](https://arxiv.org/abs/2106.09685v2)

<a name="paper-2202-00512"></a>

## Progressive Distillation for Fast Sampling of Diffusion Models

Tim Salimans, Jonathan Ho · 2022 · arXiv v2

A teacher's sampling trajectory is compressed into a student with progressively fewer sampling steps. Read the teacher–student construction before interpreting a low-step preset.

**Suggested test.** Compare a matched teacher and distilled student on the same inputs. Record actual model evaluations, warm runtime and how often the contact pose survives across seeds.

[Paper](https://arxiv.org/abs/2202.00512v2)

<a name="paper-2411-19108"></a>

## Timestep Embedding Tells: It's Time to Cache for Video Diffusion Model

Feng Liu et al. · 2024 · arXiv v2

TeaCache uses timestep embeddings to estimate changes and reuse computations across denoising steps. The threshold and the paper's quality–speed comparison are the important parts.

**Suggested test.** On a compatible implementation, sweep the cache threshold. Fix seed and clip length, time warm jobs and inspect the one frame with the fastest motion.

[Paper](https://arxiv.org/abs/2411.19108v2) · [Code](https://github.com/ali-vilab/TeaCache)

<a name="paper-2412-07772"></a>

## From Slow Bidirectional to Fast Autoregressive Video Diffusion Models

Tianwei Yin et al. · 2024 · arXiv v4

CausVid adapts bidirectional video diffusion into causal, autoregressive generation and applies distillation. Time to the first visible frame and time to a complete clip answer different product questions.

**Suggested test.** For the same duration and resolution, record first-frame latency, complete-clip latency and late-frame identity drift. Keep all three numbers with the output.

[Paper](https://arxiv.org/abs/2412.07772v4)
