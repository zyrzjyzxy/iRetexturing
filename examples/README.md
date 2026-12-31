# Example files · 示例文件

Open [inference.json](../workflows/inference.json) or [batch_inference.json](../workflows/batch_inference.json) in ComfyUI. Images here contain no embedded ComfyUI graphs or prompts. Use the [setup instructions](../docs/workflows.md) to copy the inputs first.

请在 ComfyUI 里加载单图或批量 JSON。示例图片不含工作流和提示词。按[工作流指南](../docs/workflows.md)准备输入后，可用下面两种方式检查结果。

## Change a material · 给背包换绿色皮革

Use the entry in [transfer/pairs.csv](transfer/pairs.csv), identified by `source_number=11`. Each path is relative to the CSV's folder. In the single-image graph, select the following inputs.

在单图工作流中按下表设置节点。配对表里的相对路径以 CSV 所在目录为起点。编号 11 是原始结果编号。

| Node | Input | Value inside ComfyUI |
|---|---|---|
| 187 | Product / 单品 | `iretexturing/transfer/items/knapsack2.jpg` |
| 188 | Texture / 纹理 | `iretexturing/transfer/textures/green-leather.jpg` |
| 189 | Object name / 分割对象 | `bag` |
| 290 | Seam mask / 接缝掩码 | `iretexturing/seam.png` · alpha |

Compare with [the saved result](transfer/results/11.png). The eight rows cover three products and six materials. Outputs are visual references. Settings and seeds may differ between runs.

八组换纹理样例包含三件商品和六种材质。[11.png](transfer/results/11.png) 是已保存的视觉参考。参数和随机种子会影响新生成的结果。

## Reconstruction · 同纹理重建

[samples.csv](samples.csv) pairs five items by file stem. Each row has one product, product mask, 256 × 256 patch and saved result. The batch workflow reads the first three file columns. The evaluation notebook compares the original and output.

| Folder or file | Role | 用途 |
|---|---|---|
| [original/](original/) | Reference product | 原图，也是评测参考图 |
| [mask/](mask/) | Precomputed segmentation | 每件单品的分割掩码 |
| [texture/](texture/) | Patch sampled from the same item | 从同一件单品提取的纹理块 |
| [output/](output/) | Saved reconstruction | 已保存的重建结果，可直接计算 SSIM |
| [seam.png](seam.png) | Shared 1276 × 1276 alpha mask | 合成连续纹理时共用的接缝掩码 |

Keep sample IDs and spaces intact. For example, `Backpacks_4582.jpg` pairs with `Backpacks_4582.png` in each of the other three folders.

请保留样本编号和文件名空格。批量流程按目录读取，首次运行建议先将节点 382 设为 1，核对三路文件对应同一件商品。评测时只比较同纹理重建样例，换纹理结果另作视觉对照。
