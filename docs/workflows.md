# ComfyUI workflow guide / 生成工作流

Use [inference.json](../workflows/inference.json) to change one product or [batch_inference.json](../workflows/batch_inference.json) for a folder of matched inputs. The JSON files open in the ComfyUI editor. The [example files](../examples/README.md) supply image inputs and saved results.

## 1 · Prepare the environment

Install [ComfyUI](https://github.com/Comfy-Org/ComfyUI#installing) separately. Import the graph and use [Manager](https://docs.comfy.org/manager/pack-management) to resolve missing nodes, then restart. Inspect [nodes.csv](../workflows/nodes.csv) for every node type, including inactive branches. Load the graph first and resolve missing nodes with the matching implementations. The historical custom-node revisions were not recorded. The Python notebook requirements cover preprocessing and metrics only.

| Component | Reference in the graphs |
|---|---|
| SDXL checkpoint | 174 · sd_xl_base_1.0_0.9vae.safetensors |
| ControlNet | 210 · diffuserscontrolnet-canny-sdxl-10-mid.safetensors and 212 · diffusion_pytorch_model_promax.safetensors, depth |
| Reference appearance | 294–295 · IPAdapter PLUS, matching CLIP Vision encoder |
| Segmentation for single items | 1–3 · GroundingDINO_SwinT_OGC and the SAM HQ model selected below |
| Other conditions | LineArt, DepthAnythingV2Preprocessor, ClipInterrogator, SDXLPromptStyler |
| Negative embeddings | easynegative and ng_deepnegative_v1_75t in node 35 |

Select the installed weights in each loader. Some model names retain their original Windows subfolder separators. Re-select them on other platforms. Check legacy node families such as Advanced ControlNet, LayerUtility, rgthree, KJ, Easy Use, CR, AD, pysssss and Crystools against the inventory. Install only from trusted sources. Use [parameters.csv](../workflows/parameters.csv) for a record of each configuration.

### GPU profiles for online segmentation

| GPU | Node 3 selection | Action |
|---|---|---|
| RTX 4090 | sam_hq_vit_h (2.57GB) | Select ViT-H after loading the graph |
| RTX 3060 | sam_hq_vit_b (379MB) | Keep the default ViT-B |

Sizes are loader labels, not VRAM requirements. Obtain the chosen SAM HQ file and GroundingDINO SwinT model plus configuration from [Segment Anything](https://github.com/storyicon/comfyui_segment_anything). Place them under `models/sams/` and `models/grounding-dino/` respectively. Check the segmentation preview before generating. The author confirmed this GPU mapping. The paper reports hardware and timing separately.

单图按上表切换节点 3，模型大小不代表显存需求。批量工作流用节点 403 指定单品掩码目录，不需要切换在线分割模型。两种工作流都要保留节点 290 的接缝掩码。

### Shared model files

- [SDXL Base with 0.9 VAE](https://huggingface.co/stabilityai/stable-diffusion-xl-base-1.0/blob/main/sd_xl_base_1.0_0.9vae.safetensors) goes under `models/checkpoints/xl/`.
- Place [Union ProMax](https://huggingface.co/xinsir/controlnet-union-sdxl-1.0/tree/main) and the edge model under `models/controlnet/`. The original filename of node 210 is shown above. The equivalence of [Canny Mid](https://huggingface.co/diffusers/controlnet-canny-sdxl-1.0-mid) to that local weight has not been verified.
- Follow [IPAdapter Plus](https://github.com/cubiq/ComfyUI_IPAdapter_plus) for the SDXL Plus ViT-H adapter in `models/ipadapter/` and the matching encoder in `models/clip_vision/`. Changing SAM does not change the IP-Adapter encoder.

## 2 · Stage the input files

From the project root, replace the ComfyUI path and run

```bash
python tools/prepare_comfy.py --comfy-root /path/to/ComfyUI
```

This copies the examples and the [original seam mask](../examples/seam.png) into a new `input/iretexturing/` directory. The tool refuses to overwrite an existing directory. To test a different alpha mask, pass `--seam /path/to/mask.png`.

Node 290 reads the alpha channel of `iretexturing/seam.png`. This 1276 × 1276 PNG has the same RGBA pixels as the original “alpha 贴图.png” with its XMP metadata removed. The product masks under `examples/mask/` serve a different purpose.

## 3 · Run a graph

Start ComfyUI from its own root. Load the JSON through the workflow UI. Use the editor’s workflow loader. Check all paths before queueing.

- **inference.json** uses 187 (item), 188 (texture), 189 (object name) and 290 (seam). It defaults to the backpack. Verify the segmentation preview first.
- **batch_inference.json** reads three parallel folders. Nodes 376, 403 and 384 specify original, mask and texture. Confirm that both loaders sort the IDs identically. Relative paths assume the ComfyUI root as working directory. If needed, enter absolute paths at these nodes and set 389 to a writable directory ending in a separator. Start with 382 set to 1. Offsets 380 and 381 are zero for the packaged sets. Check the first output before increasing the count.
- Check the output folder in 377 or 389/393 and the SaveImage prefixes. Keep new runs apart from the examples.

## 中文操作要点

先在独立的 ComfyUI 环境加载 JSON，按节点表配置缺失插件，重新选择本机模型。运行上方命令即可自动复制样例和原始接缝掩码。工具遇到已有目录会停止，若需重新准备，请先备份并移走旧目录。单图流程检查 187、188、189、290，批量流程先把 382 设为 1，确认三路输入对应同一件单品再恢复样本数。节点 290 使用随包提供的 seam.png 的透明通道。工作流已做结构检查，未进行 GPU 端到端验证。
