# “AI 味”研究笔记

更新日期：2026-12-08

## 结论先行

“AI 味”不是一种可可靠量化的单一物质，也不是某款模型的固定指纹。它更像一组读者从文本中归纳出的**风格簇**：

- 表达正确但信息密度低；
- 抽象判断多，具体对象、条件、证据少；
- 语气过分均衡、礼貌、完整，缺少取舍；
- 结构高度模板化，段落等长，反复总结；
- 词汇和句式出现跨文本的高频重复；
- 某些体裁突然混入营销腔、励志腔或客服腔；
- 节奏过于均匀，或用碎片句制造廉价强调。

这些线索可以被模型训练和产品对齐放大，但不是“AI 生成”的充分证据。人类写作也会出现同样问题；反过来说，经过编辑的 AI 文本也可能完全没有这些特征。

## 证据分级

- **A 级：同行评议语料研究或系统综述。** 用于支持可重复观察到的语言差异。
- **B 级：预印本、概念论文或单项实验。** 用于提出机制解释，不当作定论。
- **C 级：社区观察、模式目录和编辑经验。** 用于构建诊断清单，不单独证明因果关系。

本技能把 A、B 级用于解释“为什么会形成风格簇”，把 C 级用于“如何识别和修改”。

## 成因模型

### 1. 概率回归：模型倾向生成“适用范围最广”的表达

自回归语言模型根据上下文预测下一个 token。训练目标会奖励在大量语料中常见、可迁移、低风险的续写，因此输出容易向“对很多主题都成立”的表达回归。

这解释了为什么 AI 文本常出现：

- “在当今快速发展的……时代”；
- “不仅提升了效率，也带来了新的机遇与挑战”；
- “具有重要的现实意义和深远影响”；
- “需要从多个维度综合考量”。

这类句子并非语法错误，而是**信息熵低**：删掉后几乎不损失内容。

社区整理的《Signs of AI writing》把这种现象概括为“回归到均值”：具体、罕见、带条件的事实被更常见、更正面、更模糊的描述替代。它是编辑观察，不是严格因果实验，但与模型的目标函数一致。

### 2. 对齐平滑：人类反馈会放大“普遍讨喜”的措辞

RLHF、DPO 等基于人类偏好的训练会改变模型词汇选择。Juzek 等人的实验发现，某些词会被学习人类反馈的过程系统性放大；参与者会稳定偏好包含这些词的文本变体。研究还指出，标注者偏好与最终用户偏好可能并不一致。

这说明“AI 味”不一定来自基础模型的统计分布，也可能来自产品阶段的**风格对齐**：

- 更礼貌、平衡、少冒犯；
- 更愿意给出完整结构；
- 更偏好“积极、建设性、可执行”的措辞；
- 更少使用尖锐判断、地方经验和不规则表达。

当所有场景都被优化成“广泛可接受”，文本就会失去体裁差异和作者棱角。

### 3. 模板惯性：结构先于内容

聊天模型被大量“解释—分点—总结”的示例训练，容易把结构当成思考本身：

- 开头复述问题或预告全文；
- 中间强行三点；
- 每段先判断、再解释、再总结；
- 结尾用“总而言之”重复前文；
- 短文本也加标题、粗体和项目符号。

当结构不是由内容需要产生，而是由“回答模板”产生时，读者会感到每个段落都在占位，而不是在推进。

### 4. 语境缺失：模型用看似合理的套话填补空白

用户提示常常缺少读者、场景、证据、立场和限制。模型不会像人类编辑那样停下来追问每一个事实，而是用统计上合理的表达补洞：

- 没有数据，就写“相关数据显示”；
- 没有案例，就写“某企业”“某平台”；
- 没有因果，就写“这不仅……也……”；
- 没有结论，就写“需要综合考量”。

这会造成两类风险：一是空泛，二是**伪具体**。去 AI 味时，必须把“补具体”与“编具体”区分开。原文没有的证据只能标注待补，不能生成。

### 5. 跨体裁联想：一个词激活了不该出现的语域

LLM 按上下文联想生成。某个词可能强烈关联到另一种文体，从而把文本带偏。例如，技术或法律文本提到“长途列车”，下一段突然出现旅游宣传式的风景描写；通胀新闻提到“番茄”，突然插入美食文案式的感官修饰。

Jill Walker Rettberg 把这类现象称为“genre glitch”（体裁故障）：文本没有事实错误，却突然切换了读者、目的和语域。它是“AI 味”中很容易被忽略的一类，因为问题不在词本身，而在**这个词把文本带到了哪里**。

### 6. 缺少编辑压力：第一稿被当成终稿

人类写作通常经过取舍：删掉不重要的背景，补上读者真正需要的证据，保留作者愿意承担的判断。模型可以在几秒内产出结构完整的长文，因此使用者容易跳过“这篇东西到底要干什么”的编辑阶段。

“AI 味”往往不是生成失败，而是**编辑缺位**：

- 没有明确的读者；
- 没有必须解决的问题；
- 没有需要承担的风险；
- 没有删掉 30% 的压力；
- 没有让作者为某个判断负责。

## 语料研究给出的可观察差异

### 英语语料

Muñoz-Ortiz、Gómez-Rodríguez 和 Vilares 比较了人类英语新闻与六种 LLM 的输出，报告了多项可测量差异：

- 人类文本的句长分布更分散；
- 人类文本词汇更丰富；
- 人类文本的句法成分更短、依存距离更优；
- LLM 输出使用更多数字、符号和助动词，呈现更“客观”的表面；
- 人类文本表现出更强的恐惧、厌恶等负面情绪，LLM 文本相对更少负面情绪、更多愉悦表达；
- LLM 输出使用更多代词。

这些是统计倾向，不是逐句规则。不能因为一篇文章句长均匀、词汇重复，就断定它由 AI 生成。

### 跨模型综述

Terčon 和 Dobrovoljc 系统综述了 AI 生成文本的语言特征，最常被报告的模式包括：

- 更正式、更非个人化；
- 名词、限定词、介词更多，形容词和副词更少；
- 词汇多样性更低，词汇量更小；
- 重复更多；
- 句法可能更复杂，名词化更多。

综述同时指出现有研究高度集中于英语和 GPT 系列，且很多研究没有充分处理提示词敏感性。因此，把这些结论直接套到中文、文学、口语或特定行业文本上，是不严谨的。

### 中文语料

Li 和 Zhang 构建了 46 万余条微博评论数据集，开发了面向中文社交媒体的文体特征集，并用轻量分类器区分 AI 与人类短评论。该研究表明中文短文本也存在可测量的文体差异，并给出了可解释的特征重要性分析。

但这仍不能推出“中文 AI 味 = 某些固定词”。中文的体裁、平台、地域和社群差异很大；同一个表达在公文、社交媒体、小说和广告中的“人味”标准完全不同。因此，本技能把中文模式当作**编辑假设**，而不是检测规则。

### “AI slop”的概念框架

Kommers 等人提出，AI slop 的原型特征包括：

- **superficial competence**：表面看起来合格，细看缺少实质；
- **asymmetric effort**：生成成本远低于认真创作和核验的成本；
- **mass producibility**：可以低成本、大规模复制。

这三点比“某个词很 AI”更接近问题本质：AI 味常常是**低成本高产量**在语言上的痕迹，而不是模型身份证明。

### 论文证据到改写动作

| 论文 | 可操作结论 | 对应改写动作 |
| --- | --- | --- |
| Reinhart et al. (2025), PNAS | 人类与 LLM 在词汇、语法和修辞风格上存在系统性差异；指令微调模型的差异更大 | 不只改词，还要检查修辞结构、段落功能和作者立场 |
| Jiang & Hyland (2024), Applied Linguistics | ChatGPT 议论文的 3 词 bundles 更刚性、公式化；学生写作包含更多 epistemic stance 和 authorial presence | 删除公式化 bundles，补回明确判断和作者位置 |
| Zhang & Crosthwaite (2025), IRAL | ChatGPT-3.5 更偏向正式、复杂、技术主题词汇；人类 L2 写作者更多使用个人／社会语境和语境丰富词汇 | 把术语放回具体语境，不把“高级词”当成人味 |
| González-Arias et al. (2024), Frontiers in Communication | AI 可以加入表面上的主观性标记，但在情境适切性上仍有明显限制 | 加入体裁、读者和语域检查，拒绝跨体裁修辞 |

这些研究支持同一个改写顺序：先处理信息、修辞和立场，再处理词汇与句法。

## 为什么不能依赖 AI 检测器

- 检测器对改写、标点、空格、模型版本和跨语言迁移都敏感；
- 人类判断 AI 文本的能力也有限，专家与非专家差异很大；
- “LLM 生成文本”本身边界模糊：人类编辑、续写、润色和模型辅助会混合在一起；
- 检测器输出更适合作为参考信号，不适合作为处分、指控或质量验收的唯一依据。

因此，本技能不以“通过检测”为目标。可靠目标是：文本更具体、更准确、更有结构必要性、更符合体裁和作者意图。

## 对去 AI 味方法的启示

1. **先修信息，再修风格。** 空泛不能靠换词解决。
2. **先修论证，再修句子。** 没有主张的段落，再自然也只是废话。
3. **先修体裁，再修腔调。** 技术文本不需要励志结尾。
4. **具体性必须来自原文或作者。** 不能为了“像人”而编造。
5. **保留不对称。** 重要的地方多写，不重要的地方少写；不要每段一样重。
6. **允许作者有判断。** 真正的编辑不是把棱角磨平，而是让判断有依据。
7. **不要表演人味。** 随机口语、错别字、短句和 emoji 不是人味，只是另一种模板。

## 来源

1. Muñoz-Ortiz, A., Gómez-Rodríguez, C., & Vilares, D. (2024). *Contrasting Linguistic Patterns in Human and LLM-Generated News Text.* Artificial Intelligence Review. https://doi.org/10.1007/s10462-024-10903-2
2. Terčon, L., & Dobrovoljc, K. (2025). *Linguistic Characteristics of AI-Generated Text: A Survey.* arXiv:2510.05136. https://arxiv.org/abs/2510.05136
3. Juzek, T. S., et al. (2025). *Word Overuse and Alignment in Large Language Models: The Influence of Learning from Human Feedback.* arXiv:2508.01930. https://arxiv.org/abs/2508.01930
4. Kommers, C., et al. (2026). *Why Slop Matters.* ACM AI Letters. https://doi.org/10.1145/3786777
5. Li, Z., & Zhang, Q. (2025). *Linguistic Differences Between AI and Human Comments in Weibo: Detect AI-Generated Text Through Stylometric Features.* CCL 2025. https://doi.org/10.1007/978-981-95-2725-0_3
6. Wikipedia contributors. *Wikipedia:Signs of AI writing.* https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing （社区观察，描述性资料）
7. Rettberg, J. W. (2026). *Genre glitches and unexpected promotional phrases as a sign of AI writing.* https://jilltxt.net/genre-glitches-and-unexpected-promotional-phrases-as-a-sign-of-ai-writing/ （编辑观察）
8. *On the Detectability of LLM-Generated Text: What Exactly Is LLM-Generated Text?* arXiv:2510.20810. https://arxiv.org/abs/2510.20810
9. *Tropes — AI Writing Pattern Directory.* https://tropes.fyi/directory （社区模式目录，仅作诊断线索）
10. Reinhart, A., Markey, B., Laudenbach, M., Pantusen, K., Yurko, R., Weinberg, G., & Brown, D. W. (2025). *Do LLMs write like humans? Variation in grammatical and rhetorical styles.* PNAS. https://doi.org/10.1073/pnas.2422455122
11. Jiang, F. K., & Hyland, K. (2024). *Does ChatGPT Argue Like Students? Bundles in Argumentative Essays.* Applied Linguistics. https://doi.org/10.1093/applin/amae052
12. Zhang, M., & Crosthwaite, P. (2025). *More human than human? Differences in lexis and collocation within academic essays produced by ChatGPT-3.5 and human L2 writers.* IRAL. https://doi.org/10.1515/iral-2024-0196
13. González-Arias, C., Chatzikoumi, E., & López-García, X. (2024). *The anthropomorphic pursuit of AI-generated journalistic texts: limits to expressing subjectivity.* Frontiers in Communication. https://doi.org/10.3389/fcomm.2024.1456509

第三方资料的著作权和许可归原作者所有；本文件只做摘要、归纳和评论，不改变原作品许可。
