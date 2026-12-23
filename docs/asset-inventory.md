# 资产清单

> 所有路径相对仓库根目录。仓库已按要求公开；官方原片与游戏素材的版权归原权利人，仅用于本项目同人创作与评论，请勿二次转载、搬运或商用。

## 既有成片 / 投稿素材（`outputs/`）

| 文件 | 说明 |
|---|---|
| `倒数到一以前.mp4` | 主线第 1 集，48.6s，1080p/30fps |
| `倒数到一以前-封面.jpg` | 第 1 集封面 |
| `倒数到一以前-投稿文案.txt` | 第 1 集标题/简介/置顶评论/发布提醒 |
| `倒数到一以前-合照.png` | 第 1 集双人闭眼合照原图（1920×1080） |
| `第二把伞.mp4` | 主线第 2 集，48.75s，1080p/24fps |
| `第二把伞-封面.jpg` | 第 2 集封面 |
| `第二把伞-投稿文案.txt` | 第 2 集投稿素材 |
| `小红伞的第二份工作.mp4` + `小红伞封面.jpg` | 番外/早期版本，42s |
| `给纱雪的回信.mp4` + `封面.jpg` | 更早的回信版，39s |
| `Wan2.2-本地图生视频.json` | ComfyUI 可打开工作流（也可从 `workflow/` 取） |
| `启动本地视频.cmd` | 一键启动本地 ComfyUI |

## 干净素材（`assets/clean/`）

- `rain1.mp4` — 16.06s，1280×720，60fps
- `rain2.mp4` — 11.07s，1280×720，60fps
- `duo.mp4` — 12.06s，1920×1080，60fps
- `stills/` — 从干净素材抽的单帧 PNG，可做 Wan 首帧或封面参考
- `reference/` — 联系表（带时间码）、前两集封面副本

## 官方原片（`assets/source/`）

- `original-vlog.mp4` — 《（临时标题）纱雪的一天》，71.70s，1920×1080，30fps，原声
- 仅用于同人二创/评论参考；**不要把原片原样上传到视频平台或二次分发**。

## 音频（`assets/audio/`）

- `rainmusic.wav`、`rainbed.wav`、`click.wav`、`music.wav`
- 第二集配音片段（若需要复用旧台词）

## 本地 Wan 测试（`samples/`）

- `rain3_cuda13.mp4`、`rain3_sheet.jpg` — 推荐参数的第三轮测试
- `test_smile_v2.mp4`、`test_smile_v2_sheet.jpg` — 20 步长提示失败对照
- `sha_smile_local.mp4`、`sha_smile_local_sheet.jpg` — 微笑首帧测试（推荐）
- `start_neutral.png` — 中性表情首帧
- `length/sha_smile_81.mp4`、`length/sha_smile_81_sheet.jpg`、`length/sha_smile_81_last.png` — 3.375 秒稳定长镜头实测
- `length/sha_smile_121.mp4`、`length/sha_smile_121_sheet.jpg`、`length/sha_smile_121_last.png` — 5.042 秒单镜上限实测（末段轻微漂移）

## 工具与工作流

- `tools/wan.py` — 本地 Wan 批量提交/等待/保存/清单
- `tools/test_smile_v2.json`、`tools/test_smile_local.json` — 请求示例
- `tools/length_81.json`、`tools/length_121.json` — 3.375 秒 / 5.042 秒长镜头请求
- `workflow/Wan2.2-本地图生视频.json` — UI 工作流，含默认 832×480/49 帧/24 步
- `workflow/启动本地视频.cmd` — 启动脚本副本
- `docs/` — 本套说明

## 前两集的剪辑脚本样例（`examples/`）

- `examples/ep2_edit.py`、`ep2_final.py`、`ep2_mix.py`、`ep2.ass` — 第二集的分镜切条、ASS 字幕、混音与封装脚本，可作为第三集剪辑风格和 ffmpeg 用法参考。脚本里的路径以原工作目录为基准，不一定能直接从头跑。
