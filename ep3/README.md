# 第三集 · GPT 工作区

这是给 GPT 的写作与后期设计目录。完整任务见 [`../HANDOFF_FOR_GPT.md`](../HANDOFF_FOR_GPT.md)。

## 需要产出的文件

| 文件 | 内容 | 状态 |
|---|---|---|
| `script.md` | 第三集定稿剧本：标题、logline、旁白/台词/字幕、分段节奏 | 待 GPT 写 |
| `storyboard.md` | 带时间码、素材来源、声音、字幕的分镜表 | 待 GPT 写 |
| `shot_requests.json` | 交给本地 Wan 的出片请求数组（1–6 条，推荐 2–3.4 秒/条，单镜上限 5.04 秒） | 待 GPT 写 |
| `edit_plan.md` | 剪辑、字幕、音轨、包装、片尾、封面的执行方案 | 待 GPT 写 |
| `copy.md` | 投稿标题、简介、置顶评论、封面文案、发布备忘 | 待 GPT 写 |
| `start_frames.md` | 需要本地侧新抽的首帧清单（视频 + 时间码 + 用途） | 有需要时写 |

## 写作顺序建议

1. 先读 `../docs/series-bible.md`、`../docs/source-timeline.md`、`../docs/local-wan-report.md`、`../docs/asset-inventory.md`。
2. 定故事与结尾，再写逐句台词（每句字幕 ≤ 18 个汉字左右，前两集节奏）；然后按「已有干净素材 → 少量 Wan 补镜」排分镜。
3. 由分镜反写 `shot_requests.json`，确保每条的 `image` 是已有文件，或已在 `start_frames.md` 中列出需要抽的新首帧。
4. 最后写 `copy.md` 与封面文案。

## 约定

- 交给本地侧的 Wan prompt 用英文，只写一个连续小动作，读 `../docs/local-wan-report.md` 的「实际限制」。
- 不要直接修改 `../outputs/` 里的既有成片；新文件写到 `ep3/` 或 `samples/ep3/`。
- 如需直接跑渲染，把方案写到 `ep3/edit_plan.md`；本地侧会按其执行并回填终剪。
- 模板只是骨架，可以整篇替换。

## 本地侧收到后会做什么

- 读取 `shot_requests.json`，按 24 步 / 832×480 / 24fps 出片（默认 49 帧；可指定 81 或 121 帧）；
- 保存每条原始 MP4 到 `work/local/ep3/NN_name.mp4`，写 `manifest.json`（seed、prompt、耗时、首帧）；
- 生成 `samples/ep3/NN_name.mp4` 和 `samples/ep3/contact_sheet.jpg`，供 GPT/用户检查；
- 把需要新抽的首帧从源视频抽出并回填 `assets/clean/stills/`；
- 按 `edit_plan.md` 用 ffmpeg 做粗剪/字幕/混音/封面，产物先放在 `outputs/` 前请等用户确认。
