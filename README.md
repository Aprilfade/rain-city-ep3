# 雨之城同人短片 · 第三集本地出片交接

> **本仓库已于 2026-12-23 按要求公开。** 官方原片、游戏角色与既有成片的版权归原权利人所有，仅用于同人创作与评论；请勿二次转载、搬运或商用。如权利人提出异议，会立即移除相关素材。
> 本仓库中的剧情均为同人创作，不代表《雨之城》官方设定。

这个仓库承接上一阶段在 Codex 里的本地视频工作，并把「本地跑视频」与「GPT 写其余流程」拆开协作。

## 最新交付（2026-12-25）：第三集 v4 · S08 精修

- **v4 成片（只改 S08）**：[`outputs/ep3-v4/这次换我记录你.mp4`](outputs/ep3-v4/这次换我记录你.mp4) — 48.79 秒 / 1920×1080 / 24fps / 2.35:1 宽银幕；SHA-256 `F736A2A3…E461`
- **S08 新设计**：由「黑发女孩正面近景」改为**纱雪视角过肩**（左前景纱雪蓝贝雷帽/深红棕发/白肩虚化；中景偏右黑发女孩对视、轻点头、克制浅笑；极慢推进），解决与 S04 构图重复。只有 S08 更新；S01–S07、S09–S12、旁白、字幕、音乐、音效、片尾、封面与 v3 相同，v3 原成片保留。
- [v4 每 2 秒完整联系表](outputs/ep3-v4/这次换我记录你-联系表-每2秒.jpg) · [v4 完整时间线 JSON](outputs/ep3-v4/这次换我记录你-时间线.json) / [可读版](outputs/ep3-v4/这次换我记录你-时间线.md) · [v4 验收报告](outputs/ep3-v4/这次换我记录你-验收报告.md) · [v4 发布包说明](outputs/ep3-v4/README.md)
- **新 S08 全部素材 / 对比图 / 参数 / 报告**：[`outputs/ep3-v3/s08-refine/`](outputs/ep3-v3/s08-refine/S08_refine_report.md) — 新首帧、H3 原始输出、定长 101f、调色版、新旧对比、S04 构图对照、显存采样

## 上一版：第三集 v3 全片重制（2026-12-25）

- **成片、完整时间线与全部新画面素材**：[`outputs/ep3-v3/`](outputs/ep3-v3/README.md)（v3 原片保留；v4 未改动的素材仍在这里）
  - [`这次换我记录你.mp4`](outputs/ep3-v3/这次换我记录你.mp4) — 48.79 秒 / 1920×1080 / 24fps / 2.35:1 宽银幕 / H.264 + AAC
  - [`这次换我记录你-时间线.json`](outputs/ep3-v3/这次换我记录你-时间线.json) + [`这次换我记录你-时间线.md`](outputs/ep3-v3/这次换我记录你-时间线.md)
  - 逐镜审片：[`这次换我记录你-联系表-每2秒.jpg`](outputs/ep3-v3/这次换我记录你-联系表-每2秒.jpg)（4000×2708，25 格，t=0,2,…,48s）
  - 新封面、投稿文案、烧录字幕（ASS / SRT）、验收报告、12 张 2K 新图、7 条本地 H3 片段、完整混音与 11 句 VO
- 本地视频模型报告：[`docs/local-h3-video-report.md`](docs/local-h3-video-report.md)（WanGP + MiniMax H3 的部署、规格、能力与限制）
- 本版为给官方「雨之城博主养成日记」制作的同人二创（非官方出品）：场景图由即梦 Seedream 5.0 Flash 重新生成，动态镜头由本地 MiniMax H3 重跑，不使用前两集旧镜头。

## 分工

| 角色 | 负责 | 说明 |
|---|---|---|
| 本地视频侧（当前已接管） | 运行 ComfyUI + Wan 2.2 TI2V 5B；按分镜出 2–5 秒级 I2V 镜头（推荐 2–3.4 秒）；抽帧质检；保存原始片段、参数与 manifest；按需在本地跑 ffmpeg 渲染 | 所有 GPU 与 D 盘大文件操作都在本地完成，不上传模型权重 |
| GPT 侧 | 第三集剧本、分镜、台词/字幕、Wan 提示词、剪辑方案、封面文案、投稿标题/简介/置顶评论 | 从 [`HANDOFF_FOR_GPT.md`](HANDOFF_FOR_GPT.md) 开始；把成品写进 `ep3/` |
| 用户 | 决定剧情方向、审核终稿、管理 GitHub 账号 `Aprilfade`、最终投稿 | 仓库已于 2026-12-23 公开 |

## 当前进度

- 本地 ComfyUI + Wan 2.2 TI2V 5B 环境已经安装完成并跑通三次测试，**当前版 PyTorch 2.9.1+cu130**。
- 已确认稳定可用的单镜头规格：**832×480、49 帧、24 fps（2.04 秒）、24 步、CFG 4.5、seed 固定**，单镜约 2–2.6 分钟。
- 单镜时长上限实测：**81 帧（3.375 秒）依然稳定**（约 4 分钟）；**121 帧（5.04 秒）可完整出片**（约 6.6 分钟），末段有轻微脸型/发型漂移，仍属可用。**建议分镜按 2–3.4 秒/镜，单镜硬上限 5.04 秒**；详见 [`docs/local-wan-report.md`](docs/local-wan-report.md)。
- 从纱雪雨中微笑首帧生成的新镜头 `samples/sha_smile_local.mp4` 效果稳定，可作为第三集的 2 秒补镜候选。
- 详细测试、参数与限制见 [`STATUS.md`](STATUS.md) 和 [`docs/local-wan-report.md`](docs/local-wan-report.md)。
- 第三集尚未定稿：上一阶段只留有一个方向草稿《明天见》，GPT 可以保留、改写或另起。模板在 `ep3/`。

## 仓库里有什么

- [`HANDOFF_FOR_GPT.md`](HANDOFF_FOR_GPT.md) — **给 GPT 的交接任务书**（先读这个）
- [`PROMPT_FOR_GPT.md`](PROMPT_FOR_GPT.md) — 可直接复制发给 GPT 的完整工作提示词
- [`STATUS.md`](STATUS.md) — 本地工作现状、已验证结果、未完成事项
- [`docs/`](docs/) — 系列设定、原片时间线、本地 Wan 报告、资产清单
- [`outputs/`](outputs/) — 前几集的成片、封面、投稿文案，以及 ComfyUI 工作流与启动脚本
- [`assets/`](assets/) — 生成素材与官方原片（版权归原权利人，仅用于本项目创作/评论，请勿二次分发）
- [`samples/`](samples/) — 本地 Wan 测试片段、联系表和关键帧
- [`tools/`](tools/) — 本地 Wan 出片工具 `wan.py` 与调用示例
- [`workflow/`](workflow/) — ComfyUI 可导入的 `Wan2.2-本地图生视频.json`
- [`ep3/`](ep3/) — **GPT 的写作工作区**：剧本、分镜、镜头请求、剪辑方案、投稿文案

## 本地视频怎么启动

1. 双击 [`outputs/启动本地视频.cmd`](outputs/启动本地视频.cmd)。它会检查 8188 端口，必要时启动 ComfyUI 并打开 `http://127.0.0.1:8188`。
2. 在 ComfyUI 里导入 [`workflow/Wan2.2-本地图生视频.json`](workflow/Wan2.2-本地图生视频.json)，上传首帧、改提示词，点运行。
3. 无界面批量出片用 [`tools/wan.py`](tools/wan.py)：

```powershell
cd 'C:\Users\ice\Documents\Codex\2026-12-23\image-https-i1-hdslb-com-bfs'
python work/local/wan.py status
python work/local/wan.py batch --jobs ep3/shot_requests.json --outdir work/local/ep3
```

> 仓库里的 `tools/wan.py` 是 `work/local/wan.py` 的副本。实际运行仍用项目里的 `work/local/wan.py`；改动后请同步。

## 本地环境（不要提交进仓库）

- `D:\ComfyUI-Wan\ComfyUI` — ComfyUI 0.49.0，离线模式，禁用自定义节点
- `D:\ComfyUI-Wan\venv` — Python 3.12 + PyTorch 2.9.1+cu130 + torchvision 0.24.1+cu130 + torchaudio 2.9.1+cu130
- `D:\ComfyUI-Wan\models` — `wan2.2_ti2v_5B_fp16.safetensors`、`umt5_xxl_fp8_e4m3fn_scaled.safetensors`、`wan2.2_vae.safetensors`
- `D:\ComfyUI-Wan\setup` — 过渡缓存与下载分片，不属于交付物
- 服务地址：`http://127.0.0.1:8188`（仅本机）
- 模型权重约 18GB，**只留在本机**，不放进 GitHub

## 协作约定

- GPT 写好的内容放在 `ep3/`；推荐提交到分支 `gpt/ep3` 或直接发 PR，不要覆盖 `outputs/` 里的既有成片。
- 所有新镜头只从 `assets/clean/`、`assets/source/` 或 `ep3/start_frames/` 里的图出发；所有 Wan 请求以秒为单位只说清楚**一个连续动作**，不要写多镜头。
- 不要承诺本地 Wan 能做到：长镜头、复杂分镜、对口型、文字出现在画面里、稳定的多人互动。详见限制。
- 提交到公开平台前：按 B 站活动要求如实标注 AI；遵守原片与游戏素材的版权、活动和首发规则。
