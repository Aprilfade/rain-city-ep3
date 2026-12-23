# 当前状态

更新时间：2026-12-23（Asia/Shanghai）

## 已经完成（来自上一阶段 + 本阶段接管）

- [x] 确认即梦余额 0，前两集成片、封面、文案均保存在 `outputs/`。
- [x] 在 `D:\ComfyUI-Wan` 安装独立 ComfyUI 0.49.0 和 Wan 2.2 TI2V 5B 所需三份模型，均已校验。
- [x] 创建启动脚本 `outputs/启动本地视频.cmd`（仅本机，离线）。
- [x] 跑通 I2V：从《第二把伞》纱雪回头画面生成 `Rain_00001`、`Rain_00002`、`Rain_00003`。
- [x] 切换到 PyTorch 2.9.1+cu130，修复旧版 CUDA 12.8 的警告。
- [x] 导出并验证 ComfyUI 工作流 `Wan2.2-本地图生视频.json` 可被前端读取、转换出正确 API 图（`work/uigraph.json`）。
- [x] 写好本地出片工具 `work/local/wan.py`（提交、轮询、复制结果、写 manifest、批次续跑）。
- [x] 建立私有 GitHub 仓库 `Aprilfade/rain-city-ep3` 作为 GPT/本地协作交接。

## 本阶段新增测试

### `test_smile_v2`（已跑，未选为推荐方案）

- 832×480 / 49 帧 / 24 fps / 20 步 / seed 5600871 / CFG 4.5
- 约 132 秒
- 前约 1.3 秒自然，但最后一秒头明显转向侧面，出现侧脸——不适合作为固定机位特写。
- 结论：这条 prompt + 20 步不稳定，**不推荐**，只留作对照。

### `sha_smile_local`（已跑，推荐）

- 首帧：`assets/clean/stills/rain2_sha_turn.png`（《第二把伞》约 10.5 秒纱雪微笑回头）
- 832×480 / 49 帧 / 24 fps / 24 步 / seed 5600871
- 耗时 156.3 秒；输出 `samples/sha_smile_local.mp4`（220,676 字节，2.04 秒）与 `samples/sha_smile_local_sheet.jpg`。
- 结果：首帧本身已是微笑，模型让眼神更柔、轻微垂眼/眨眼，全片脸部与机位稳定，无明显形变；可作为「纱雪温柔回望」的补镜候选。
- 备注：1.0 秒附近眼神略偏眯；如果剪进成片，可截取 0–1.6 秒使用，或由 GPT 分镜决定使用整段。

## 推荐的本地 Wan 参数

| 参数 | 值 |
|---|---|
| 模型 | `wan2.2_ti2v_5B_fp16.safetensors`，`weight_dtype=default` |
| 文本编码器 | `umt5_xxl_fp8_e4m3fn_scaled.safetensors`，type `wan` |
| VAE | `wan2.2_vae.safetensors` |
| 分辨率 | 832×480（16:9） |
| 帧数 | 49（4n+1；约 2.04 秒） |
| FPS | 24 |
| steps | 24 |
| CFG | 4.5 |
| sampler / scheduler | `uni_pc` / `simple` |
| shift | 5.0 |
| seed | 可控，建议每条固定并记录；5600871 已验证 |

## 尚未完成 / 不承诺

- [ ] 第三集剧本、分镜、标题、投稿文案——交由 GPT，在 `ep3/` 里产出。
- [ ] 更长帧数（65/81/121 帧）、更高分辨率（1280×720）——未测，8GB 显存可能 OOM 或很慢。
- [ ] 多人同镜稳定互动、对口型、文字入画——5B 本地模型不擅长，不建议放进 GPT 的分镜。
- [ ] 本地 TTS：尚未配置新配音；上一阶段即梦余额为 0。可选方案（Edge TTS / Windows SAPI / 复用既有语音）待 GPT 确定台词后由本地侧验证。
- [ ] 最终成片剪辑、字幕、混音、封面——等待 GPT 的分镜/文案/剪辑计划，由本地侧用 ffmpeg 执行或由 GPT 提供脚本。

## 当前本地服务

- `http://127.0.0.1:8188` 服务由 `D:\ComfyUI-Wan\venv` 启动，`pytorch 2.9.1+cu130`，GPU 为 RTX 4060 Laptop 8GB。
- 同一时间只跑一条；`work/local/wan.py batch` 自动串行。
