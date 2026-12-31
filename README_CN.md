# iRetexturing

### 基于扩散模型的智能服装单品重纹理方法

**Yarui Zhang**, Yao Jin, Xin Huang

*Textile Research Journal, 2026*

**[论文原文](https://doi.org/10.1177/00405175251356681) · [环境配置](docs/workflows.md) · [示例数据](examples/README.md) · [论文引用](#论文引用) · [English](README.md)**

本仓库为论文 **《iRetexturing: Intelligent Fashion Items Retexturing via Diffusion Models》** 的官方实现。

⭐ 如果本项目对您的研究有所帮助，欢迎**[引用我们的论文](#论文引用)**，并为本仓库点亮 Star。

## 项目介绍

iRetexturing 是一种基于预训练扩散模型的服装单品重纹理方法。给定单品图像及参考纹理，本方法能够在保留原有几何结构、局部细节及光照特征的同时，实现可控的纹理迁移。

![服装单品纹理迁移前后的效果对比](assets/teaser.png)

## 算法框架

本方法主要包含三个阶段。

- 高分辨率图像预处理与语义分割。
- 四方连续纹理合成与自适应映射。
- 几何条件引导的扩散重绘。

![iRetexturing 三阶段算法框架](assets/framework.png)

## 快速开始

本项目基于 [ComfyUI](https://github.com/Comfy-Org/ComfyUI) 和 SDXL 实现。

| 资源 | 说明 |
|---|---|
| [环境配置](docs/workflows.md) | 模型下载、节点安装及显卡配置 |
| [单图推理](workflows/inference.json) | 单件服装商品的纹理迁移 |
| [批量推理](workflows/batch_inference.json) | 批量处理及实验测试 |
| [示例数据](examples/README.md) | 输入图像、参考纹理及生成结果 |
| [数据集处理](docs/dataset.md) | 数据筛选及纹理块提取 |
| [指标评价](evaluation/README.md) | LPIPS、SSIM、FID |

## 论文引用

如果您在研究中使用了本项目的代码、算法或实验结果，欢迎引用我们的论文。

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

## 致谢

感谢 ComfyUI、SDXL、ControlNet、IP-Adapter、SAM 及 Depth Anything V2 等项目的开发者。

其他来源及署名信息详见 [NOTICE](NOTICE.md)。

## 使用许可

作者原创代码及工作流中的原创部分采用 [PolyForm Noncommercial License 1.0.0](LICENSE) 协议。

商业使用请另行联系著作权人获取授权。
