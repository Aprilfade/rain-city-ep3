# 本地 Wan 2.2 TI2V 5B 实测报告

## 环境

- GPU：NVIDIA GeForce RTX 4060 Laptop GPU，8GB VRAM
- RAM：32GB
- ComfyUI 0.49.0，`--offline --disable-all-custom-nodes --reserve-vram 1.1 --disable-dynamic-vram --disable-pinned-memory --preview-method none`
- PyTorch 2.9.1+cu130（此前为 cu128，已升级）
- 模型：
  - `D:\ComfyUI-Wan\models\diffusion_models\wan2.2_ti2v_5B_fp16.safetensors`
  - `D:\ComfyUI-Wan\models\text_encoders\umt5_xxl_fp8_e4m3fn_scaled.safetensors`
  - `D:\ComfyUI-Wan\models\vae\wan2.2_vae.safetensors`

## 实测表

| 编号 | 规格 | 关键参数 | 耗时 | 结果 |
|---|---|---|---|---|
| Rain_00001 | 512×288，33 帧，16fps | fp8 权重，20 步，shift 5，CUDA 12.8 | ~66.5s | 能出片，但后半段明显偏色与色块，不可用 |
| Rain_00002 | 640×352，49 帧，24fps | 默认权重，20 步，shift 8，CUDA 12.8 | ~80.3s | 前半段改善，片尾眼睛明显变坏，不可用 |
| **Rain_00003** | **832×480，49 帧，24fps** | **默认权重，24 步，CFG 4.5，shift 5，seed 5600871，CUDA 13.0** | **149.9s** | **无偏色/色块；主体稳定，约 1.4–1.7 秒自然眨眼一次，整体可用**（测试首帧是中性表情） |
| test_smile_v2 | 832×480，49 帧，24fps | 20 步，CFG 4.5，seed 5600871，长 prompt + 加强 negative | 132.2s | 前 1.3 秒可以，片尾头明显转向侧面；不推荐 |
| **sha_smile_local** | **832×480，49 帧，24fps** | **24 步，CFG 4.5，seed 5600871，首帧为微笑回头** | **156.3s** | **脸部与机位稳定，眼神渐柔并轻眨；推荐作为补镜候选** |
| **sha_smile_81** | **832×480，81 帧，24fps（3.375 秒）** | **24 步，CFG 4.5，seed 5600871，同一首帧** | **237.3s** | **稳定，面部/发型只极轻微变化；推荐** |
| **sha_smile_121** | **832×480，121 帧，24fps（5.042 秒）** | **24 步，CFG 4.5，seed 5600871，同一首帧** | **396.5s** | **完整出片，无 OOM/偏色；末段脸型、发长、机位轻微漂移；5 秒上限** |

> 注：Rain_00003 的原始文件在 `D:\ComfyUI-Wan\ComfyUI\output\WanLocal\Rain_00003_.mp4`；`samples/rain3_cuda13.mp4` 是它的副本。`samples/start_neutral.png` 是从《第二把伞》中抽的中性表情首帧。

## 已验证推荐参数

```json
{
  "width": 832, "height": 480, "frames": 49, "fps": 24,
  "steps": 24, "cfg": 4.5, "seed": 5600871, "shift": 5.0,
  "sampler_name": "uni_pc", "scheduler": "simple",
  "weight_dtype": "default"
}
```

## 模型实际能做到

- 给定一张首帧，生成 **2–5 秒**、832×480、24fps 的连续小动态。已验证帧数：49 帧（2.04s）、81 帧（3.375s）、121 帧（5.04s）；必须满足 4n+1。
- 微表情：自然眨眼、轻微嘴角变化、轻微呼吸、发丝/衣料/雨滴运动。
- 机位基本不动时，脸部和服装大体稳定（24 步明显比 20 步稳）。
- 首帧可以来自任何现有 16:9 画面（1280×720 或 1920×1080 均测过；模型会用 832×480 生成）。

## 时长怎么选（重要）

| 帧数 | 成片时长 | 单镜耗时 | 质量/适用 |
|---:|---:|---:|---|
| 49 | 2.04 秒 | ~2.6 分钟 | 最稳，默认首选；适合短反应、眼神、雨滴 |
| 81 | 3.375 秒 | ~4 分钟 | 稳定；适合需要一句短台词/一个完整情绪转折的镜头；**推荐上限** |
| 121 | 5.04 秒 | ~6.6 分钟 | 可完整出片，但末段脸型、发长与机位有轻微漂移；作为单镜硬上限，慎用 |

**建议**：分镜按 2–3.4 秒写；除非确实需要长一点的凝视或一句独白，才用 5 秒。不要写到 5 秒以上。整片里建议本地 Wan 总时长控制在 10–16 秒（4–5 镜），其余用已有干净素材，这样观感最接近前两集。

## 实际限制 / 不要写进分镜的要求

- **不能**可靠生成多镜头、多动作段落、镜头切换或长视频。一次只给一个连续动作，且**不超过 5.04 秒**。
- **不能**保证“眼睛一直睁开”“嘴唇不动”这类强约束；眨眼、轻微张嘴可能仍出现。若不能接受，就选动作里本来就包含眨眼（如“慢慢眨眼后微笑”），或剪掉不合适的尾段。
- **不能**做对口型/同步说话；不要依赖画面中人物说台词。
- **不能**在画面里生成清晰中文字/字幕；文字一律后期叠加。
- **不擅长**多人互动、复杂走位、镜头大幅推拉摇移；双人同镜请优先复用 `duo.mp4` 等已有镜头。
- 20 步时出现过片尾转头/变形；**请以 24 步为准**。
- 832×480 放大到 1080p 会明显偏软；当成局部特写或经过调色/暗角/颗粒/叠加包装的补镜更自然。
- 未测试超过 121 帧、1280×720、首尾帧控制、LoRA/加速节点；不要在第一批任务里依赖这些。
- 本地 832×480 放大到 1080p 后仍偏软；本轮没有 1080p 原生本地生成。
- 本轮不启用自定义节点，所以没有额外加速/LoRA。

## Agent 调用方式（给 GPT 的接口）

`ep3/shot_requests.json` 的每一条会被本地侧执行；输出和参数写进 `work/local/ep3/manifest.json`。字段见 `HANDOFF_FOR_GPT.md`。示例见 `tools/test_smile_local.json`、`tools/length_81.json`、`tools/length_121.json`；长镜头测试在 `samples/length/`。

## 测试首帧

`assets/clean/stills/`：

- `rain2_sha_turn.png` — 纱雪雨中回眸微笑（1280×720，第二集约 10.5s）
- `rain1_colleague_door.png` — 黑发女孩在店门口拿黄伞，看向镜头（1280×720，约 1.5s）
- `rain1_hidden_umbrella.png` — 黑发女孩背身藏黄伞，远处蓝伞（1280×720，约 6.5s）
- `rain2_window.png` — 窗内看蓝伞走远（1280×720，约 4.0s）
- `duo_box.png` — 夕阳下黑发女孩抱纸箱（1920×1080，约 0.6s）
- `duo_smile.png` — 夕阳下两人闭眼合照（1920×1080，约 11.4s）

`samples/start_neutral.png` — Rain_00003 使用的中性/微张嘴首帧（440×248 预览小图，原图为 `D:\ComfyUI-Wan\ComfyUI\input\rain-night.png`）。

## 本地服务操作

- 启动：双击 `outputs/启动本地视频.cmd`；或已有服务时直接打开 `http://127.0.0.1:8188`。
- 查状态：`python work/local/wan.py status`
- 批次：`python work/local/wan.py batch --jobs ep3/shot_requests.json --outdir work/local/ep3`
- 单个：见 `wan.py run --help`。
- 日志：`D:\ComfyUI-Wan\logs\err.log`（有进度条）；`D:\ComfyUI-Wan\logs\out.log`。
