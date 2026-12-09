# deai

`deai` 是一个 Codex 技能，用来改写“句子没错，但读起来像通用助手写的”中文或英文。

它先看文本有没有具体对象、证据、判断和体裁，再动句子。默认做最小改写；原文已经清楚、具体、有作者声音时，不会为了“去 AI 味”把它改坏。

适用于产品文案、技术文档、观点文、学术草稿和社交平台短文。

## 快速示例

原文：

> 把 Every ToDo 调成适合你的节奏。

改写：

> Every ToDo，先做什么、后做什么，你定。

这里处理的是“调成……节奏”的直译和万能卖点，把抽象名词换成了 ToDo 能落地的任务顺序。

## 它会处理哪些问题

- **空泛**：任何产品都能套用的“提升体验”“创造价值”“产生深远影响”。
- **翻译腔**：名词化、长定语、“对……进行……”“在……层面具有……意义”。
- **模板结构**：开头预告、强行三点、连续对仗、每段重复总结。
- **体裁漂移**：技术文突然营销，法律文突然抒情，说明文突然励志。
- **伪权威**：没有出处的“研究表明”“数据显示”“业内普遍认为”。
- **机械节奏**：句长和段落重量过于均匀，或用连续碎片句制造强调。

## 不做什么

- 不规避 AI 检测、不冒充作者、不绕过学术诚信审查。
- 不编造数据、案例、引语、个人经历或来源。
- 不靠错别字、病句、随机口语和表情符号伪造“人味”。
- 不把清楚的专业文本强行改成随意的口语。

## 安装

### 推荐：skills CLI

适用于 Codex、CodeBuddy、Claude Code、Cursor 等支持 Agent Skills 的代理。

全局安装到 Codex：

```powershell
npx skills add voidcatcn/deai --skill deai -g -a codex --copy -y
```

更新：

```powershell
npx skills update -g
```

项目级安装会写入 `.agents/skills/deai` 和 `skills-lock.json`，适合随仓库提交：

```powershell
npx skills add voidcatcn/deai --skill deai -a codex -y
```

### CodeBuddy

CodeBuddy 也通过 `skills` CLI 安装：

```powershell
npx skills add voidcatcn/deai --skill deai -g -a codebuddy --copy -y
```

`skill` npm 包要求仓库内存在 `skills/deai/` 目录；当前仓库是根目录技能，直接使用该包会找不到路径，因此以 `skills` CLI 为准。

### Codex 内置安装器

在 Codex 中直接运行：

```text
$skill-installer install the skill from voidcatcn/deai at path . as deai
```

它会安装到 `$CODEX_HOME/skills/deai`。如果目标已存在，先移除旧目录，或改用 `skills` CLI 更新。

### 手动安装

```powershell
git clone https://github.com/voidcatcn/deai.git "$HOME/.agents/skills/deai"
```

更新：

```powershell
git -C "$HOME/.agents/skills/deai" pull
```

重启 Codex；如果仍未出现，再检查 `~/.agents/skills` 路径和 `SKILL.md` 是否存在。

## 使用

英文提示：

```text
Use $deai to revise this draft. Keep the facts and structure, but remove the generic claims and make it sound like a specific person wrote it.
```

中文提示：

```text
用 $deai 改写这篇草稿。保留原意和引用，删掉套话，把空泛判断落到具体对象和条件上。不要编造数据。
```

默认输出：

1. 可直接使用的改写稿。
2. 最重要的 3–6 处改动及原因。
3. 需要作者补充的事实或来源；没有则省略。

要求“只给正文”时，只输出正文。

## 命令模式

审计一篇草稿：

```powershell
python scripts/deai_audit.py draft.md
```

输出 13 步改写命令：

```powershell
python scripts/deai_audit.py --protocol
```

审计输出只提供风格信号和下一步命令，不是 AI 检测结论。

## 研究依据

研究笔记见 [`references/research.md`](references/research.md)。核心结论是：“AI 味”通常由高概率表达、人类反馈对齐、模板惯性、语境缺失、跨体裁联想和编辑缺位叠加形成。

现有语料研究高度集中在英语和 GPT 系列。中文模式只作为编辑假设使用，不能拿来判定作者身份，也不能替代具体语境判断。

## 技能结构

```text
deai/
├── SKILL.md                 # 技能入口与工作流
├── agents/openai.yaml       # UI 元数据
├── scripts/
│   └── deai_audit.py        # 风格信号审计与命令协议
├── references/
│   ├── research.md          # 论文证据与成因边界
│   ├── paper-protocol.md    # 13 步改写命令
│   └── playbook.md          # 模式目录、诊断表和改写示例
├── LICENSE                  # CC BY-NC 4.0 官方许可全文
├── NOTICE                   # 版权与许可说明
└── README.md
```

## 许可

本项目采用 [Creative Commons Attribution-NonCommercial 4.0 International](https://creativecommons.org/licenses/by-nc/4.0/) 许可。你可以复制、分发、改编本技能，但必须署名、注明修改，且不得主要用于商业目的。

完整条款见 [`LICENSE`](LICENSE)。第三方研究、文章和模式目录的著作权归原作者所有；本仓库只做摘要、归纳和评论。

当前版本：`1.1.0`
