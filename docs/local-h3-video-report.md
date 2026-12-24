# 本地视频生成模型报告：WanGP + MiniMax H3

更新时间：2026-12-25（Asia/Shanghai）

本文记录本机新接入的本地视频生成模型 **MiniMax H3 FL2VA HyperFlow Flash 14B**（WanGP 部署）的安装信息、实测规格、实际能力与限制。它与上一阶段的 `docs/local-wan-report.md`（ComfyUI + Wan 2.2 TI2V 5B）并存；**第三集《这次，换我记录你》的 2.35:1 重制版已改用 H3 生成全部动态镜头**，Wan 2.2 5B 仅作为早期试验保留。

> 范围说明：本文的“本地模型”指跑在本机 GPU 上的 WanGP + MiniMax H3。第三集里的 2K 场景图由 **即梦 Seedream 5.0 Flash（云端）**生成，不是本地模型；本地 H3 只负责“给一张首帧，生成一段视频”。模型权重、原始生成片段与本地运行日志都不进 Git。

## 1. 硬件与部署

| 项 | 实测环境 |
|---|---|
| GPU | NVIDIA GeForce RTX 4060 Laptop GPU，8GB VRAM |
| 系统内存 | 32GB |
| 本地部署目录 | `D:\WanGP`（WanGP v22.02） |
| Python 环境 | `D:\WanGP\env_uv`，Python 3.11.14 |
| PyTorch | 2.10.0+cu130 |
| 模型标识 | `minimax_h3_fl2va_hyperflow` |
| 主要权重 | `MiniMax-H3-FL2VA-HyperFlow-Flash-14B_int8_convrot.safetensors`（约 14.22GB） |
| 其他权重 | 音频 VAE `MiniMax-H3-audio_vae_fp32.safetensors`（约 0.56GB）、`distilled_4b` 文本编码器、`int8_convrot` 视频 VAE、`P-H3-Image-Qwen3-VL-4B` 等 |
| 权重 / 安装体积 | `ckpts` 约 24.5GB；加上 Python 环境、缓存后安装目录约 50.66GB，全部在 D 盘 |
| 峰值显存 | 10 秒 1280×704、6 步实测约 6.2GB / 8GB；**无 OOM**。5 秒 1280×544 未单独记录显存峰值，但同样完整跑通 |

现有 Wan 2.2 5B 环境在 `D:\ComfyUI-Wan`（ComfyUI 0.49.0，PyTorch 2.9.1+cu130），详见 [`local-wan-report.md`](local-wan-report.md)。两者不要同时跑同一张显卡；H3 跑完一批后进程退出，显存释放。

## 2. 实测规格与耗时

H3 是 6 步蒸馏的 HyperFlow 模型；本机只验证了 **first-frame I2V（图生视频）**，没有验证纯文生视频、首尾帧或音频引导。所有输出为 24fps，首帧内容与构图被保留。

### 2.1 16:9 长镜头（1280×704）

| 参数 | 值 |
|---|---|
| 分辨率 | 1280×704 |
| 帧率 / 帧数 | 24fps / 243 帧（10.125 秒） |
| 推理步数 | 6 |
| `config` | `text_encoder=distilled_4b,video_vae=int8_convrot` |
| 实测耗时 | 约 11.4–11.8 分钟/条（685–709 秒；含模型加载的首跑约 12 分 24 秒） |
| 实测 seed | 5600871（黑发女孩门口决定）；5600872–5600873 等 |

### 2.2 2.35:1 短镜头（1280×544）

参考电影感的 2.35:1 画幅可用 H3 原生输出，不必先生成 16:9 再裁切：

| 参数 | 值 |
|---|---|
| 分辨率 | 1280×544（2.35:1） |
| 帧率 | 24fps |
| 短版 | 124 帧（5.167 秒），实测 239.4–274.0 秒/条（约 4.0–4.6 分钟） |
| 长一点的短版 | 141 帧（5.875 秒），实测 261.1 秒 |
| 推理步数 | 6 |
| WanGP `video_length` | WanGP 会将对齐到 `5 + 17k` 帧；实测 **124 / 141 / 243** 均可用 |
| 实测 seed | 5700001–5700007（第三集重制版的 7 条镜头） |

**结论：** 5 秒级（124 帧）是当前性价比最高的规格——约为 10 秒镜头耗时的三分之一，足够覆盖第三集每个镜头 2.7–4.5 秒的实际用段；需要 5.5 秒左右时用 141 帧。10 秒镜头仍可用于更长的凝视、慢反应或需要“把动作演完”的镜头，但整片不要每镜都用 10 秒。

### 2.3 与 ComfyUI Wan 2.2 5B 的实测对比

| 维度 | Wan 2.2 TI2V 5B（旧） | MiniMax H3 14B（新，主用） |
|---|---|---|
| 输出分辨率 | 832×480 | 1280×704（16:9）/ 1280×544（2.35:1） |
| 已验证时长 | 2.04 / 3.375 / 5.04 秒 | 5.167 / 5.875 / 10.125 秒 |
| 单镜耗时 | 2.6 / 4 / 6.6 分钟 | 约 4.0–4.6 分钟（5 秒级）/ 约 11.5 分钟（10 秒级） |
| 画质观感 | 偏软、偏 2D 游戏插画；5 秒末段易脸型/发型漂移 | 更接近半写实 3D CG 电影；脸、发丝、布料和雨/光更完整；10 秒仍稳定 |
| 多人 / 背面 | 未验证 | 双人背影并肩走、窗内背影目送已验证 |
| 原生音频 | 无 | 有 AAC，但很轻（mean 约 −47dB），实际成片未用 |
| 第三集成片 | 未使用（早期 5B 补镜试片留作对照） | 7 条动态镜头全部由 H3 生成 |

## 3. Prompt 写法（已验证有效）

H3 对结构化描述反应最好。建议按官方格式写“首帧归属 + 镜头描述 + 声音 + 非叙事音乐”，不要写成多镜头脚本：

```text
(First Frame) <Picture 1> belongs to [Shot 1] at 0.00 seconds.
integrated_multimodal_description: [Shot 1] A cinematic 3D anime film close-up at night in a cozy cafe beside a rain-streaked window. The same reddish-brown-haired young woman with amber eyes, a navy beret and a white uniform sits at a wooden table, resting her chin lightly on one hand. She looks toward the camera with a soft, natural, relaxed closed-mouth smile, eyes open and calm. Over this short shot, her smile warms gently; she gives one natural slow blink, her gaze drops softly for a moment and returns to the camera with a calm tender smile. She does not speak. The camera stays completely locked on her face and shoulders, no cuts, no zoom, no camera movement. Consistent face, hairstyle and clothing, smooth natural motion, detailed hair and fabric, warm lamp glow, blue rainy bokeh, subtle film grain.
overall_soundscape: Soft rain on the window, quiet warm cafe room tone, faint distant city hum. No dialogue, no voices, no speech.
non_diegetic_music: None.
```

要点：

- **一镜一动作**：只写一个连续动作（“抬手揉了揉眼 → 放下 → 眼睛看向镜头”），不要在同一条里切场景。
- **机位写死**：`camera stays completely locked, no cuts, no zoom, no camera movement`；需要慢跟随的步行镜头才写 `camera follows slowly behind them at a steady distance`。
- **表情写“放松、自然”**：避免夸张大笑、眯眼或长时间瞪镜头；`soft, relaxed, closed-mouth smile, eyes open and calm` 比 `happy smile` 更稳。
- **防止多出来的动作**：`She does not speak; lips stay gently closed.` 能压制大部分说话口型，但**不能保证 100% 不张嘴**；成片取用前要抽帧看。
- **首帧别太满**：构图在中间 16:9 安全区内留好人物/道具；H3 只是动起来，不会补全你首帧里没有的主体。
- **保留 seed**：同一 prompt 换 seed 会得到不同的微表情/眨眼时机；建议一条 seed 固定、记录，逐条人工选片。

## 4. 已验证能做到什么程度

以下均为 2026-12-24–25 第三集重制时逐条跑通、抽帧审过的结果（不代表理论极限）：

| 能力 | 实测结果 | 用法 |
|---|---|---|
| 单人近景微表情 | ✅ 黑发女孩抬眼/轻点头/浅笑（10 秒与 5 秒两版都稳定）；纱雪揉眼、叹气（5 秒，取 2.67s）；纱雪捧杯笑→低头啜饮（5 秒，取 4.29s）；纱雪托腮浅笑/眨眼（5 秒，取 4.5s） | 情绪点、独白镜头 |
| 双人背影 | ✅ 两人同撑一把蓝伞并肩走远、雨夜反光、镜头缓慢跟随（5.17s，取 3.42s）；无换脸/多手 | 关系镜头、转场 |
| 背影 + 环境 | ✅ 黑发女孩站窗内、看着远处蓝伞走远、手从玻璃上放下；雨滴、路灯、行人（5.875s，取 5.58s） | 开场、空镜式叙事 |
| 自然环境微动 | ✅ 雨、水洼倒影、蒸汽、室内暖灯、玻璃雨痕，在提示词内保持稳定 | 氛围 |
| 2K 静帧慢推 | 不经过 H3：即梦 Seedream 5.0 Flash 生成 21:9 / 3024×1296 图，后期 2D 慢推/轻推 + 颗粒 | 道具 insert、合照、群像 |
| 5 秒多镜 | ✅ 7 条全部成功、无 OOM；7 条耗时合计约 30.2 分钟 | 短片节奏 |
| 10 秒长镜 | ✅ 可出片，约 11.5 分钟；脸部/服装整体稳定，但末段有轻微构图变化、嘴部微动 | 需要较长凝视时 |

**当前实际成片可达程度：** 48.79 秒、1920×1080 / 24fps、2.35:1 宽银幕，7 条 H3 动态镜头（S01/S03/S04/S05/S06/S08/S10）+ 4 个 2K 新图慢推镜头 + 新首尾字卡；没有复用前两集成片镜头。H3 输出 1280×544 后等比放大 1.5 倍到 1920×816，再用统一低饱和电影调色、轻柔焦、细颗粒与 132px 上下黑边收口；截图看整体成立，但细节锐度仍不如 2K 慢推镜头。

## 5. 限制与不要承诺的事

1. **不能做对口型 / 同步台词。** H3 的“说话”只是随机嘴部微动；旁白必须后期另配。`does not speak; lips stay closed` 之后仍可能看到轻微张口，选段时避开即可。
2. **不能多镜头 / 复杂分镜。** 一条只生成一个连续镜头；镜头切换、跳时间、连续多个动作要拆成多条 H3 或后期剪。
3. **不擅长多人正脸互动。** 已验证的是双人背影并肩；两人正脸同镜互动、复杂走位、传递物品、握手等**未验证**，不要直接写进分镜。第三集里的双人正脸画面都是 2K 新图慢推，不是 H3 视频。
4. **不擅长精确手部 / 道具操作。** 捧杯、放下手、揉眼等已验证；复杂手势、把玩小物件、写字、递东西、摘戴眼镜等未验证，可能变形。
5. **不会在画面里写清晰文字。** 字幕、招牌字、手账字一律后期或美术字叠加。
6. **原生分辨率上限为 1280×544 / 1280×704。** 没有原生 1080p / 4K；放大到 1080p 会偏软，尤其是与 2K 静帧混剪时。当前用低饱和 / 暗角 / 颗粒 / 轻柔焦统一质感。
7. **单镜硬上限 10.125 秒（243 帧）已验证。** 更长的连续镜头未测，不承诺；5.875 秒以上在 2.35:1 下未测（141 帧已验证），不要让一条 H3 超过约 10 秒。
8. **不是图像生成模型。** H3 需要你给首帧；没有首帧就没有画面。第三集的 2K 图来自即梦 Seedream 5.0 Flash（云端），不要写成“本地生成”。
9. **原生音频不要直接用。** 有 AAC 音轨但极轻、且可能带无意义环境声；成片全部替换成已定稿的中文旁白、music / rain / click 混音。 
10. **不是 100% 可控。** 同一 prompt 不同 seed 会有不同表演；偶尔出现奇怪嘴角、眼神、手部或背景小物件。建议每条至少抽 5 帧/联系表复核，失败时换 seed 重跑同一条，而不是硬救。

## 6. 单条镜头实测记录（第三集重制版）

以下 7 条为 2.35:1 / 1280×544 / 6 步 / 24fps 的全程新跑；首帧均为即梦 Seedream 5.0 Flash 的 21:9 2K 新图（先缩到 1280×544 再送 H3）。

| 镜头 | 帧数 / 生成时长 | 生成耗时 | seed | 成片取段 | 结果 |
|---|---:|---:|---:|---:|---|
| 窗内目送（背影+蓝伞） | 141f / 5.875s | 261.1s | 5700002 | 0–5.583s | 稳定；雨、步行、手放下 |
| 深夜揉眼（单人） | 124f / 5.167s | 244.0s | 5700001 | 0–2.667s | 稳定；揉眼→低头 |
| 黑发女孩决定（门口） | 124f / 5.167s | 274.0s | 5700003 | 0–4.292s | 稳定；抬眼、小点头 |
| 蓝伞下并肩（双人背影） | 124f / 5.167s | 262.7s | 5700004 | 0–3.417s | 稳定；步态/雨/反光 |
| 咖啡馆笑开→啜饮（单人） | 124f / 5.167s | 272.4s | 5700005 | 0–4.292s | 稳定；笑→拿杯→喝 |
| 黑发女孩浅笑（门口） | 124f / 5.167s | 257.0s | 5700006 | 0–4.208s | 稳定；小点头、收笑 |
| 蛋糕旁托腮浅笑（单人） | 124f / 5.167s | 239.4s | 5700007 | 0–4.500s | 稳定；浅笑、眨眼、看回镜头 |

补充：上一版（16:9）实测过 10.125 秒 1280×704 的单人长镜（seed 5600871–5600873，685–709 秒/条），脸部稳定，但镜头比 5 秒版更容易在后半段出现轻微构图变化/嘴部微动。最终重制版为了节奏与效率，全部改用 5 秒级 2.35:1 镜头。

## 7. 推荐生产流程

1. **先有图，再有视频。** 2K 图用即梦 Seedream 5.0 Flash（21:9 / 2K）；构图给人物留中心安全区；不要用低清旧图放大当首帧。
2. 首帧缩到 1280×544（2.35:1）或 1280×704（16:9），用结构化 H3 prompt（见上）写“一个连续动作 + 锁机位”。
3. H3 一条一条串行跑；`video_length=124`（5.17s）为主；超过 5.17s 的用 141 帧。保留 seed 与输出。
4. 逐条抽帧验：脸型/眼睛/嘴/手/道具/背景；失败换 seed 重跑，不修图硬救。
5. 成片里取需要的区间，通常 2.7–4.5 秒；H3 原生音轨不用。
6. 放大到 1920×816（1280×544 的 1.5 倍），加上下 132px 黑边到 1920×1080；统一低饱和电影调色 + 轻柔焦 + 颗粒；2K 静帧用 2D 慢推填 insert；再用 ASS/SRT 叠字幕、与配音/配乐/音效混音。
7. 终检：1171 帧 / 24fps / 48.7917s；响度约 −15.9 LUFS；True Peak −1.1 dBFS；无黑帧异常；抽帧联系表复核。

## 8. 与仓库现有工具的关系

- `tools/wan.py` 与 `workflow/Wan2.2-本地图生视频.json` 只服务 **ComfyUI + Wan 2.2 5B**，不驱动 H3。
- H3 通过 WanGP 的 Python API 调用：`shared.api.init(root=..., output_dir=...)` → `session.submit_task(settings)` → 迭代 `job.events` → `job.result()`；一条一批、串行执行。本机运行脚本与日志不随仓库公开；本文记录的是稳定可复现的参数与经验。
- 权重（约 24.5GB）只留本机 D 盘，不进仓库；公开仓库只保留说明文档与已有的小体积样例。
- 本文不替代 [`local-wan-report.md`](local-wan-report.md)：5B 仍可在需要轻量 2 秒补镜时使用；H3 是质量优先时的主模型。

## 9. 第三集 v3 成片与完整时间线

- 发布包（48.79 秒成片、完整时间线 JSON / MD、封面、投稿文案、字幕、12 张 2K 新图、7 条 H3 输出、混音与 11 句 VO）：[`outputs/ep3-v3/README.md`](../outputs/ep3-v3/README.md)
- 本文第 2、6 节中的耗时、seed、分辨率和取段均来自这次第三集 v3 的实际生产记录。
