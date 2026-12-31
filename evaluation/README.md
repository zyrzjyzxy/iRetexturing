# Reconstruction evaluation

Open [evaluate.ipynb](evaluate.ipynb) from the project root. The first two paths select the flat folders `examples/original` and `examples/output`. Change both directory assignments to test another set. Files are paired by stem, ignoring extensions. Duplicate or unmatched IDs stop the run. Nested folders such as the Leffa archive must be selected at the category level.

The saved evaluator scales both inputs to half the first generated image's width and height, preserving aspect ratio with black padding. SSIM uses the RGB channel axis. Preserve a uniform output resolution within each evaluation. The resize notebook is only for previews.

For LPIPS and FID, install `python -m pip install -r requirements-metrics.txt` in a compatible environment. Set RUN_LPIPS or RUN_FID in the configuration cell and rerun it before the metric cell. First use may fetch AlexNet or Inception weights. LPIPS retains the original [0, 1] tensor convention. FID uses Keras InceptionV3 with average pooling and a covariance matrix square root. Tiny sets have low-rank covariance and do not support meaningful FID comparisons.

默认只用 CPU 计算 SSIM。若要单独启用深度指标，请安装可选依赖后将对应开关设为 True。换纹理的视觉样例不计入同纹理重建评测。
