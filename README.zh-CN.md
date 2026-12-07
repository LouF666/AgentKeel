<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/banner-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="./assets/banner-light.svg">
    <img alt="AgentKeel" src="./assets/banner-light.svg" width="760">
  </picture>
</p>

<p align="center">
  <a href="./README.md">English</a>
  &nbsp;·&nbsp;
  <strong>简体中文</strong>
  &nbsp;·&nbsp;
  <a href="./提示词速查-一页通.md">一页速查表</a>
  &nbsp;·&nbsp;
  <a href="./纯净版通用模板/">通用模板</a>
  &nbsp;·&nbsp;
  <a href="./纯净版通用模板/07-技术沉淀/脚本/体检.py">体检脚本</a>
</p>

<p align="center">
  <a href="./LICENSE"><img src="https://img.shields.io/badge/license-MIT-8b949e?style=flat-square&labelColor=161b22" alt="MIT License"></a>
  <img src="https://img.shields.io/badge/支持工具-Claude%20Code%20%7C%20Codex%20%7C%20Antigravity-2563eb?style=flat-square&labelColor=161b22" alt="支持工具">
  <img src="https://img.shields.io/badge/口令协议-42%20条四字口令-0ea5e9?style=flat-square&labelColor=161b22" alt="42条口令">
  <img src="https://img.shields.io/badge/自动体检-Python%20标准库-10b981?style=flat-square&labelColor=161b22" alt="Python标准库">
</p>

<br/>

<h3 align="center">换 Claude Code、Codex 或 Antigravity 任意工具，项目龙骨不动。</h3>
<p align="center">
  一套面向强模型的跨工具通用项目骨架、42 条四字压缩口令协议、三端共用记忆与无外部依赖体检脚本，用来解决长会话漂移、跨工具重复配规矩与文档失真问题。
</p>

<br/>

---

## 为什么做 AgentKeel？

带 AI 长期做一个真实项目，通常会撞上四类高频问题：

- **入口分裂**：Claude Code 认 `CLAUDE.md`，Codex / Cursor 认 `AGENTS.md`，Antigravity / Gemini CLI 认 `GEMINI.md`。把规矩抄三份，改两次就对不上了。
- **角色串线**：主会话派出去干具体活的子代理读到主理人手册，容易越界改契约或抢主线任务。
- **提示词绑手脚**：给强模型塞大段死步骤会压低判断上限，真正有效的是锚定目标、视角与可证伪标准。
- **纯文字守不住底线**：上下文一压缩、文件一多，只写在 Markdown 里的规矩很容易悄悄改丢，必须交给机器查。

**AgentKeel** 用“三端薄路由 + 单一权威正文 + 四字压缩口令 + 机械体检脚本”把这四件事一次对齐。

---

## 架构总览

```mermaid
flowchart LR
    subgraph Entries["三端超薄入口（各约 10 行）"]
        C["CLAUDE.md（Claude Code）"]
        A["AGENTS.md（Codex / Cursor）"]
        G["GEMINI.md（Antigravity / Gemini）"]
    end

    R{"先判本次角色"}

    C --> R
    A --> R
    G --> R

    R -->|"用户直接对话（主理人）"| B["大脑须知.md（主理人唯一正文）"]
    R -->|"接任务单 / 子代理（执行者）"| E["执行规矩.md（执行者唯一正文）"]

    B --> K["知识树.md（总入口 + 项目卡四开关）"]
    B --> M["08-记忆/MEMORY.md（三端唯一记忆）"]
    B --> P["口令协议.md（42 条四字口令）"]
    E --> K

    V["07-技术沉淀/脚本/体检.py（自动体检）"] -. "核查路径、挂树、台账、口令与 Git" .-> K
    V -.-> M
    V -.-> P
```

### 核心设计

| 模块 | 解决什么问题 | 对应文件 |
|---|---|---|
| **单一事实源 + 三端薄路由** | 主理人看 `大脑须知.md`，执行者看 `执行规矩.md`。三份入口只判角色与指路，改规矩永远只改一处。 | [`CLAUDE.md`](纯净版通用模板/CLAUDE.md) · [`AGENTS.md`](纯净版通用模板/AGENTS.md) · [`GEMINI.md`](纯净版通用模板/GEMINI.md) |
| **42 条四字压缩口令** | 发 `反向采访`、`先定结构`、`单点攻坚`、`对抗挑刺`、`狂想破局`、`文档消融` 等四字口令，只锚定目标与验收标准，不绑死强模型发挥，支持多口令连发。 | [`提示词速查-一页通.md`](提示词速查-一页通.md) · [`口令协议.md`](纯净版通用模板/口令协议.md) |
| **三端共用唯一记忆** | 全项目只留一份 `08-记忆/MEMORY.md`。Claude 通过 `.claude/settings.local.json` 的 `autoMemoryDirectory` 直接读写这里，Codex 与 AGY 原地读取，避免两份记忆漂移。 | [`08-记忆/MEMORY.md`](纯净版通用模板/08-记忆/MEMORY.md) |
| **机器守底线** | 225 行无外部依赖 Python 脚本，自动查 7 项硬指标（链接存在性、01～08 孤儿文件、规矩台账落点与关键词、口令一致性、总账行数、`.env` 安全与记忆指向）并统计剩余占位符。 | [`07-技术沉淀/脚本/体检.py`](纯净版通用模板/07-技术沉淀/脚本/体检.py) |
| **项目卡四个开关** | 在 `知识树.md` 顶部声明「代码 / 线上环境 / 帮手 / git」四项开关。非代码项目（文稿、设计、调研）与单窗口项目自动剪枝，用不上的条款自动失效。 | [`知识树.md`](纯净版通用模板/知识树.md) |

---

## 跨工具接法

| 工具 / 场景 | 自动读取入口 | 复制到新项目后的接法 |
|---|---|---|
| **Claude Code** | `CLAUDE.md` → `大脑须知.md` + `08-记忆/MEMORY.md` | 复制模板进新项目根后发 `搭好骨架`，配置本地 `.claude/settings.local.json` 的 `autoMemoryDirectory` 指向本项目 `08-记忆/`，全项目只留一份记忆 |
| **Codex** | `AGENTS.md` → 按角色路由 `大脑须知.md` 或 `执行规矩.md` | 从项目根打开即自动生效，直接读取项目内 `08-记忆/MEMORY.md` |
| **Antigravity / Gemini CLI** | `GEMINI.md` → `大脑须知.md` + `08-记忆/MEMORY.md` | 从项目根打开即自动生效，可配合原生子代理分工 |
| **主理人 + 并发帮手** | 主理人读 `大脑须知.md`，执行者读 `执行规矩.md` | 底层调度工具完全解耦，可对接任务板、外部派单器或各客户端原生子代理 |

---

## 快速上手

### 1. 开新项目

```bash
# 拉取仓库
git clone https://github.com/LouF666/AgentKeel.git

# 将整个模板（含隐藏文件 .gitignore / .env.example / .worktrees）复制到新项目根目录
cp -a AgentKeel/纯净版通用模板/. /path/to/your-project/
```

用 Claude Code、Codex 或 Antigravity 打开新项目根目录，发一句：

```text
搭好骨架
```

模型会按 [`口令协议.md`](纯净版通用模板/口令协议.md) 的六步自动填写 [`知识树.md`](纯净版通用模板/知识树.md) 顶部项目卡，按四个开关删掉本项目用不上的枝和条款，填入已确认背景，接好记忆路径，最后跑通体检脚本。

### 2. 老项目接入

不要直接整包覆盖（避免盖掉原有的入口文件与 `.gitignore`）。把模板路径告诉模型再发 `搭好骨架`：它会把模板忽略项追加进原有 `.gitignore`，将老入口里的项目规矩迁入 `现行标准.md` 并将原文件归档进 `09-归档/`，源码原地不动。

### 3. 母本升级

[`知识树.md`](纯净版通用模板/知识树.md) 明确划清了“通用文件”与“项目文件”。以后升级新版模板时，只需覆盖标明“通用”的文件，项目自己维护的标准、总账、沉淀与专属记忆卡保持不动，覆盖后跑一遍体检：

```bash
python3 07-技术沉淀/脚本/体检.py
```

实跑输出示例：

```text
体检：/path/to/your-project
· 规矩台账：核了 5 条，还有 0 行是没填的示例
· 口令：42 条
· 还没填的占位 0 处
✓ 过了
```

> [!TIP]
> **不写代码的项目同样适用。** 在项目卡把“代码”和“线上环境”写成“没有”，相关目录和条款自动不适用，交付验收直接走 [`上线验收清单.md`](纯净版通用模板/05-交付与产物/上线验收清单.md) 第一节。

---

## 精选四字口令速览

全套共 **42 条四字口令**，按项目 7 个阶段组织，完整表见 [`提示词速查-一页通.md`](提示词速查-一页通.md)，支持多条连发按顺序执行。

<details>
<summary><strong>点击展开 7 个阶段代表性口令</strong></summary>

| 阶段 | 口令 | 一句话意图 |
|---|---|---|
| **从 0 开始** | `反向采访` | 别急着做，一次问一个最关键问题，过完边界案例再开工 |
| | `专家命名` | 词穷时给出真实行业术语、盲点与重写后的精确需求 |
| | `搭好骨架` | 落项目骨架、填项目卡四开关、剪枝、接记忆、跑通体检 |
| **开工与续接** | `读树摸底` | 先读知识树与模块依赖建全局认知，暂不改代码 |
| | `了解现状` | 从真实运行态、代码基线、总账和在跑任务还原此刻现状 |
| | `追溯动机` | 查提交与讨论历史，说清当初为何这么设计，不凭印象猜 |
| **设计与排期** | `先定结构` | 写逻辑前对比至少两套数据形状与归属边界，定死再动手 |
| | `原型试水` | 开放分叉别嘴争，隔离快做两三个抛弃式原型实测裁决 |
| | `狂想破局` | 按快百倍、删半代码不破行为、历史 Bug 全变属性测试重审系统 |
| **开发与重构** | `单点攻坚` | 一次打穿一个点：立标准 → 穷举情形 → 基线 → 源头修 → 整卷回量 |
| | `蜂群扫荡` | 按无冲突切面拆单并行跑，工作树隔离，汇总一张总表 |
| | `架构防呆` | 挖历史高频坑，按架构 → 类型 → 检查 → 测试倒金字塔根治 |
| **排错与验收** | `复现追因` | 先疑状态再疑代码，真实复现二分寻根因，贴修前修后原始输出 |
| | `对抗挑刺` | 独立红队全力击破改动，只留实跑证伪的真缺陷 |
| | `形式证伪` | 对并发、状态机或不变量建模型穷举，反例在实码回放 |
| **上线与沉淀** | `实物放行` | 按真用户路径走通全流程，核实际请求与实物产物再放行 |
| | `文档消融` | 审计全部说明文字，能转代码检查的全转并删文，其余盲测剪枝 |
| **沟通与纠偏** | `决策速报` | 只报上次以来的实质变化，和必须拍板的事项 |
| | `清除套话` | 删寒暄与空洞修饰，只留具体机制、事实和实测数字 |

</details>

---

## 目录结构一览

```text
AgentKeel/
├── README.md                               # 英文主文档
├── README.zh-CN.md                         # 简体中文文档
├── LICENSE                                 # MIT 开源协议
├── 提示词速查-一页通.md                      # 42 条四字口令人眼速查表
├── assets/                                 # 浅深双主题 SVG 头部横幅
└── 纯净版通用模板/                           # 开箱即用通用项目模板
    ├── CLAUDE.md                           # Claude Code 薄路由入口
    ├── AGENTS.md                           # Codex / Cursor / 执行代理薄路由入口
    ├── GEMINI.md                           # Antigravity / Gemini CLI 薄路由入口
    ├── 大脑须知.md                          # 主理人唯一权威正文
    ├── 执行规矩.md                          # 执行者唯一权威正文
    ├── 口令协议.md                          # 42 条四字口令抽象协议
    ├── 提示词速查-一页通.md                  # 项目内速查表镜像
    ├── 知识树.md                            # 总入口 + 项目卡（四个开关）
    ├── 现行标准.md                          # 已定口径与验收标准
    ├── 规矩台账.md                          # 配合脚本防改丢的硬规矩台账
    ├── 任务总账.md                          # 一页纸动态现状与交接面板
    ├── .gitignore / .env.example / .worktrees/
    ├── 01-需求与方案/                       # 需求池、架构方案与界面设计
    ├── 02-参考源码/                         # 只读生产基线与外部参考源码
    ├── 03-参考资料与素材/                   # 只读规范文档与原始素材
    ├── 04-源码/                             # 主干工作区
    ├── 05-交付与产物/                       # 上线验收清单、正式交付与实测证据
    ├── 06-派单与巡检/                       # 任务单模板、板子回报与巡检账本
    ├── 07-技术沉淀/                         # 体检脚本、验证探针、案例库与环境现状
    ├── 08-记忆/                             # 三端共用唯一记忆目录 + 5 张底座偏好卡
    └── 09-归档/                             # 历史归档（只查背景，不当现行依据）
```

---

## 致谢与参考来源

本项目的部分工程原则、文档消融思路与工作流灵感参考了 Lauren Tan（[@poteto](https://github.com/poteto)）的公开分享与开源仓库，特此致谢：

- [cursor/plugins (`pstack`)](https://github.com/cursor/plugins/tree/main/pstack)
- [poteto/brainmaxxing](https://github.com/poteto/brainmaxxing)
- [poteto/how](https://github.com/poteto/how)
- [poteto/noodle](https://github.com/poteto/noodle)
- [poteto/verification-skill-example](https://github.com/poteto/verification-skill-example)

本项目按上述思路结合多端实战工作流重新抽象整理为中文通用骨架与口令协议，不搬运上游原文全集。如需阅读上游原文，请直接访问上方原仓库。

---

## 开源协议

采用 [MIT License](LICENSE) 开源，可自由复制、修改并用于个人或商业项目。
