# S08 新 H3 生成记录（WanGP + MiniMax H3 14B）

日期：2026-12-25（Asia/Shanghai）

## 1. 输入

- 首帧：`S08_first_frame_1280x544.png`（由 `S08_first_frame_seedream_2K.png` 等比缩到 1280×544）
- 生成记录：`S08_first_frame_generation.md`

## 2. 参数（`S08_H3_settings.json`）

| 项 | 值 |
|---|---|
| 模型 | `minimax_h3_fl2va_hyperflow`（MiniMax H3 FL2VA HyperFlow Flash 14B） |
| 部署 | WanGP v22.02，`D:\WanGP`，RTX 4060 Laptop 8GB |
| config | `text_encoder=distilled_4b,video_vae=int8_convrot` |
| 分辨率 | **1280×544**（2.35:1） |
| 帧率 | 24fps |
| 生成帧数 / `video_length` | 124（5.167 s） |
| 成片取段 | 前 **101 帧**（0–4.208333 s），与旧 S08 时间位置、长度完全一致 |
| 推理步数 | 6 |
| sliding window | `sliding_window_size=124`，`overlap=18` |
| seed | **5800801** |
| 首帧类型 | `image_prompt_type=S`，`image_start=.../S08_first_frame_1280x544.png` |

## 3. H3 Prompt（逐字）

```text
(First Frame) <Picture 1> belongs to [Shot 1] at 0.00 seconds.
integrated_multimodal_description: [Shot 1] A cinematic 3D anime film over-the-shoulder medium shot at night in a warm cozy cafe, high-end CG animated feature quality, continuing the exact first frame. In the left foreground, the back of Sha Xue's head with her navy-blue beret, dark red-brown wavy hair and white uniform shoulder stays softly out of focus; she faces away from the camera and does not turn around. In the sharp midground, slightly right of center, the black-haired young woman with a low ponytail, warm dark brown eyes, white short-sleeve uniform shirt, dark tie and badge stands turned three-quarters toward Sha Xue, looking directly at her with warm, attentive, slightly shy eyes. Over this short shot, she holds the gentle eye contact with Sha Xue, gives one small, slow, gentle nod, and her lips gradually soften into a natural, restrained, closed-mouth smile; her eyes warm and brighten a little; her shoulders relax. A few strands of her hair move slightly. Sha Xue's foreground hair, beret and shoulder remain soft and blurred, with only a tiny natural shift. The camera very slowly and smoothly pushes in toward the black-haired woman's face, a gentle dolly-in. No cuts, no sudden movement, no shake. Keep consistent face, hairstyle, uniform, proportions and eyeline; smooth natural motion, no face morphing, no extra fingers, no hands, no sudden head turns, no speaking, no lip-sync. Warm golden cafe lamps, wooden interior and a rain-streaked window with cool blue bokeh behind; soft warm film light on her face, shallow depth of field, subtle film grain.
overall_soundscape: Soft steady rain outside, quiet warm cafe room tone, faint distant city hum. No dialogue, no voices, no footsteps, no speech.
non_diegetic_music: None.
```

## 4. 实测结果（`S08_H3_result.json`）

| 项 | 实测 |
|---|---|
| 生成状态 | success=True，无 error |
| 生成耗时 | **239.3 s**（约 4 分 0 秒，含模型加载/文本编码/推理/解码） |
| 原始输出 | `S08_new_124f_raw.mp4`，124 帧 / 5.166667 s / 1280×544 / 24fps |
| 原始音频 | H3 原生 AAC 仅保留在 raw 中，**未使用**；成片使用原 v3 混音 |
| 峰值显存 | **4789 MiB / 8188 MiB**（`nvidia-smi` 1s 采样，共 222 个样本；起始基线 1563 MiB，其他进程占用；H3 运行期间 GPU 利用率峰值 100%；**无 OOM**） |
| 显存对照 | v3 的 10 秒 1280×704 长镜峰值约 6.2GB；本次 5 秒 1280×544 短镜为 4789 MiB，未增加显存配置 |
| 推进验证 | OpenCV ORB 相似变换：从第 0 帧到约第 102 帧，画面尺度约 **1.10×**（模型内极慢 dolly-in；**没有加后期 zoom**） |
| 取段 | 前 101 帧；`S08_new_h3_1280x544.mp4`（101f / 4.208333 s / 1280×544） |

原始显存采样：`S08_H3_vram_samples.jsonl`（每行 `{t, used_mib, total_mib, util}`）。原始 WanGP 输出同时保存在 `D:\WanGP\ep3_v4_outputs\S08_ots_v1.mp4`（本机）。

## 5. 后处理

- 按 v3 完全相同的滤镜出 1920×1080 分镜：`fps=24, scale=1920:816:flags=lanczos, CINE, tpad, pad=1920:1080:0:132:black, setsar=1, format=yuv420p`；libx264 medium / CRF13 / 24fps / 101 帧。
- 输出 `S08_new_graded_1920x1080.mp4`（101f / 4.208333 s / 1920×1080），另存本机 `work/local/ep3_v4/video/segments/S08.mp4` 用于成片拼接。
- 成片 v4 重新封装：同 v3 的 libx264 slow CRF14 + AAC 256k；仅 S08 使用新分段，其余 11 段为 v3 同字节分段。
