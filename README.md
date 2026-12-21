# xinyu-manhua-zhiyu · 新域治愈漫画技能

输入一句主题，生成 **9 张独立 3:4 竖版手绘水彩治愈漫画**（不是九宫格大图，每张单独发图文帖）。
九格一个主题、起承转合、中心格最暖；角色可换（水獭 / 橘猫 / 小兔子等），九张同一只不漂移；文案白名单 27 行；**绝对无水印**。

## 安装

解压后把整个 `xinyu-manhua-zhiyu/` 文件夹放到：

- 个人级（所有项目可用）：`C:\Users\<你>\.workbuddy\skills\xinyu-manhua-zhiyu\`
- 或项目级（仅当前工作区）：`<工作区>\.workbuddy\skills\xinyu-manhua-zhiyu\`

放好后，在对话里说「**治愈漫画** / **九张治愈漫画** / **小水獭漫画** / **橘猫漫画**」等即可触发。

## 怎么用（两阶段）

1. **出制作单**：告诉它「主题一句话 + 角色物种」。它会先出制作单（9 格文案 + 场景），并用 `scripts/validate_brief.py` 校验字数/起承转合/中心锚点/禁词。
2. **确认后出图**：确认制作单后，出 9 条独立提示词（`scripts/build_prompts.py`），再逐张出图。

## 生图配置（Agnes）

`scripts/agnes_generate.py` 默认：

- 接口：`https://api.agnes-ai.cn/v1/images/generations`
- 模型：`agnes-image-2.5-flash`
- Key：优先读环境变量 **`AGNES_TOKEN`**（可覆盖 `AGNES_API_KEY`）

使用前需自备 Agnes API Key，设为环境变量 `AGNES_TOKEN`，或建 `.env` 文件写 `AGNES_API_KEY=你的key`（`~/.workbuddy/skills/agnes-image-gen/.env`）。

出图尺寸为模型默认 **864×1152（正 3:4，1K 档）**。

## 目录

```
xinyu-manhua-zhiyu/
├─ SKILL.md                    主流程与硬规则（触发词）
├─ checklist.md                验收清单（脚本关卡 + 人工关卡）
├─ README.md                   本说明
├─ templates/
│  ├─ brief-template.md        制作单模板（人看）
│  ├─ sample-brief.json        样例制作单（水獭·把日子过慢一点）
│  ├─ prompt-template.md       单张 3:4 提示词五段模板
│  └─ sample-prompts.md        样例生成的 9 条提示词
├─ scripts/
│  ├─ validate_brief.py        制作单验收关卡
│  ├─ build_prompts.py         制作单 → 9 条提示词
│  └─ agnes_generate.py        调用 Agnes 生图（单格）
│
└─ references/                 画风参考（可选，不随包分发；出图靠提示词五段即可）
```

> 注：画风参考图不随分享包分发。出图完全依赖提示词里的「风格与材质」五段描述；参考图只是作者本人对照画风用。

## 硬规则（不要绕）

- 每张独立 3:4（默认 864×1152），不是九宫格。
- 上半约 40% 文案、下半约 60% 场景；无格线无边框，文字只进上半留白区。
- 27 行逐字白名单；每张只出现本格 3 行（标题 ≤7 字 + 讲解两行各 ≤12 字）；不许串格、多字、漏字。
- 第 5 张最暖最亮，是唯一暖锚点。
- 九张同一只角色、同一装扮，只换动作表情；围巾色重复成节奏线。
- 任何签名 / 水印 / 公众号名 / Logo / 二维码 / 英文 / 页码 → 一律不许。
- 参考图只借画风（水彩质感、墨线手抖、米白纸纹、低饱和淡彩、留白节奏），不复制角色、文案、构图、签名。
- 遮住画面只读 27 行能读出主题与起承转合，才算过关。
