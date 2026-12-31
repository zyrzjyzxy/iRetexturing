# Experiment records

## Hardware and timing

The [paper](https://doi.org/10.1177/00405175251356681) reports Windows 11, Python 3.10.8 and CUDA 11.8 for generation (online-first PDF, p. 8). These are historical settings. The notebook environment is separate.

| GPU | Online segmentation profile, confirmed by the author | Table 3, 100 images at 768 × 1024 | Mean per image |
|---|---|---:|---:|
| RTX 4090 | SAM HQ ViT-H | 3,494.30 s | 34.94 s |
| RTX 3060 | SAM HQ ViT-B | 12,885.30 s | 128.85 s |

The timing protocol describes precomputed masks and bypassing online SAM (p. 16). These figures do not measure the speed difference between the SAM variants. No new GPU benchmark was run.

## Reported results

| Record | Scope |
|---|---|
| [Reported metrics](quantitative/reported.csv) | Published seven-method comparison, transcribed from the paper summary |
| [Reported runtime](runtime/reported.csv) | Per-device times with precomputed masks, excluding online SAM segmentation |
| [Sensitivity grid](sensitivity/grid.csv) | 25 historical PNGs, with actual strengths and seeds extracted from their prompts |
| [Transfer pairs](../examples/transfer/pairs.csv) | Eight selected visual comparisons |

The paper describes a pool of 4,400 items. The retained preprocessed inventory contains 4,527 sample IDs, including a 483-ID subset. The surviving evaluation folders have different sizes. Three baselines have 4,411 pairs each, Leffa has 614 and iRetexturing has 95. These counts cannot establish a common evaluation split. Do not align different sets by directory order.

| iRetexturing | LPIPS ↓ | SSIM ↑ | FID ↓ |
|---|---:|---:|---:|
| Reported | 0.1385 | 0.8323 | 75.25 |
| Saved notebook log, 95 pairs | 0.138547 | 0.832297 | 75.23646 |
| Local CPU check, 95 pairs | — | 0.832300 | — |

The small FID discrepancy remains unresolved. The recovered graphs retain their recorded strengths in [parameters.csv](../workflows/parameters.csv). For example, the batch graph uses edge 0.297777 and depth 1.2. The paper summary lists 0.375 and 1.0 for the main configuration. Treat the recovered configurations as particular runs.

In the grid, 209 is edge and 194 is depth. Both range from 0 to 1 in steps of 0.25. To explore these values, adjust nodes 209 and 194 in [inference.json](../workflows/inference.json). The table records the experimental settings. It does not include the original sweep images or guarantee identical results.
