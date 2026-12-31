# iRetexturing

### Intelligent Fashion Items Retexturing via Diffusion Models

**Yarui Zhang**, Yao Jin, Xin Huang

*Textile Research Journal, 2026*

[![Paper](https://img.shields.io/badge/Paper-TRJ-red)](https://doi.org/10.1177/00405175251356681)
[![License](https://img.shields.io/badge/License-PolyForm%20Noncommercial-blue)](https://polyformproject.org/licenses/noncommercial/1.0.0)
[![ComfyUI](https://img.shields.io/badge/ComfyUI-Workflow-orange)](https://github.com/Comfy-Org/ComfyUI)

**[Paper](https://doi.org/10.1177/00405175251356681) · [Installation](docs/workflows.md) · [Examples](examples/README.md) · [Citation](#citation) · [中文说明](README_CN.md)**

This repository provides the official implementation of **iRetexturing: Intelligent Fashion Items Retexturing via Diffusion Models**.

⭐ If you find our work helpful for your research, please consider **[citing our paper](#citation)** and starring this repository.

## Overview

iRetexturing enables controllable texture transfer for fashion items using pretrained diffusion models. Given a product image and a reference texture, our method generates retextured items while preserving their original geometry, structural details, and lighting characteristics.

![Examples of fashion items before and after texture transfer](assets/teaser.png)

## Method

Our framework integrates three main stages.

- High-resolution preprocessing and semantic segmentation.
- Seamless texture synthesis and adaptive mapping.
- Geometry-guided diffusion repainting.

![The three stages of the iRetexturing pipeline](assets/framework.png)

## Getting Started

Our implementation is based on [ComfyUI](https://github.com/Comfy-Org/ComfyUI) and SDXL.

| Resource | Description |
|---|---|
| [Installation & Models](docs/workflows.md) | Environment setup, pretrained models and custom nodes |
| [Single Image Inference](workflows/inference.json) | Retexture an individual fashion item |
| [Batch Inference](workflows/batch_inference.json) | Process multiple items with precomputed masks |
| [Examples](examples/README.md) | Sample inputs, textures and generated results |
| [Dataset Preparation](docs/dataset.md) | Dataset preprocessing and texture extraction |
| [Evaluation](evaluation/README.md) | LPIPS, SSIM and FID evaluation |

## Citation

If you use iRetexturing in your research or find our paper, code, or experimental results useful, please cite our paper.

```bibtex
@article{zhang2026iretexturing,
  title   = {{iRetexturing}: Intelligent fashion items retexturing via diffusion models},
  author  = {Zhang, Yarui and Jin, Yao and Huang, Xin},
  journal = {Textile Research Journal},
  volume  = {96},
  number  = {15-16},
  pages   = {1685--1702},
  year    = {2026},
  doi     = {10.1177/00405175251356681}
}
```

## Acknowledgements

We thank the developers of ComfyUI, SDXL, ControlNet, IP-Adapter, SAM, and Depth Anything V2 for their contributions to the community.

Additional credits are provided in [NOTICE](NOTICE.md).

## License

The authors’ original code and workflow contributions are licensed under the [PolyForm Noncommercial License 1.0.0](LICENSE).

For commercial use, please contact the copyright holders.
