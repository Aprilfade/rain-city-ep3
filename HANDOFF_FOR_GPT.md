# 给 GPT 的交接任务书

## 一句话

你负责《雨之城》同人短片第三集的**全部创作与后期设计**；本地侧负责把 Wan 2.2 跑成真实镜头，并按你的方案在本地执行渲染。当前目标不是推翻前两集，而是在它们之上做一部 **35–55 秒、可独立观看、适合参加「雨之城博主养成日记」** 的续作。

请先从本仓库根目录的 `README.md`、`STATUS.md` 开始，再按顺序看：

1. [`docs/series-bible.md`](docs/series-bible.md) — 前两集完整故事、人物、台词、声音与主题。
2. [`docs/source-timeline.md`](docs/source-timeline.md) — 官方 Vlog 可复用的镜头与时间码。
3. [`docs/local-wan-report.md`](docs/local-wan-report.md) — 本地模型实测能力、限制、推荐参数。
4. [`docs/asset-inventory.md`](docs/asset-inventory.md) — 可用原片、干净素材、首帧、参考图、既有输出。
5. [`samples/`](samples/) — 本地 Wan 测试视频与联系表（先看图和视频，知道模型实际能做什么）。

## 上一阶段停在哪里

- 《倒数到一以前》（48.6 秒）和《第二把伞》（48.75 秒）已完成，均在本仓库 `outputs/`。
- 即梦积分已用尽（余额 0），所以第三集不能再按前两集「整段多镜头 Seedance 生成」的方式做。
- 本地已装好 **ComfyUI + Wan 2.2 TI2V 5B**，已验证能从一张首帧生成 832×480 / 24fps / 49 帧（2.04 秒）的单镜头。
- 之前的 GPT 只留下一个尚未定稿的第三集方向草稿：
  > 《明天见》：合照之后，那个每天陪纱雪下班的女孩忽然连续三天没有出现。纱雪翻看自己以前拍的所有 Vlog 素材，才发现每一段被她剪掉的废片里，都有那个女孩的身影。
- 这个方向**只是草稿**，不是用户已确认的剧本。你可以保留、重写，或换一个更合适的方向。请优先考虑：本地镜头能力有限、前两季已有的画面/配音素材能复用、35–55 秒要讲完整。

## 你的交付物（写到 `ep3/`）

建议全部用中文写；镜头 prompt 用英文（Wan 对英文提示响应更稳）。不要只交想法，要交可以直接执行的定稿。

### 1. `ep3/script.md`

- 标题（可给 2–3 个备选，标明首选）。
- Logline（一句话卖点）与完整故事梗概。
- 分段台词/旁白/字幕：每句标 `时间码 / 说话人 / 画面动作 / 字幕原文`。
- 开场 3 秒的钩子、情绪转折、结尾余味。
- 与第一、二集的呼应（哪一句台词/哪个道具/哪个动作回收）。
- 同人声明与 AI 使用声明（成片片尾或简介要说清楚）。

目标时长 35–55 秒。前两集节奏可参考：每集约 20–24 条短字幕，句子短、口语、有留白。

### 2. `ep3/storyboard.md`（或直接整合进 script）

一行一个镜头，至少包含：

| 字段 | 含义 |
|---|---|
| `shot_id` | S01、S02… |
| `in / out` | 成片时间码（精确到 0.1 秒） |
| `duration` | 镜头时长 |
| `visual` | 观众看到什么 |
| `source` | 素材来源：`assets/source/original-vlog.mp4@12.6-13.4`、`assets/clean/rain1.mp4@0-3`、`outputs/第二把伞.mp4@...`，或 `local-wan:<start_frame_id>` |
| `audio` | 旁白/对白/环境/音乐点 | 
| `caption` | 荧幕字幕原文（可不加标点或按风格） |

请尽量让**大部分镜头来自已有干净素材**（`assets/clean/` 或官方的干净段落），把本地 Wan 用在 2 秒级的“新表情/新瞬间”插入镜头上，而不是指望它撑起整场戏。

### 3. `ep3/shot_requests.json`

本地出片工具直接读取的 JSON 数组（无 BOM）。每个元素一条 2 秒 I2V 镜头：

```json
[
  {
    "name": "sha_smile",
    "image": "assets/clean/stills/rain2_sha_turn.png",
    "prompt": "Cinematic anime game close-up. A young woman ...",
    "negative": "talking, open mouth, ...",
    "width": 832,
    "height": 480,
    "frames": 49,
    "fps": 24,
    "steps": 24,
    "cfg": 4.5,
    "seed": 5600871,
    "shift": 5.0,
    "prefix": "WanLocal/ep3/sha_smile"
  }
]
```

可选字段：`prompt_file`、`sampler`、`scheduler`、`weight_dtype`、`out`。`image` 用相对仓库根目录的路径。一次不要排超过 6 条本地 Wan 镜头；每条约 2.5 分钟。若需要新首帧，请写清楚从哪个视频的哪个时间码抽，本地侧会补 `assets/clean/stills/`（同时软链/复制到 `work/local/stills/` 方便运行）。

**Prompt 写法建议**

- 用英文；开头固定写 `Cinematic anime game close-up.` 或 `Cinematic anime game medium shot.` 说明风格。
- 只描述**一个连续动作**：眨眼、微笑、抬头、发丝被风吹动、雨滴落下等。
- 明确 `Still camera. Consistent face, smooth subtle motion.`。
- 如不想角色开口，加 `She does not speak; her lips stay closed.`，negative 里写 `talking, open mouth, lip movement, speech`。
- **不要**写对话、多镜头、镜头切换、复杂走位、多人互动、文字/字幕入画、镜头大幅推拉。5B 模型做不到。
- 每镜头固定 seed 并记录；用 24 步比 20 步更稳（见报告）。

### 4. `ep3/edit_plan.md`

- 剪辑顺序、每段的源素材入出点、速度变化（变速/倒放/定格）、转场、画面叠加文字/聊天窗/时间戳等视觉包装。
- 字幕：可直接给 `.ass` 文本或一张字幕时间表；字号/位置风格沿用前两集：底部居中、白字粗体、深色描边，重点台词可浅蓝。
- 音频：从哪条既有音轨剪、需要哪些新音效/旁白、每句旁白的精确时间码与说话人。若复用前两集音色，请标明具体片段；新台词需说明音色与情绪。
- 片头/片尾标题卡、同人声明、AI 标注。
- 如果是可直接跑的 ffmpeg/脚本，也可以放 `ep3/render.py`，本地侧会复核后执行。

### 5. `ep3/copy.md`

- 推荐投稿标题（B 站风格，前 20 字有钩子）。
- 简介：推荐故事引子、原片来源、同人声明、AI 使用说明、活动话题 `#雨之城博主养成日记#`。
- 置顶评论：一个能让观众分享自己故事的提问。
- 封面文案：主标题 + 一句副标题，最好 6–14 个字。
- 发布备忘：AI 标注、活动话题、不要剧透的素材。

## 素材事实（避免写飞）

- 官方原片：`assets/source/original-vlog.mp4`，71.7 秒，1920×1080，30fps。主要是纱雪第一人称 Vlog：办公室开场、咖啡店、冰淇淋、夕阳奔跑、晚上写手账、对镜头挥手。
- 第一集《倒数到一以前》：已有一个 **12 秒双人夕阳镜头** `assets/clean/duo.mp4`（抱纸箱、相视而笑、闭眼合照），以及成片 `outputs/倒数到一以前.mp4`。
- 第二集《第二把伞》：干净素材 `assets/clean/rain1.mp4`（约 16 秒，纱雪撑蓝伞走来、同事藏黄伞等）、`rain2.mp4`（约 11 秒，挥手告别、窗外看着纱雪走回、纱雪微笑回头）、`assets/clean/duo.mp4`（纸箱闪回）。成片 `outputs/第二把伞.mp4`。
- 本地 Wan 测试首帧：`assets/clean/stills/rain2_sha_turn.png`（纱雪雨中微笑回头）、`rain1_colleague_door.png`（黑发同事在店门口拿黄伞）、`rain1_hidden_umbrella.png`（藏伞背影、远处蓝伞）、`rain2_window.png`（窗内看纱雪走远）、`duo_box.png`（夕阳纸箱）、`duo_smile.png`（闭眼合照），以及 `samples/start_neutral.png`（上一轮测试用的中性表情首帧）。
- 前两集配音是即梦音色：纱雪 = `7597329938055696906`，黑发同事 = `7597330555054592521`。现在余额 0，不能新生成同音色；`assets/audio/` 保留了第二集音乐、雨声、脚步声/点击音效等可复用音轨。新旁白需要另配（本地可试 Edge TTS / SAPI，音色会不同，需在交付说明中写明）。

## 协作方式

1. 读完资料后，在 `ep3/` 写剧本/分镜/请求/文案；建议开分支 `gpt/ep3` 后提交，或在对话里把内容交给用户贴回。不要直接改 `outputs/` 既有成片。
2. 本地侧拉取 `ep3/shot_requests.json`，按顺序出片，把结果与 `manifest.json`、抽帧放 `samples/ep3/`，并汇报每条的耗时与质量。
3. 你根据真实成片再修订剪辑方案/字幕/文案；本地侧再执行终剪。如此迭代到可投稿。
4. 所有改动保持 Private；不要上传 token、cookie、模型权重、安装目录或 `.codex` 会话。

## 底线

- 不伪造官方剧情；明确这是同人续写/原创虚构对白。
- 不承诺获奖；不编造播放数据。
- 本地 Wan 的成片是 832×480 的 2 秒镜头；若进成片需放大到 1080p，会明显比前两集的 Seedance 素材软。分镜里请把它当作**局部特写/情绪补镜**使用，必要时用调色、暗角、轻颗粒、遮罩或叠加字幕统一质感。
- 成片如需达到 30 秒参赛门槛，请务必让分镜总时长 ≥35 秒，最好 40–55 秒。
