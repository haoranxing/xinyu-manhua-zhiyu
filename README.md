# xinyu-manhua-zhiyu · 新域治愈漫画技能

输入一句主题，生成 **9 张独立 3:4 竖版手绘水彩治愈漫画**（不是九宫格大图，每张单独发图文帖）。
九格一个主题、起承转合、中心格最暖；角色可换（水獭 / 橘猫 / 小兔子等），九张同一只不漂移；文案白名单 27 行；**绝对无水印**。

## 安装

解压后把整个 `xinyu-manhua-zhiyu/` 文件夹放到：

- 个人级（所有项目可用）：`C:\Users\<你>\.workbuddy\skills\xinyu-manhua-zhiyu\`
- 或项目级（仅当前工作区）：`<工作区>\.workbuddy\skills\xinyu-manhua-zhiyu\`

放好后，在对话里说「**治愈漫画** / **九张治愈漫画** / **小水獭漫画** / **橘猫漫画**」等即可触发。

### 非 WorkBuddy 平台怎么用

本技能的核心是「SKILL.md + 模板 + 纯 Python 脚本」，**不依赖 WorkBuddy 专有能力**，其他 AI 工具也能用：

| 平台 | 做法 |
|---|---|
| **Claude Code / Claude 桌面** | 解压到 `~/.claude/skills/xinyu-manhua-zhiyu/`（格式与 WorkBuddy 基本一致，多数情况可直接识别触发） |
| **Cursor / VS Code Copilot 等 IDE** | 无自动触发机制：把 `SKILL.md` 作为规则/上下文文件，或在项目里放 `AGENTS.md` 指向它，对话时手动要求「按 xinyu-manhua-zhiyu 流程做」 |
| **网页版 AI 对话（ChatGPT 等）** | 把 `SKILL.md` + 对应模板（制作单模板/提示词模板）粘进对话当指令，手动走两阶段流程 |

通用前置条件（任选一个平台都要满足）：
1. 自己准备 **Agnes API Key**，设为环境变量 `AGNES_TOKEN`（脚本调 `api.agnes-ai.cn` / `agnes-image-2.5-flash`，Key 不在包里）。
2. 生成图片的机器要能访问 `api.agnes-ai.cn`。
3. `validate_brief.py` / `build_prompts.py` 是纯 Python 脚本，任何平台、任何系统都能跑（只需 Python 3）。

> 说明：自动触发只在支持 Skill 目录的平台（WorkBuddy、Claude 等）生效；其他平台需手动启动，但流程、模板、验收关卡完全一样。

## 示例（橘猫 · 学小猫过周末）

一套完整产出：9 张独立 3:4 图，同一只橘猫、同一条芥末黄围巾，中心格最暖。图在 `examples/橘猫-学小猫过周末/`。
逐张路径与逐字文案见 [EXAMPLES.md](EXAMPLES.md)。

| 格 | 图 | 格 | 图 |
|---|---|---|---|
| 1 睡到自然醒 | ![](examples/橘猫-学小猫过周末/01-睡到自然醒.png) | 6 发一会儿呆 | ![](examples/橘猫-学小猫过周末/06-发一会儿呆.png) |
| 2 晒太阳 | ![](examples/橘猫-学小猫过周末/02-晒太阳.png) | 7 慢慢梳毛 | ![](examples/橘猫-学小猫过周末/07-慢慢梳毛.png) |
| 3 吃小鱼干 | ![](examples/橘猫-学小猫过周末/03-吃小鱼干.png) | 8 看一会儿窗 | ![](examples/橘猫-学小猫过周末/08-看一会儿窗.png) |
| 4 追一会儿光斑 | ![](examples/橘猫-学小猫过周末/04-追一会儿光斑.png) | 9 明天再出发 | ![](examples/橘猫-学小猫过周末/09-明天再出发.png) |
| **5 窝成一团（中心锚点）** | ![](examples/橘猫-学小猫过周末/05-窝成一团.png) | | |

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
