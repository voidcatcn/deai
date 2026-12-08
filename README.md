# deai

一个研究驱动的中文 / 英文“去 AI 味”编辑技能。

它不靠同义词替换，也不承诺绕过 AI 检测器。它先判断文本空泛、模板化、机械节奏和体裁失真的根因，再用最小必要改动恢复具体性、论证和作者声音。

## 适用场景

- 草稿像“通用助手”写的：正确、完整，但没有明确对象和判断。
- 全文都是“在当今时代”“不仅……也……”“总而言之”等套话。
- 技术、法律或说明文本突然出现营销腔、励志腔。
- 每段等长、强行三点、连续对仗、结尾升华。
- 英文学术或商业写作里堆满 `delve`、`intricate`、`pivotal` 一类词。

## 不适用场景

- 规避 AI 检测、冒充作者或学术诚信审查。
- 伪造数据、案例、引语、个人经历或来源。
- 把清楚的专业文本改成随意的口语。

## 安装

把仓库放入 Codex 技能目录：

```powershell
git clone https://github.com/voidcatcn/deai.git "$HOME/.codex/skills/deai"
```

如果目录已存在，更新后重启 Codex，使技能重新加载。

## 使用

```text
Use $deai to revise this draft. Keep the facts and structure, but remove the generic claims and make it sound like a specific person wrote it.
```

中文示例：

```text
用 $deai 改写这篇草稿。保留原意和引用，删掉套话，把空泛判断落到具体对象和条件上。不要编造数据。
```

默认输出改写稿、简短改动说明和需要作者补充的事实。要求“只给正文”时只输出正文。

## 技能结构

```text
deai/
├── SKILL.md                 # 技能入口与工作流
├── agents/openai.yaml       # UI 元数据
├── references/
│   ├── research.md          # “AI 味”成因与证据边界
│   └── playbook.md          # 模式目录、诊断表和改写示例
├── LICENSE                  # CC BY-NC 4.0 官方许可全文
├── NOTICE                   # 版权与许可说明
└── README.md
```

## 研究结论摘要

“AI 味”不是单一模型指纹，而是多种机制叠加出的风格簇：

- 自回归模型倾向生成适用范围最广的高概率表达。
- RLHF / DPO 等人类反馈训练会放大某些“普遍讨喜”的词汇和语气。
- 模板化问答数据让“解释—分点—总结”的结构溢出到所有体裁。
- 提示缺少读者、证据和立场时，模型用套话填补空白。
- 词汇关联可能激活错误语域，造成体裁漂移。
- 第一稿缺少人类编辑的删除、取舍和责任承担。

可观察的统计倾向包括：更正式和非个人化、词汇多样性较低、重复更多、句长更均匀。现有研究高度集中于英语和 GPT 系列，中文证据仍有限，因此技能中的中文模式是可验证的编辑假设，不是检测规则。

详见 [`references/research.md`](references/research.md)。

## 许可

本项目采用 [Creative Commons Attribution-NonCommercial 4.0 International](https://creativecommons.org/licenses/by-nc/4.0/) 许可。

你可以复制、分发、改编本技能，但必须署名、注明修改，且不得主要用于商业目的。完整条款见 [`LICENSE`](LICENSE)。

第三方研究、文章和模式目录的著作权归原作者所有；本仓库只做摘要、归纳和评论。
