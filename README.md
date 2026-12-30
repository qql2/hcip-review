# OSPF 间隔复习卡组（对话式复习 + SM-2 调度）

基于知识库「华为认证培训」中的 OSPF 系列课件与用户笔记《OSPF 新增知识笔记》整理。
目标：通过 HCIP 认证（HCIP-Datacom-Core，H12-821）。

> 备份仓库：`github.com/qql2/hcip-review`（公开，2026-12-27 改）。评分触发自动备份，最多每 1 天推送一次（`sm2.py` 中 `autopush` 间隔 86400 秒）。

## 文件说明

| 文件 | 用途 |
|---|---|
| `cards.json` | 卡片库（8 个牌组（含 BGP），卡片数量见 stats；含 `tier`、`children` 字段） |
| `state.json` | 每张卡的复习状态（SM-2 调度：ease、间隔、下次到期）与作答日志 |
| `sm2.py` | 调度器命令行工具（到期查询 / 评分 / 统计 / 导出） |
| `OSPF_复习卡片.md` | 卡片清单，方便打印或快速浏览 |
| `README.md` | 本说明 |
| `MEMORY.md` | 仓库记忆：讲解视角、回复节奏等长期偏好（跨会话生效） |

> 浏览器复习器相关文件（player.html / build_player.py / ospf_review.html）已按用户要求删除，现在只用对话式复习。

## 一、命令行调度（对话式复习的后台）

```bash
python3 pull_once.py                # 节流拉取远端（距上次超过 30 分钟才联网）
python3 pull_once.py 86400          # 自定义间隔（秒），如 1 天
python3 sm2.py due                   # 列出全部到期卡片（默认不限量，自动节流拉取）
python3 sm2.py due --limit 20        # 只想少来点：自己限量
python3 sm2.py due --new 15          # 只想限「真新内容卡」，拆分细卡不限
python3 sm2.py show B03              # 看某张卡答案
python3 sm2.py grade B03 good        # 评分：again / hard / good / easy
python3 sm2.py stats                 # 统计与到期预测
python3 sm2.py export-md             # 重新导出 Markdown 清单
```

对话式流程：出题（一次只出一题）→ 用户作答 → 判分（again/hard/good/easy）→ 更新 `state.json` → 出下一题。

### AI 对话式复习：按沟通需要自由抽卡

`due` 不再内置「每天 10 张新卡 / 30 张拆分卡」的调度上限，出多少、出哪类，由用户和 AI 沟通后由 AI 自己跑命令决定。可用过滤参数（`--json` 可拿结构化结果）：

| 参数 | 作用 |
|---|---|
| `--state` | 状态过滤，逗号分隔：`new,learning,relearning,review` |
| `--deck` | 牌组名包含匹配，如 `05 OSPFv3`、`BGP`、`07 细颗粒` |
| `--tier` | `core` / `aux` |
| `--tag` | 标签包含匹配 |
| `--kind` | 类型，逗号分隔：`content`（普通内容卡）/`split`（细颗粒拆分卡）/`parent`（综合卡）/`multi`（一题多问卡）/`all` |
| `--include-waiting` | 强制抽出细卡未过关的综合卡（与 `--kind parent` 等效） |
| `--allow-multi` | 抽出默认跳过的一题多问卡 |
| `--limit` / `--new` / `--new-split` | 按需限量，`0` 均为不限（默认） |

常用组合示例：

```bash
python3 sm2.py due --state learning --limit 5          # 只把学习中的卡回看 5 张
python3 sm2.py due --deck "05 OSPFv3" --limit 10       # 专攻 OSPFv3
python3 sm2.py due --state new --kind content --limit 15 # 只推 15 张没讲过的新内容
python3 sm2.py due --kind split --limit 30              # 只刷细颗粒拆分卡
python3 sm2.py due --kind parent --json                 # 考前整段复述抽查（综合卡）
python3 sm2.py due --tier aux --allow-multi --limit 10  # 了解类 / 多问卡专项
```

即：用户说「今天多来点 / 只看某牌组 / 只回看没掌握的」，AI 跑对应的 `due` 参数组合取题，再按一次一题的节奏出题判分。

## 二、间隔规则（简化 SM-2）

> 讲解/解释类回答遵循 `personal-explainer` Skill（见 /sandbox/workspace/skills/personal-explainer/SKILL.md）。
> 陌生知识点一律从**发明者/设计者角度**切入（设计难题 → 解法 → 代价边界 → 一句话收口），详见 `MEMORY.md`。

| 评分 | 新卡 | 复习中 |
|---|---|---|
| 忘记 | 10 分钟后再学 | 进入重学，ease −0.2，10 分钟后再看 |
| 困难 | 10 分钟后再学，ease −0.15 | 间隔 ×1.2，ease −0.15 |
| 记得 | 1 天后复习 | 间隔 ×ease（ease 初始 2.5） |
| 简单 | 4 天后复习，ease +0.15 | 间隔 ×ease×1.3，ease +0.15 |

> 说明：卡片内容均取自华为课件与用户笔记中的考点，课件未展开的细节已按课件表述保留，未额外发挥。

## 三、细颗粒卡与综合卡（去冗余规则）

- 原则：**一张卡只考一个点、只问一个问题**，细颗粒卡（`07 细颗粒·易错点`）是复习主力。
- `due` 默认跳过「一题多问」的卡（题干含多个问号或「分别 / 各自」），考纲内多问卡已全部拆成单问细卡；剩余 20 张多问卡均为 `aux`（了解类），不主动出。需要时可用 `--allow-multi` 或 `--kind multi` 抽出。
- 从某张大卡拆出细卡后，大卡自动转成「**综合卡**」（`children` 字段记录它的细卡）：只有当它的**全部细卡都进入「复习中」状态**（已过关）后，综合卡才会被抽出；否则即使到期也先跳过。这样同一考点不会同一天被大卡、细卡重复考。需要强制抽查可用 `--kind parent` 或 `--include-waiting`。
- 综合卡用来做「整段复述」的考前抽查；细卡用来做精准查漏补缺。
- 想彻底关掉某张综合卡：直接把该卡 state 改成 `suspended`（当前未开放命令，需要时改 state.json）。

## 四、考纲分层（面向 HCIP / H12-821）

- `cards.json` 每张卡有 `tier` 字段：`core`（考纲内必考，重点讲、重点考）、`aux`（了解即可，一句带过、少出卡）。
- 当前：core 444 张，aux 32 张（虚链路、认证、BFD、FRR、GR/NSR、智能定时器、LSA 头字段、静默接口、LSA 过滤、LSDB 溢出、Options/MTU 细节等）。
- 新卡出题排序：复习到期卡优先 → 新卡里 core 在前 → aux 在后。
