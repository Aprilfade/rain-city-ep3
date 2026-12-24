# S08 新首帧生成记录（Seedream 5.0 Flash）

日期：2026-12-25（Asia/Shanghai）

## 1. 目标

为 S08「我不躲了」制作一张与 v3 同风格的**纱雪视角过肩**首帧：前景左侧是纱雪的肩/背、深红棕色头发和蓝色贝雷帽（虚化）；中景偏右是黑发女孩（低马尾、白制服、深色领带、胸牌），转身朝向纱雪、看向她；背景是咖啡馆暖灯、木饰面、雨夜玻璃窗。之后交给本地 H3 做点头、浅笑、极慢推进。

## 2. 使用的即梦节点与参数

- 工具：即梦 Dreamina Canvas CLI，项目 `cf71c07a-5536-41d8-a9b5-86264ce670ec`
- 模型：`high_aes_general_v50_flash`（Seedream 5.0 Flash）
- 模式：`i2i`；`21:9`；`2K` → 输出 **3024×1296**
- 积分：0 积分/张；本次 8 张候选均 0 积分
- 参考节点（按顺序）：
  1. `node_xe56qb9cad` — 参考视频 00:48.3 的 2.35:1 风格帧（沿用 v3 全部静帧同一风格参考，保证色调/3D 质感/颗粒一致）
  2. `node_rven6exzya` — v3 `stills/sha_smile.png`（当前 v3 的纱雪：深红棕发、蓝贝雷帽、白制服）
  3. `node_qjgsvv1w7g` — v3 `stills/colleague_yes.png`（当前 v3 的黑发女孩：低马尾、白制服、领带、胸牌）
- 另上传但未用于最终候选：`node_2388dhnsfm`（v3 cover_sha）、`node_9r7f37djea`（v3 sha_cafe），用于候选 D/前一轮对照；最终 H 只使用上面 3 个节点。
- 结果 resource：`be3a5827-9d0a-4ddf-8e0d-35840b0a7a6e`（候选 H）
- 原始回执：`receipts/first_frame_H.create.json`、`receipts/first_frame_H.download.json`

## 3. 最终采用：候选 H

文件：

- `S08_first_frame_seedream_2K.png`（3024×1296，Seedream 直出）
- `S08_first_frame_1280x544.png`（H3 输入，1280×544）
- `S08_first_frame_preview_1280.jpg`（1280 宽预览）

采用理由：

- 黑发女孩的脸型、眼睛、年龄感与 v3 `colleague_yes` / `colleague_decide` 最接近，人物比例未变；
- 纱雪只露出背面的蓝贝雷帽、深红棕发与白肩，位置在左前景且明显虚化，脸部不入镜；
- 黑发女孩在画面视觉中心偏右，身体与视线朝向纱雪，形成明确过肩对视；
- 白制服、深色领带、胸牌、肩章均可见；背景是原 v3 的暖灯 + 木饰面 + 雨夜窗；
- 与 S04 的正面中近景已明显不同（多了前景人物、改变了机位与景别）。

## 4. 最终首帧 Prompt（候选 H）

```text
A cinematic 3D anime film still from a high-budget CG animated feature, widescreen 2.35:1 composition. Match the high-end 3D CGI rendering style, soft natural film lighting, realistic camera optics, smooth semi-realistic 3D character faces, finely detailed hair strands, realistic fabric weave and stitching, shallow depth of field, gentle bloom, muted warm-cool film color grade, subtle 35mm film grain, high-budget animated film quality of the first reference image. Night inside a warm, cozy cafe. A true over-the-shoulder medium shot from behind Sha Xue. In the immediate foreground on the left, softly out of focus: the back of Sha Xue's head, her navy-blue beret, dark red-brown wavy hair, and the white shoulder of her uniform; she faces the other woman, her face not visible to the camera. In the sharp midground, right of center, the black-haired young woman with a low ponytail, warm dark brown eyes, white short-sleeve uniform shirt, dark tie, name badge and shoulder epaulettes is turned strongly three-quarters toward Sha Xue, body and face angled toward screen-left; she looks directly at Sha Xue with warm, attentive, slightly shy eyes and a soft, restrained, closed-mouth smile. The camera sees the front-left three-quarter of her face, not a frontal portrait; she is not looking at the viewer. Frame her from the chest up so her dark tie, ID badge and uniform details remain visible. Their eye-line is clear. Behind her: warm golden cafe lamps, wooden interior, a rain-streaked window with cool blue rainy-night bokeh. Soft warm film light on her face; foreground shoulder and beret fall away in shallow depth of field. No other people, no text, no watermark, no subtitles.
```

## 5. 候选与取舍（8 张，均 21:9 2K / 0 积分）

| 候选 | 参考组合 | 构图 / 观察 | 结论 |
|---|---|---|---|
| A | style + 旧纱雪 + 旧同事 | 过肩成立；同事脸更接近正面，前景纱雪较清楚 | 备选 |
| B | style + v3 纱雪 + v3 同事 | 过肩成立；前景更虚；同事仍偏正面 | 备选 |
| C | style + 旧纱雪 + v3 同事 | 与 A 相近 | 未采用 |
| D | style + v3 cover_sha + 旧同事 | 与 B 相近 | 未采用 |
| E | style + 旧纱雪 + 旧同事（更强 3/4） | 更强的 3/4 侧身与眼神；但胸牌/领带被裁掉 | 备选（构图强，服装细节少） |
| F | style + v3 纱雪 + v3 同事（更强 3/4） | 3/4 侧身；人物脸部略偏年轻 | 备选 |
| G | style + 旧纱雪 + 旧同事（胸上景） | 3/4 侧身 + 领带/胸牌；脸型略偏成熟 | 备选 |
| **H** | **style + v3 纱雪 + v3 同事（胸上景）** | **3/4 侧身 + 领带/胸牌 + 保留 v3 脸型；前景纱雪虚化明确** | **采用** |

候选图在以下位置（未全部上传，体积较大）：

- 本地工作区：`work/local/ep3_v3/s08_refine/candidates/`
- 仓库内只有采用的首帧（本目录）；A/B/E/F/G 的 PNG 未随包上传。

## 6. 下一步 H3

候选 H 直接作为 H3 首帧（1280×544）。H3 提示词、种子、耗时、显存见 `S08_H3_settings.json`、`S08_H3_generation.md` 与 `S08_H3_result.json`。
