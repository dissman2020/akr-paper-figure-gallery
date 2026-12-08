# AKR 顶会论文画廊 · 三维科研品味（Taste）全量量化评估报告

> **评估时间**：2026-12-08 12:55 ｜ **评估范围**：画廊全部 `174` 篇论文（100% 结合中英文摘要、图注与 216-DPI 真实主架构图逐篇审阅）
> **跨批校准一致性**：12 个轮转分层同分布批次均值全部收敛于 `9.33–10.53`（总均值 **`9.84/15`**，SD = `2.90`）。

## 一、量化评估量表（3 检视角度 × 1–5 分制 = 15 分）

| 维度 | 核心检视问题 | 5 分（典范） | 3 分（顶会基准线） | 1–2 分（避坑警示） |
| :--- | :--- | :--- | :--- | :--- |
| **动机检视 M** | 打破了什么默认假设，还是在旧框架内卷？ | 质疑人为研究框架或盲区，重构问题定义 | 针对已知痛点在既有框架内扎实优化 | 跟风嫁接热门技术、为做而做或概念拼贴 |
| **逻辑检视 L** | 拿掉术语能否用朴素生活类比讲透？ | 迁移现实/跨学科高置信机制，直觉必然 | 逻辑成立但依赖训练技巧、启发式阈值或复杂公式 | 术语包装重、生造多步规则、去名词后因果牵强 |
| **审美检视 A** | 去掉主图任一模块，因果链是否立刻断掉？ | 一图看懂核心逻辑，零冗余模块、构图克制 | 标准顶会流程/管线图，偏密或含非核心辅助框 | 堆砌松散模块、卡通/文字墙噪点重或图内拼写错误 |

**分级标准**：**🏆 S 级典范（14–15 分）**：`21` 篇（12.1%）｜ **✨ A 级佳作（12–13 分）**：`35` 篇（20.1%）｜ **📘 B 级扎实（9–11 分）**：`56` 篇（32.2%）｜ **⚠️ C 级警示（≤8 分）**：`62` 篇（35.6%）。

## 二、核心量化发现

- **全库三维画像**：动机均值 `3.30`、逻辑均值 `3.39`、审美均值 **`3.16`**（**主图审美是三项中最容易翻车的短板**，得分 ≤2 分高达 61 篇，占 35.1%）。
- **三维强正相关**：动机与逻辑 Spearman $\rho = 0.826$，逻辑与审美 $\rho = 0.769$，动机与审美 $\rho = 0.720$——真正想清楚第一性问题的工作，架构图往往也极简克制；思路没想透时，才最容易靠堆模块和填文字墙掩盖。
- **年份“内卷通胀”趋势明显**：年份与品味总分呈负相关（$\rho = -0.292$），2024 经典均值 `12.31`（S 级 37.5%） vs 2026 新文均值 `9.34`（C 级高达 41.6%）；同时高引用量与品味总分显著正相关（$\rho = 0.269$）。
- **体裁与赛道分化**：`实证诊断`类均值高达 **`12.50`**（S 级 43.8%），`认识边界与验证抗噪`（10.66）与`跨面与多源路由`（10.18）品味最高；而`多智能体与工具编排`（8.07，C 级 57.1%）与`基准评测`（8.89，C 级 55.6%）是模块堆砌重灾区。
- **既有 18 篇“重点借鉴”体检**：均值 `10.17`（略高于其余 156 篇的 `9.80`），其中 6 篇达 S/A 级真标杆，但也筛出 **5 篇 C 级避坑样本**（`#107 When to Trust 5分`、`#149 Cognition on Graph 6分`、`#048 CORAL 7分` 等）；同时在非重点库中发掘出 **18 篇 S 级宝藏工作**。

## 三、分组统计对比

### 3.1 按顶会 / 来源
| 顶会 / 来源 | 篇数 | 总分均值 (/15) | 动机 M | 逻辑 L | 审美 A | S 级占比 | C 级占比 |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| COLM | 3 | **13.00** | 4.67 | 4.67 | 3.67 | 33.3% | 0.0% |
| ICLR | 30 | **11.37** | 3.83 | 3.90 | 3.63 | 20.0% | 16.7% |
| ICML | 11 | **10.73** | 3.73 | 3.64 | 3.36 | 27.3% | 27.3% |
| NeurIPS | 16 | **10.25** | 3.31 | 3.38 | 3.56 | 12.5% | 31.2% |
| arXiv 前沿 | 16 | **10.12** | 3.25 | 3.56 | 3.31 | 12.5% | 25.0% |
| EMNLP | 28 | **9.89** | 3.36 | 3.43 | 3.11 | 14.3% | 35.7% |
| AAAI | 2 | **9.50** | 3.50 | 3.50 | 2.50 | 0.0% | 50.0% |
| ACL | 43 | **9.02** | 2.95 | 3.12 | 2.95 | 7.0% | 46.5% |
| SIGIR | 8 | **8.50** | 3.00 | 2.88 | 2.62 | 0.0% | 50.0% |
| WWW | 9 | **8.44** | 3.00 | 2.89 | 2.56 | 0.0% | 55.6% |
| CIKM/WSDM/TACL | 1 | **8.00** | 3.00 | 3.00 | 2.00 | 0.0% | 100.0% |
| NAACL | 3 | **7.67** | 2.33 | 2.67 | 2.67 | 0.0% | 33.3% |
| KDD | 4 | **7.25** | 2.50 | 2.50 | 2.25 | 0.0% | 75.0% |

### 3.2 按年份
| 年份 | 篇数 | 总分均值 (/15) | 动机 M | 逻辑 L | 审美 A | S 级占比 | C 级占比 |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| 2024 | 16 | **12.31** | 3.94 | 4.19 | 4.19 | 37.5% | 18.8% |
| 2023 | 8 | **11.38** | 3.88 | 3.88 | 3.62 | 25.0% | 25.0% |
| 2025 | 25 | **10.28** | 3.44 | 3.64 | 3.20 | 16.0% | 20.0% |
| 2026 | 125 | **9.34** | 3.15 | 3.20 | 2.98 | 7.2% | 41.6% |

### 3.3 按 AKR 灵感维度
| AKR 维度 | 篇数 | 总分均值 (/15) | 动机 M | 逻辑 L | 审美 A | S 级占比 | C 级占比 |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| 认识边界与验证抗噪 | 29 | **10.66** | 3.55 | 3.62 | 3.48 | 20.7% | 34.5% |
| 跨面与多源路由 | 49 | **10.18** | 3.33 | 3.49 | 3.37 | 12.2% | 32.7% |
| Agentic RAG 与多跳取证 | 22 | **10.05** | 3.50 | 3.41 | 3.14 | 13.6% | 27.3% |
| 表格×图×文档协同 | 27 | **9.78** | 3.22 | 3.37 | 3.19 | 7.4% | 29.6% |
| 记忆路由与上下文控制 | 33 | **9.27** | 3.21 | 3.24 | 2.82 | 9.1% | 42.4% |
| 多智能体与工具编排 | 14 | **8.07** | 2.71 | 2.86 | 2.50 | 7.1% | 57.1% |

### 3.4 按论文体裁
| 论文体裁 | 篇数 | 总分均值 (/15) | 动机 M | 逻辑 L | 审美 A | S 级占比 | C 级占比 |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| 实证诊断 | 16 | **12.50** | 4.12 | 4.19 | 4.19 | 43.8% | 6.2% |
| 综述分类 | 8 | **10.25** | 3.50 | 3.38 | 3.38 | 0.0% | 12.5% |
| 方法创新 | 132 | **9.62** | 3.20 | 3.33 | 3.09 | 10.6% | 37.9% |
| 基准评测 | 18 | **8.89** | 3.17 | 3.11 | 2.61 | 0.0% | 55.6% |

## 四、🏆 全部 21 篇 S 级典范（14–15 分）

| 画廊# | 总分 (M·L·A) | 顶会年份 | 引用 | 体裁 | 论文标题 | 大白话生活类比 | 一句话总评 |
| :---: | :---: | :--- | :---: | :---: | :--- | :--- | :--- |
| #161 | **15** (5·5·5) | arXiv 前沿 2024 | 3926 | 方法创新 | [From Local to Global: A Graph RAG Approach to Query-Focused Summarization](https://arxiv.org/abs/2404.16130) | 先按实体关系分卷编提要，提问时各卷汇报再由总编汇总。 | 破局问题定义、极简分治机制与教科书级 U 形架构图三位一体的满分标杆。 |
| #001 | **15** (5·5·5) | ICLR 2024 | 3669 | 方法创新 | [Self-RAG: Learning to Retrieve, Generate, and Critique through Self-Reflection](https://arxiv.org/abs/2310.11511) ⭐ | 写文章按需翻书，边写边逐句自查依据并择优定稿。 | 范式破局典范：用可学习反思符打通按需检索与事实验证，架构图堪比教科书。 |
| #013 | **15** (5·5·5) | ICML 2024 | 210 | 方法创新 | [A Human-Inspired Reading Agent with Gist Memory of Very Long Contexts](https://arxiv.org/abs/2402.09727) | 像人读厚书：按情节分页记笔记，答题先看笔记再翻原页。 | 极简主义神作：零参数训练借人类阅读直觉破局超长文，图与法皆克制优雅。 |
| #138 | **15** (5·5·5) | ICML 2026 | 6 | 方法创新 | [LazyAttention: Efficient Retrieval-Augmented Generation with Deferred Positional Encoding](https://arxiv.org/abs/2606.04302) | 预制活字入库不刻死页码，临到上屏渲染时再动态贴位置。 | 满分标杆：质疑默认顺序的极简大洞见，配教科书级架构图，令人拍案叫绝。 |
| #047 | **15** (5·5·5) | ACL 2026 | 1 | 实证诊断 | [Belief-reality separation lives in routing over a shared value slot in language models](https://arxiv.org/abs/2607.11945) | 共享值槽不贴真假标签，全靠提问处路由开关切换信念或现实 | 本批标杆：颠覆表征预设、因果干预严密、架构图极简到无可删减。 |
| #014 | **15** (5·5·5) | EMNLP 2023 | 0 | 方法创新 | [Active Retrieval Augmented Generation](https://arxiv.org/abs/2305.06983) | 写长文先打草稿，划出没底的词去查资料再重写这一句。 | 极简破局典范：以生成不确定性驱动前瞻检索，动机逻辑与图面俱为满分。 |
| #034 | **15** (5·5·5) | EMNLP 2024 | 0 | 实证诊断 | [Hopping Too Late: Exploring the Limitations of Large Language Models on Multi-Hop Queries](https://arxiv.org/abs/2406.12775) | 算完第一步快到终点了，把草稿倒带塞回低层再查一次 | 机制诊断标杆：问题切口锋利、倒带干预极简致命、主图堪比教科书。 |
| #158 | **15** (5·5·5) | ICML 2024 | 0 | 方法创新 | [Certifiably Robust RAG against Retrieval Corruption](https://arxiv.org/abs/2405.15556) | 把文档分组隔离各答再投票聚合，毒文档最多污染自己那组。 | 顶会品味标杆：以极简“隔离再聚合”打破拼接默认，兼具直觉与可证性。 |
| #162 | **14** (5·5·4) | arXiv 前沿 2023 | 3007 | 方法创新 | [MemGPT: Towards LLMs as Operating Systems](https://arxiv.org/abs/2310.08560) | 把有限上下文当电脑内存，外接库当硬盘让模型自主换页。 | 跨学科迁移教科书：用OS虚拟内存破局上下文局限，动机与直觉皆为顶级。 |
| #153 | **14** (5·5·4) | COLM 2025 | 2030 | 方法创新 | [Search-R1: Training LLMs to Reason and Leverage Search Engines with Reinforcement Learning](https://arxiv.org/abs/2503.09516) | 只按终局对错发奖，让模型在查网试错中自学会边想边搜。 | 用极简RL闭环一举掀翻复杂多智能体RAG范式，唯主图略省去掩码与多轮细节。 |
| #004 | **14** (5·4·5) | ICLR 2025 | 177 | 实证诊断 | [Sufficient Context: A New Lens on Retrieval Augmented Generation Systems](https://arxiv.org/abs/2411.06037) ⭐ | 考试前先查资料给全了没，分清没背会还是缺题干 | 教科书级诊断范式：用一个极简维度重新切分老问题，一图看懂全文洞察。 |
| #003 | **14** (5·5·4) | ICLR 2025 | 151 | 方法创新 | [Speculative RAG: Enhancing Retrieval Augmented Generation through Drafting](https://arxiv.org/abs/2407.08223) | 小助手分组看材料并行草拟方案，大专家单遍审稿择优。 | 大小模型草拟验证解耦的范式佳作，极简高效且免微调大模型。 |
| #037 | **14** (5·5·4) | ICLR 2025 | 125 | 方法创新 | [ToolGen: Unified Tool Retrieval and Calling via Generation](https://arxiv.org/abs/2410.03439) | 把所有工具编成模型词表新词，张口即可直接唤出调用。 | 极富想象力的范式转换：以扩词表消弭工具检索边界，思路极简且扩展性极强。 |
| #044 | **14** (4·5·5) | ICLR 2026 | 14 | 方法创新 | [TRIM: Hybrid Inference via Targeted Stepwise Routing in Multi-Step Reasoning Tasks](https://arxiv.org/abs/2601.10245) | 常规步骤由学徒写，关键易错步才请师傅出手纠偏 | 极简高效的粒度降维之作，逻辑直观、架构图堪称范本，极有借鉴价值。 |
| #021 | **14** (5·4·5) | ICLR 2026 | 11 | 方法创新 | [Q-RAG: Long Context Multi-step Retrieval via Value-based Embedder Training](https://arxiv.org/abs/2511.07328) ⭐ | 先给所有段落建索引，每得新线索就给剩余段落估分挑下一条。 | 把多跳RL下沉到双塔嵌入器的范式重构极为惊艳，主图更是教科书级极简典范。 |
| #139 | **14** (5·5·4) | ACL 2026 | 4 | 实证诊断 | [How Adversarial Environments Mislead Agentic AI?](https://arxiv.org/abs/2604.18874) | 把AI关进楚门的世界：假新闻骗信念，死链迷宫耗死行动 | 本批最具洞见的范式追问，正交双陷阱与鲁棒性撕裂发现堪称实证诊断标杆。 |
| #038 | **14** (5·4·5) | ACL 2026 | 2 | 实证诊断 | [One mechanism for many mental spaces: a shared router over a value slot in language models](https://arxiv.org/abs/2607.10248) | 同一事物在不同语境共用值槽，靠同一索引标签按问抽值。 | 极具思想深度的机制发现，问题意识与极简视觉表达双双达到顶刊水准。 |
| #008 | **14** (5·5·4) | NeurIPS 2024 | 0 | 方法创新 | [HippoRAG: Neurobiologically Inspired Long-Term Memory for Large Language Models](https://arxiv.org/abs/2405.14831) | 像海马体借概念关联网一步联想起跨页线索 | 跨学科机制迁移典范，零训练单步图扩散取代高价迭代，立意与逻辑俱佳。 |
| #029 | **14** (4·5·5) | EMNLP 2026 | 0 | 实证诊断 | [Accurate but Not Humble: Evaluating Epistemic Humility in LLM Agents under Knowledge Conflict](https://arxiv.org/abs/2610.12360) | 遇新旧证据打架，先察觉矛盾、再查证化解、无解则预警。 | 选题立意高、三步认知逻辑与极简三栏主图俱佳，堪称智能体实证诊断典范。 |
| #060 | **14** (4·5·5) | EMNLP 2026 | 0 | 实证诊断 | [Bridge Routing Heads: Where Multilingual Multi-hop Reasoning Lives in LLMs](https://arxiv.org/abs/2610.09733) | 断链不是忘了知识而是中继阀门拧太小，把阀门拧大水流就通 | 机制诊断与极简视觉双料标杆，反直觉回路发现配零训练因果救治。 |
| #147 | **14** (4·5·5) | NeurIPS 2026 | 0 | 方法创新 | [Outcome-Routed Distillation and Reinforcement Learning for Diffusion Language Models](https://arxiv.org/abs/2610.19271) | 有对有错自学，全错师在草稿示范，全对跳过，锚定防忘。 | 直击底层数学痛点的极简优雅范式，全流程无似然分流与绘图皆顶级。 |

## 五、⭐ 原 18 篇 AKR 重点借鉴论文体检结果

| 画廊# | 评级与总分 | 重点分组 | 顶会年份 | 论文标题 | 体检结论 |
| :---: | :---: | :--- | :--- | :--- | :--- |
| #001 | **S · 15/15** (5·5·5) | 主图画法与标杆 | ICLR 2024 | Self-RAG: Learning to Retrieve, Generate, and Critique through Self-Reflection | 范式破局典范：用可学习反思符打通按需检索与事实验证，架构图堪比教科书。 |
| #004 | **S · 14/15** (5·4·5) | 主图画法与标杆 | ICLR 2025 | Sufficient Context: A New Lens on Retrieval Augmented Generation Systems | 教科书级诊断范式：用一个极简维度重新切分老问题，一图看懂全文洞察。 |
| #021 | **S · 14/15** (5·4·5) | 方向2 · 轨迹成本与效用 | ICLR 2026 | Q-RAG: Long Context Multi-step Retrieval via Value-based Embedder Training | 把多跳RL下沉到双塔嵌入器的范式重构极为惊艳，主图更是教科书级极简典范。 |
| #057 | **A · 13/15** (4·4·5) | 方向3 · 跨面协同与仲裁 | ACL 2026 | Diagnosing LLM Arbitration Behavior over Pre-evidence Epistemic States in RAG-based Fact-Checking | 切口极准的认识状态诊断框架，架构图简洁教科书级，极值得跨面仲裁研究借鉴。 |
| #011 | **A · 12/15** (4·4·4) | 方向3 · 跨面协同与仲裁 | ICLR 2025 | StructRAG: Boosting Knowledge Intensive Reasoning of LLMs via Inference-time Hybrid Information Structurization | 值得借鉴：以推理时按题选结构打破固定分块定式，认知类比极自然。 |
| #051 | **A · 12/15** (4·4·4) | 方向2 · 轨迹成本与效用 | NeurIPS 2026 | Wayfinder: Adaptive Resource Routing from Agent Citations | 痛点精准且实证克制，借下游引用做自适应路由闭环极具启发。 |
| #028 | **B · 11/15** (3·4·4) | 方向1 · 缺口状态机 | ACL 2026 | S2G-RAG: Structured Sufficiency and Gap Judging for Iterative Retrieval-Augmented QA | 逻辑清爽、即插即用的多跳迭代控制闭环，虽无范式颠覆但工程品味在线。 |
| #145 | **B · 11/15** (4·4·3) | 方向2 · 轨迹成本与效用 | AAAI 2026 | Trajectory-Cost Optimization for Multi-Stage LLM Routing with Finite-Sample Deployment Guarantees | 硬核严谨的理论系统佳作：打通续查效用规划与有限样本认证，仅配图公式偏密。 |
| #022 | **B · 10/15** (3·3·4) | 方向1 · 缺口状态机 | EMNLP 2026 | Learning What to Retain: Gated-Memory Routing for Efficient Collaboration in Multi-Agent LLM Systems | 状态压缩直觉合理且架构图整洁，但五路可学习门控偏工程组合。 |
| #045 | **B · 10/15** (3·3·4) | 主图画法与标杆 | SIGIR 2026 | When to Retrieve During Reasoning: Adaptive Retrieval for Large Reasoning Models | 大推理模型动态检索的扎实工程适配，主图叙事克制清晰，方法本身创新偏温和。 |
| #016 | **B · 9/15** (3·3·3) | 方向3 · 跨面协同与仲裁 | ACL 2026 | Is GraphRAG Needed? From Basic RAG to Graph-/Agentic Solutions with Context Optimization | 务实的工业选型横评，但方法创新与主图信息量均偏平淡，属稳健常规作。 |
| #062 | **B · 9/15** (3·3·3) | 方向2 · 轨迹成本与效用 | KDD 2026 | When Retrieval Helps: Selective Retrieval for Single-Turn Mental-Health QA | 验证了敏感场景盲目检索的负迁移，但方法为常规微调加规则门控组合。 |
| #105 | **B · 9/15** (3·3·3) | 方向1 · 缺口状态机 | SIGIR 2026 | STRIDE: Strategic Iterative Decision-Making for Retrieval-Augmented Multi-Hop Question Answering | 清晰规整的多跳分层管线与示例图，但角色拆得偏细、未跳出既有规划框架。 |
| #041 | **C · 8/15** (3·3·2) | 方向3 · 跨面协同与仲裁 | KDD 2026 | Toward Agentic Retrieval-Augmented Generation for Enterprise Retail Workflows over Heterogeneous Data Sources | 面向零售异构场景的务实评测基准，但合成套路偏常规且主图过度拥挤。 |
| #151 | **C · 8/15** (3·3·2) | 方向3 · 跨面协同与仲裁 | SIGIR 2026 | Exploring Knowledge Conflicts for Faithful LLM Reasoning: Benchmark and Method | 跨源知识冲突方向切题，但合成无溯源冲突略显理想化且主图冗长多拼写错。 |
| #048 | **C · 7/15** (2·2·3) | 方向1 · 缺口状态机 | ACL 2026 | CORAL: Adaptive Retrieval Loop for Culturally-Aligned Multilingual RAG | 典型热点闭环模板跨场景套壳，依赖黑盒打分且图面出现拼写硬伤。 |
| #149 | **C · 6/15** (2·3·1) | 方向3 · 跨面协同与仲裁 | EMNLP 2026 | Cognition on Graph: Navigating Massive Knowledge Space via Cognitive Cycles and Bidirectional Graph-Text Synergy | 宏大命名包装常规提示循环，主图堆满案例文字墙成信息传递灾难，应避坑。 |
| #107 | **C · 5/15** (2·1·2) | 方向3 · 跨面协同与仲裁 | WWW 2026 | When to Trust: A Causality-Aware Calibration Framework for Accurate Knowledge Graph Retrieval-Augmented Generation | 典型伪因果包装避坑样本：无真实图干预却套因果术语，图面割裂堆字。 |

## 六、全量 174 篇论文三维量化评分总表（按 Taste 总分降序）

| 排名 | 画廊# | 评级 | 总分 | 动 | 逻 | 审 | 顶会年份 | AKR 维度 | 论文标题 | 大白话类比 | 一句话总评 |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- | :--- | :--- | :--- | :--- |
| 1 | #161 | **S** | **15** | 5 | 5 | 5 | arXiv 前沿 2024 | 表格×图×文档协同 | [From Local to Global: A Graph RAG Approach to Query-Focused Summarization](https://arxiv.org/abs/2404.16130) | 先按实体关系分卷编提要，提问时各卷汇报再由总编汇总。 | 破局问题定义、极简分治机制与教科书级 U 形架构图三位一体的满分标杆。 |
| 2 | #001 | **S** | **15** | 5 | 5 | 5 | ICLR 2024 | 认识边界与验证抗噪 | [Self-RAG: Learning to Retrieve, Generate, and Critique through Self-Reflection](https://arxiv.org/abs/2310.11511) | 写文章按需翻书，边写边逐句自查依据并择优定稿。 | 范式破局典范：用可学习反思符打通按需检索与事实验证，架构图堪比教科书。 |
| 3 | #013 | **S** | **15** | 5 | 5 | 5 | ICML 2024 | 记忆路由与上下文控制 | [A Human-Inspired Reading Agent with Gist Memory of Very Long Contexts](https://arxiv.org/abs/2402.09727) | 像人读厚书：按情节分页记笔记，答题先看笔记再翻原页。 | 极简主义神作：零参数训练借人类阅读直觉破局超长文，图与法皆克制优雅。 |
| 4 | #138 | **S** | **15** | 5 | 5 | 5 | ICML 2026 | 记忆路由与上下文控制 | [LazyAttention: Efficient Retrieval-Augmented Generation with Deferred Positional Encoding](https://arxiv.org/abs/2606.04302) | 预制活字入库不刻死页码，临到上屏渲染时再动态贴位置。 | 满分标杆：质疑默认顺序的极简大洞见，配教科书级架构图，令人拍案叫绝。 |
| 5 | #047 | **S** | **15** | 5 | 5 | 5 | ACL 2026 | 跨面与多源路由 | [Belief-reality separation lives in routing over a shared value slot in language models](https://arxiv.org/abs/2607.11945) | 共享值槽不贴真假标签，全靠提问处路由开关切换信念或现实 | 本批标杆：颠覆表征预设、因果干预严密、架构图极简到无可删减。 |
| 6 | #014 | **S** | **15** | 5 | 5 | 5 | EMNLP 2023 | Agentic RAG 与多跳取证 | [Active Retrieval Augmented Generation](https://arxiv.org/abs/2305.06983) | 写长文先打草稿，划出没底的词去查资料再重写这一句。 | 极简破局典范：以生成不确定性驱动前瞻检索，动机逻辑与图面俱为满分。 |
| 7 | #034 | **S** | **15** | 5 | 5 | 5 | EMNLP 2024 | 跨面与多源路由 | [Hopping Too Late: Exploring the Limitations of Large Language Models on Multi-Hop Queries](https://arxiv.org/abs/2406.12775) | 算完第一步快到终点了，把草稿倒带塞回低层再查一次 | 机制诊断标杆：问题切口锋利、倒带干预极简致命、主图堪比教科书。 |
| 8 | #158 | **S** | **15** | 5 | 5 | 5 | ICML 2024 | 认识边界与验证抗噪 | [Certifiably Robust RAG against Retrieval Corruption](https://arxiv.org/abs/2405.15556) | 把文档分组隔离各答再投票聚合，毒文档最多污染自己那组。 | 顶会品味标杆：以极简“隔离再聚合”打破拼接默认，兼具直觉与可证性。 |
| 9 | #162 | **S** | **14** | 5 | 5 | 4 | arXiv 前沿 2023 | 记忆路由与上下文控制 | [MemGPT: Towards LLMs as Operating Systems](https://arxiv.org/abs/2310.08560) | 把有限上下文当电脑内存，外接库当硬盘让模型自主换页。 | 跨学科迁移教科书：用OS虚拟内存破局上下文局限，动机与直觉皆为顶级。 |
| 10 | #153 | **S** | **14** | 5 | 5 | 4 | COLM 2025 | Agentic RAG 与多跳取证 | [Search-R1: Training LLMs to Reason and Leverage Search Engines with Reinforcement Learning](https://arxiv.org/abs/2503.09516) | 只按终局对错发奖，让模型在查网试错中自学会边想边搜。 | 用极简RL闭环一举掀翻复杂多智能体RAG范式，唯主图略省去掩码与多轮细节。 |
| 11 | #003 | **S** | **14** | 5 | 5 | 4 | ICLR 2025 | 认识边界与验证抗噪 | [Speculative RAG: Enhancing Retrieval Augmented Generation through Drafting](https://arxiv.org/abs/2407.08223) | 小助手分组看材料并行草拟方案，大专家单遍审稿择优。 | 大小模型草拟验证解耦的范式佳作，极简高效且免微调大模型。 |
| 12 | #037 | **S** | **14** | 5 | 5 | 4 | ICLR 2025 | 多智能体与工具编排 | [ToolGen: Unified Tool Retrieval and Calling via Generation](https://arxiv.org/abs/2410.03439) | 把所有工具编成模型词表新词，张口即可直接唤出调用。 | 极富想象力的范式转换：以扩词表消弭工具检索边界，思路极简且扩展性极强。 |
| 13 | #139 | **S** | **14** | 5 | 5 | 4 | ACL 2026 | 认识边界与验证抗噪 | [How Adversarial Environments Mislead Agentic AI?](https://arxiv.org/abs/2604.18874) | 把AI关进楚门的世界：假新闻骗信念，死链迷宫耗死行动 | 本批最具洞见的范式追问，正交双陷阱与鲁棒性撕裂发现堪称实证诊断标杆。 |
| 14 | #008 | **S** | **14** | 5 | 5 | 4 | NeurIPS 2024 | 表格×图×文档协同 | [HippoRAG: Neurobiologically Inspired Long-Term Memory for Large Language Models](https://arxiv.org/abs/2405.14831) | 像海马体借概念关联网一步联想起跨页线索 | 跨学科机制迁移典范，零训练单步图扩散取代高价迭代，立意与逻辑俱佳。 |
| 15 | #004 | **S** | **14** | 5 | 4 | 5 | ICLR 2025 | 认识边界与验证抗噪 | [Sufficient Context: A New Lens on Retrieval Augmented Generation Systems](https://arxiv.org/abs/2411.06037) | 考试前先查资料给全了没，分清没背会还是缺题干 | 教科书级诊断范式：用一个极简维度重新切分老问题，一图看懂全文洞察。 |
| 16 | #021 | **S** | **14** | 5 | 4 | 5 | ICLR 2026 | Agentic RAG 与多跳取证 | [Q-RAG: Long Context Multi-step Retrieval via Value-based Embedder Training](https://arxiv.org/abs/2511.07328) | 先给所有段落建索引，每得新线索就给剩余段落估分挑下一条。 | 把多跳RL下沉到双塔嵌入器的范式重构极为惊艳，主图更是教科书级极简典范。 |
| 17 | #038 | **S** | **14** | 5 | 4 | 5 | ACL 2026 | 跨面与多源路由 | [One mechanism for many mental spaces: a shared router over a value slot in language models](https://arxiv.org/abs/2607.10248) | 同一事物在不同语境共用值槽，靠同一索引标签按问抽值。 | 极具思想深度的机制发现，问题意识与极简视觉表达双双达到顶刊水准。 |
| 18 | #044 | **S** | **14** | 4 | 5 | 5 | ICLR 2026 | 跨面与多源路由 | [TRIM: Hybrid Inference via Targeted Stepwise Routing in Multi-Step Reasoning Tasks](https://arxiv.org/abs/2601.10245) | 常规步骤由学徒写，关键易错步才请师傅出手纠偏 | 极简高效的粒度降维之作，逻辑直观、架构图堪称范本，极有借鉴价值。 |
| 19 | #029 | **S** | **14** | 4 | 5 | 5 | EMNLP 2026 | 认识边界与验证抗噪 | [Accurate but Not Humble: Evaluating Epistemic Humility in LLM Agents under Knowledge Conflict](https://arxiv.org/abs/2610.12360) | 遇新旧证据打架，先察觉矛盾、再查证化解、无解则预警。 | 选题立意高、三步认知逻辑与极简三栏主图俱佳，堪称智能体实证诊断典范。 |
| 20 | #060 | **S** | **14** | 4 | 5 | 5 | EMNLP 2026 | 跨面与多源路由 | [Bridge Routing Heads: Where Multilingual Multi-hop Reasoning Lives in LLMs](https://arxiv.org/abs/2610.09733) | 断链不是忘了知识而是中继阀门拧太小，把阀门拧大水流就通 | 机制诊断与极简视觉双料标杆，反直觉回路发现配零训练因果救治。 |
| 21 | #147 | **S** | **14** | 4 | 5 | 5 | NeurIPS 2026 | 跨面与多源路由 | [Outcome-Routed Distillation and Reinforcement Learning for Diffusion Language Models](https://arxiv.org/abs/2610.19271) | 有对有错自学，全错师在草稿示范，全对跳过，锚定防忘。 | 直击底层数学痛点的极简优雅范式，全流程无似然分流与绘图皆顶级。 |
| 22 | #120 | **A** | **13** | 5 | 4 | 4 | ACL 2026 | 认识边界与验证抗噪 | [Protection Is Not One Event: A Survey of RAG Protection Research by Measured Endpoint](https://arxiv.org/abs/2610.30193) | 评防盗门别听口号或锁型，按实际考卷测哪项风险重新归档 | 重塑RAG安全评测坐标系的锐利综述，分类严密且实证反例直击要害。 |
| 23 | #150 | **A** | **13** | 5 | 4 | 4 | SIGIR 2026 | 跨面与多源路由 | [GATHER: Convergence-Centric Hyper-Entity Retrieval for Zero-Shot Cell-Type Annotation](https://arxiv.org/abs/2605.06403) | 几十条线索不逐一发散瞎查，而是同时撒网寻共同交汇点。 | 惊艳的“发散转收敛”范式反转，极省LLM调用，抽象洞察具跨领域迁移价值。 |
| 24 | #056 | **A** | **13** | 5 | 3 | 5 | NeurIPS 2026 | Agentic RAG 与多跳取证 | [PatternBloom: Empowering Agentic RAG with Externalized RL-Distilled Graph Patterns](https://arxiv.org/abs/2611.10477) | 先查成熟破案套路图谱，再按图索骥去搜证 | “检内容改检逻辑”破局立意与范式对比图俱惊艳，但两阶段 RL 管线偏重。 |
| 25 | #006 | **A** | **13** | 4 | 5 | 4 | ICLR 2024 | 跨面与多源路由 | [Hybrid LLM: Cost-Efficient and Quality-Aware Query Routing](https://arxiv.org/abs/2404.14618) | 简单问题本地速办、难题转交云端专家，且可随时调档位。 | 简洁经典的云端-端侧按难易路由范式，值得借鉴其动态阈值控本思路。 |
| 26 | #155 | **A** | **13** | 4 | 5 | 4 | COLM 2024 | 跨面与多源路由 | [RAFT: Adapting Language Model to Domain Specific RAG](https://arxiv.org/abs/2403.10131) | 开卷考试备考法：平时把真资料混在干扰项里练引用作答 | 经典范式之作：用极朴素的开卷考逻辑打通领域微调与抗噪RAG。 |
| 27 | #156 | **A** | **13** | 4 | 5 | 4 | NeurIPS 2023 | 认识边界与验证抗噪 | [Learning to Filter Context for Retrieval-Augmented Generation](https://arxiv.org/abs/2311.08377) | 看哪句话让答题把握暴涨，专挑高贡献句训小助手考前划重点 | 用生成概率增益定义上下文价值的优雅经典，逻辑极简、美中不足图略残。 |
| 28 | #117 | **A** | **13** | 4 | 5 | 4 | ICLR 2026 | 表格×图×文档协同 | [Query-Aware Flow Diffusion for Graph-Based RAG with Retrieval Guarantees](https://arxiv.org/abs/2605.18775) | 按问句语义加宽相关边、堵死歧义桥，让水流只漫灌目标子图。 | 免训练又有恢复保证的动态流扩散机制极为优雅，三栏图对比直观有力。 |
| 29 | #020 | **A** | **13** | 4 | 5 | 4 | EMNLP 2024 | 认识边界与验证抗噪 | [Chain-of-Note: Enhancing Robustness in Retrieval-Augmented Language Models](https://arxiv.org/abs/2311.09210) | 答题前先给每份参考资料写条读书笔记判真假 | 大道至简的抗噪佳作，直觉极强，值得借鉴“先评估再作答”的克制设计。 |
| 30 | #050 | **A** | **13** | 4 | 5 | 4 | ICLR 2026 | 跨面与多源路由 | [RADAR: Reasoning-Ability and Difficulty-Aware Routing for Reasoning LLMs](https://arxiv.org/abs/2509.25426) | 像自适应考试定题难与考生段位，按难度派最省钱的模型。 | 跨学科迁移IRT做二维推理路由的佳作，可解释且省标定成本，值得借鉴。 |
| 31 | #112 | **A** | **13** | 4 | 5 | 4 | EMNLP 2026 | 记忆路由与上下文控制 | [Probing Stability-Plasticity Tradeoffs in Agent Memory through Cognitive Experimental Paradigms](https://arxiv.org/abs/2609.30558) | 借心理学实验给AI记忆做体检，测它顽固守旧还是轻信乱改 | 高质量跨学科诊断范式，把心理学受控实验扎实转化为可复现记忆体检表。 |
| 32 | #163 | **A** | **13** | 4 | 4 | 5 | arXiv 前沿 2023 | 认识边界与验证抗噪 | [Retrieval-Augmented Generation for Large Language Models: A Survey](https://arxiv.org/abs/2312.10997) | 把RAG演进归为固定流水线、加前后补丁、自由拼乐高三代 | 综述分类与视觉叙事双典范，三代范式图以极简克制定义了一整个领域的认知。 |
| 33 | #169 | **A** | **13** | 4 | 4 | 5 | arXiv 前沿 2023 | 跨面与多源路由 | [Walking Down the Memory Maze: Beyond Context Limit through Interactive Reading](https://arxiv.org/abs/2310.05029) | 先给厚书编多级目录树，答题时逐层翻找，走错还能退回重选。 | 先驱级树形交互阅读设计，思路直觉明快，极简两阶段架构图堪称典范。 |
| 34 | #018 | **A** | **13** | 4 | 4 | 5 | NeurIPS 2024 | 表格×图×文档协同 | [TableRAG: Million-Token Table Understanding with Language Models](https://arxiv.org/abs/2410.04739) | 查百万行巨表不抄整页，先翻表头目录再直取关键格子。 | 精准切中超大表缩放痛点，架构对比图堪称视觉表达典范，极富启发。 |
| 35 | #057 | **A** | **13** | 4 | 4 | 5 | ACL 2026 | 认识边界与验证抗噪 | [Diagnosing LLM Arbitration Behavior over Pre-evidence Epistemic States in RAG-based Fact-Checking](https://arxiv.org/abs/2606.01120) | 看证前先摸底裁判原有把握，再测遇假抗偏与遇真纠错。 | 切口极准的认识状态诊断框架，架构图简洁教科书级，极值得跨面仲裁研究借鉴。 |
| 36 | #089 | **A** | **13** | 4 | 4 | 5 | EMNLP 2026 | 记忆路由与上下文控制 | [EvalMem: An Operation-Level Diagnostic Framework for Long-Term Memory Systems](https://arxiv.org/abs/2609.22231) | 考砸后分头查笔记记没记、考场翻没翻到、看答案会不会答。 | 操作级分层归因切中记忆黑箱痛点，案例与抽象图双对照的视觉叙事极佳。 |
| 37 | #106 | **A** | **13** | 4 | 4 | 5 | WWW 2026 | 表格×图×文档协同 | [KEPo: Knowledge Evolution Poison on Graph-based Retrieval-Augmented Generation](https://arxiv.org/abs/2603.11501) | 造谣先编一段承接真事的演变史，借图谱主干把假结论洗真 | 巧借 GraphRAG 抽图特性反制图谱，演化链投毒切口毒辣、对比图极佳。 |
| 38 | #124 | **A** | **13** | 4 | 4 | 5 | ACL 2026 | 记忆路由与上下文控制 | [OCR-Memory: Optical Context Retrieval for Long-Horizon Agent Memory](https://arxiv.org/abs/2604.26622) | 把长日记印成缩略图扫一眼报页码，再按号精准调取原文字 | 兼具巧思与极简美感的跨模态记忆检索，用“视觉定位+确定性取文”化解幻觉。 |
| 39 | #154 | **A** | **13** | 4 | 4 | 5 | ACL 2024 | 跨面与多源路由 | [DRAGIN: Dynamic Retrieval Augmented Generation based on the Information Needs of Large Language Models](https://arxiv.org/abs/2403.10081) | 写作时只对心里没底且后文紧盯的实词停笔查证，按注意词搜 | 免训练白盒动态检索经典：注意力定义信息需求直观，单实例闭环图封神。 |
| 40 | #031 | **A** | **12** | 5 | 4 | 3 | COLM 2026 | 跨面与多源路由 | [Agent0: Unleashing Self-Evolving Agents from Zero Data via Tool-Integrated Reasoning](https://arxiv.org/abs/2511.16043) | 出题师专出半难工具题，做题生借工具变强倒逼题目持续升级 | 零数据加工具杠杆的范式破局极具野心，需警惕无真值伪标签的漂移风险。 |
| 41 | #027 | **A** | **12** | 5 | 4 | 3 | ICLR 2026 | 表格×图×文档协同 | [BIRD-INTERACT: Re-imagining Text-to-SQL Evaluation for Large Language Models via Lens of Dynamic Interactions](https://arxiv.org/abs/2510.05318) | 给查库助手配残缺手册与模拟用户，边追问试错边跑通测试。 | 揭穿静态查库刷榜泡沫的标杆评测重构，唯主图案例文字偏密。 |
| 42 | #157 | **A** | **12** | 4 | 4 | 4 | WWW 2025 | 跨面与多源路由 | [Retrieval Augmented Generation (RAG) and Beyond: A Comprehensive Survey on How to Make your LLMs use External Data More Wisely](https://arxiv.org/abs/2409.14924) | 按知识深度分四阶：找事实、串线索、照规程、看例题悟规律。 | 视角清透的高品味综述：以四层知识深度重划RAG边界，阶梯分类图极富洞察力。 |
| 43 | #030 | **A** | **12** | 4 | 4 | 4 | ICLR 2025 | 表格×图×文档协同 | [Simple Is Effective: The Roles of Graphs and Large Language Models in Knowledge-Graph-Based Retrieval-Augmented Generation](https://arxiv.org/abs/2410.20724) | 按距离路标并行圈出小地图交大模型推理，免去逐跳瞎逛。 | 做减法典范：拆清图检索与LLM职责边界，轻量并行子图设计值得借鉴。 |
| 44 | #165 | **A** | **12** | 4 | 4 | 4 | arXiv 前沿 2025 | 跨面与多源路由 | [Alita: Generalist Agent Enabling Scalable Agentic Reasoning with Minimal Predefinition and Maximal Self-Evolution](https://arxiv.org/abs/2505.20286) | 极简轻装上阵，缺工具就现查开源写脚本跑通再入箱复用。 | 以少胜多的自演化工具箱设计切中智能体臃肿痛点，逻辑与主图闭环俱佳。 |
| 45 | #011 | **A** | **12** | 4 | 4 | 4 | ICLR 2025 | 表格×图×文档协同 | [StructRAG: Boosting Knowledge Intensive Reasoning of LLMs via Inference-time Hybrid Information Structurization](https://arxiv.org/abs/2410.08815) | 做对比先列表、理关系先画图，按题型现搭最顺手结构 | 值得借鉴：以推理时按题选结构打破固定分块定式，认知类比极自然。 |
| 46 | #019 | **A** | **12** | 4 | 4 | 4 | ICLR 2026 | 多智能体与工具编排 | [In-the-Flow Agentic System Optimization for Effective Planning and Tool Use](https://arxiv.org/abs/2510.05592) | 队员按章执行不动，只靠最终输赢在实战中特训队长排兵布阵 | 模块化架构与在线RL结合克制利落，流内规划优化的切口与图示俱佳。 |
| 47 | #095 | **A** | **12** | 4 | 4 | 4 | ICLR 2026 | 记忆路由与上下文控制 | [AMemGym: Interactive Memory Benchmarking for Assistants in Long-Horizon Conversations](https://arxiv.org/abs/2603.01966) | 先编状态演变剧本，再由模拟用户在线对戏考助手记忆读写 | 值得借鉴的评测范式升级：用结构化隐状态锚定在线交互式记忆评测。 |
| 48 | #086 | **A** | **12** | 4 | 4 | 4 | ICLR 2026 | 认识边界与验证抗噪 | [Reasoning or Retrieval? A Study of Answer Attribution on Large Reasoning Models](https://arxiv.org/abs/2509.24156) | 拆穿模型背题捷径，训练时先忘掉死记答案再逼它真推理。 | 敏锐诊断推理RL的记忆捷径黑洞，对照清晰可鉴，机制图简洁利落。 |
| 49 | #096 | **A** | **12** | 4 | 4 | 4 | ICLR 2026 | 跨面与多源路由 | [TableDART: Dynamic Adaptive Multi-Modal Routing for Table Understanding](https://arxiv.org/abs/2509.14671) | 小门卫扫眼表格分流给文字或看图专家，拿不准再请裁判整合 | 反静态融合负迁移的轻量路由佳作，机制省钱顺滑、泳道图表达极佳。 |
| 50 | #097 | **A** | **12** | 4 | 4 | 4 | ICML 2026 | 跨面与多源路由 | [LoRe: Adaptive Interaction-Evaluation Routing with Per-Step Interaction Budgets for Iterative Graph Solvers](https://arxiv.org/abs/2605.29005) | 每轮把有限精算动态投向冲突热点，余部用廉价概算兜底。 | 物理直觉与诚实算账兼备：免训练动态路由优雅击穿迭代图求解器显存瓶颈。 |
| 51 | #010 | **A** | **12** | 4 | 4 | 4 | ACL 2025 | 认识边界与验证抗噪 | [Astute RAG: Overcoming Imperfect Retrieval Augmentation and Knowledge Conflicts for Large Language Models](https://arxiv.org/abs/2410.07176) | 先写下自己脑中存货，再同外部资料逐轮归类对账择优 | 直击检索噪声致退化痛点，内外源显式归类对账机制清晰，值得借鉴。 |
| 52 | #040 | **A** | **12** | 4 | 4 | 4 | EMNLP 2026 | Agentic RAG 与多跳取证 | [Frustratingly Easy Agentic RAG via Portable Skills: A Case Study in Customer Support](https://arxiv.org/abs/2610.14428) | 不造复杂搜索引擎，编本维基目录配操作手册让助手按图索骥 | 极具清醒克制感的“大道至简”案例，敢挑破过度工程并诚实划定适用边界。 |
| 53 | #051 | **A** | **12** | 4 | 4 | 4 | NeurIPS 2026 | 跨面与多源路由 | [Wayfinder: Adaptive Resource Routing from Agent Citations](https://arxiv.org/abs/2611.16053) | 入职按文档引用记录摸清各库底细，下次直奔对口数据源。 | 痛点精准且实证克制，借下游引用做自适应路由闭环极具启发。 |
| 54 | #077 | **A** | **12** | 4 | 4 | 4 | ACL 2026 | Agentic RAG 与多跳取证 | [Rethinking Reasoning-Intensive Retrieval: Evaluating and Advancing Retrievers in Agentic Search Systems](https://arxiv.org/abs/2605.04018) | 先把复杂问题拆成多条推理切面，再按切面配齐互补证据。 | 精准抓出智能体检索“证据组合”痛点，评训一体的切面拆解思路值得借鉴。 |
| 55 | #104 | **A** | **12** | 4 | 4 | 4 | EMNLP 2026 | 跨面与多源路由 | [Group-Aware Adaptive Retrieval for Evidence Navigation](https://arxiv.org/abs/2609.02188) | 找线索别死磕相邻书页，先看书架分区目录再进区精读 | 直击文档级图扩展短视痛点，粗到细组导航直观且立体示意图表达力强。 |
| 56 | #087 | **A** | **12** | 3 | 4 | 5 | ICLR 2026 | 认识边界与验证抗噪 | [Toward Faithful Retrieval-Augmented Generation with Sparse Autoencoders](https://arxiv.org/abs/2512.08892) | 用棱镜拆开神经信号，抓出编造细节的红灯并精准纠错。 | SAE检测解释缓解三合一的优雅落地，主架构图视觉叙事堪称典范。 |
| 57 | #002 | **B** | **11** | 4 | 4 | 3 | ICLR 2025 | 记忆路由与上下文控制 | [LongMemEval: Benchmarking Chat Assistants on Long-Term Interactive Memory](https://arxiv.org/abs/2410.10813) | 把带时间戳的线索对话，按需塞进可拉长的聊天史里考记忆。 | 标杆级长时记忆评测范式，拆解清晰可复用，但配套优化偏工程常规。 |
| 58 | #005 | **B** | **11** | 4 | 4 | 3 | ICML 2025 | 记忆路由与上下文控制 | [From RAG to Memory: Non-Parametric Continual Learning for Large Language Models](https://arxiv.org/abs/2502.14802) | 把原文书页直接并入人名关系网游走，兼顾查细节与联想。 | 反直觉切口精准、补齐结构化 RAG 事实短板，但主图缺核心算法机制呈现。 |
| 59 | #009 | **B** | **11** | 4 | 4 | 3 | ICLR 2026 | 记忆路由与上下文控制 | [LightMem: Lightweight and Efficient Memory-Augmented Generation](https://arxiv.org/abs/2510.18866) | 聊天时只快速过滤记提纲，睡着后再离线合并冲突整理归档。 | 在线轻量过滤+离线睡眠整理的切口极实用，但架构图元素过满、前端规则偏重。 |
| 60 | #036 | **B** | **11** | 4 | 4 | 3 | ICML 2026 | 认识边界与验证抗噪 | [Towards the Explainability of Temporal Graph Networks via Memory Backtracking and Topological Attribution](https://arxiv.org/abs/2607.07716) | 先追邻里空间账，再翻记忆时间旧账，守恒摊清每件事的功劳 | 切中TGN解释核心盲区且守恒推演扎实，但图面自洽度与细节打磨粗糙。 |
| 61 | #059 | **B** | **11** | 4 | 4 | 3 | ACL 2026 | 认识边界与验证抗噪 | [Purging the Gray Zone: Latent-Geometric Denoising for Precise Knowledge Boundary Awareness](https://arxiv.org/abs/2604.14324) | 训拒答前先筛掉模棱两可的灰色边界题，只留稳会稳不会样本 | 切口精准的去噪拒答思路，以隐空间几何间隔破标签噪声，图面略密。 |
| 62 | #061 | **B** | **11** | 4 | 4 | 3 | EMNLP 2026 | Agentic RAG 与多跳取证 | [Don't Lose Entities from Retrieval to Generation: Dual Entity Recovery RAG for multi-hop QA](https://arxiv.org/abs/2609.06065) | 拆问带入上跳人名，摘抄单句抬头补标主语防代词串门。 | 小而美的实战派佳作：精准诊断加极简双补丁，零建图代价正面硬刚图RAG。 |
| 63 | #115 | **B** | **11** | 4 | 4 | 3 | ICLR 2026 | 多智能体与工具编排 | [BiasBusters: Uncovering and Mitigating Tool Selection Bias in Large Language Models](https://arxiv.org/abs/2510.00307) | 几家工具功能等价就别让偏心模型硬选，先筛合格池再抽签 | 工具生态公平性切口稀缺敏锐、诊断与去偏克制干脆，主图信息密度略单薄。 |
| 64 | #128 | **B** | **11** | 4 | 4 | 3 | ACL 2026 | 认识边界与验证抗噪 | [Decomposed Prompting Does Not Fix Knowledge Gaps, But Helps Models Say "I Don't Know"](https://arxiv.org/abs/2602.04853) | 审问证人：直问与拆细追问口径对不上就存疑拒答 | 旧招新用的高品味诊断研究，把失效提分术转化为免训练拒答探针很巧妙。 |
| 65 | #130 | **B** | **11** | 4 | 4 | 3 | EMNLP 2026 | 表格×图×文档协同 | [RAFT: A Stateful Retrieval-Augmented Framework for Troubleshooting Agents](https://arxiv.org/abs/2609.20754) | 把旧工单拆成步骤链，按当前卡壳状态对号并顺锚点看后续 | 状态时间链替代静态工单检索切口精准自然，极具企业排障迁移价值。 |
| 66 | #144 | **B** | **11** | 4 | 4 | 3 | WWW 2026 | 记忆路由与上下文控制 | [Rethinking Soft Compression in Retrieval-Augmented Generation: A Query-Conditioned Selector Perspective](https://arxiv.org/abs/2602.15856) | 别硬把整本书微缩塞盒，带着考题只挑答题干货浓缩成几枚暗号 | 对软压缩症结诊断犀利、选择器视角自然，但在线重算与训练代价偏重。 |
| 67 | #145 | **B** | **11** | 4 | 4 | 3 | AAAI 2026 | 跨面与多源路由 | [Trajectory-Cost Optimization for Multi-Stage LLM Routing with Finite-Sample Deployment Guarantees](https://arxiv.org/abs/2612.02027) | 每步兼算交卷风险与续查收益，并严拆独立数据集验收发证。 | 硬核严谨的理论系统佳作：打通续查效用规划与有限样本认证，仅配图公式偏密。 |
| 68 | #170 | **B** | **11** | 4 | 4 | 3 | arXiv 前沿 2025 | Agentic RAG 与多跳取证 | [DeepResearcher: Scaling Deep Research via Reinforcement Learning in Real-world Environments](https://arxiv.org/abs/2504.03160) | 别在静态题库练兵，放进真互联网强化学习并配助手摘网页。 | 打破静态沙盒假设的真实网页RL先行之作，思路直接有力但图面略偏系统。 |
| 69 | #012 | **B** | **11** | 4 | 3 | 4 | ICLR 2024 | 跨面与多源路由 | [AgentBench: Evaluating LLMs as Agents](https://arxiv.org/abs/2308.03688) | 把模型丢进八个真实交互考场，看它多轮实战会不会掉链子 | 交互式Agent评测开山标杆，场景叙事清晰，但本质属多环境聚合榜单。 |
| 70 | #131 | **B** | **11** | 4 | 3 | 4 | EMNLP 2026 | 跨面与多源路由 | [Routing by Reasoning Need: Trajectory-Aware Decoding Control for Diffusion Vision-Language Models](https://arxiv.org/abs/2609.11315) | 看草稿涂改轨迹：定稿简单题早停，摇摆难题给足推理步数 | 针对扩散VLM过修与早停矛盾的敏锐切口，视觉呈现佳但控制器偏启发式。 |
| 71 | #134 | **B** | **11** | 4 | 3 | 4 | EMNLP 2026 | Agentic RAG 与多跳取证 | [Dense Process Supervision for Search Agents via Fact Utility Estimation](https://arxiv.org/abs/2609.00833) | 多路查案，凡总助破案的共同线索定高价，挖到就实时发奖。 | 巧借群组采样统计事实效用替代外置PRM，构思聪明但分账设计略显启发。 |
| 72 | #160 | **B** | **11** | 3 | 4 | 4 | arXiv 前沿 2025 | 记忆路由与上下文控制 | [Mem0: Building Production-Ready AI Agents with Scalable Long-Term Memory](https://arxiv.org/abs/2504.19413) | 像秘书记客户档案：聊完摘新事，比对旧记录再做增删改 | 极佳的工业工程品味：机制克制清晰、易于落地，但学术范式创新度中等。 |
| 73 | #055 | **B** | **11** | 3 | 4 | 4 | ACL 2026 | 跨面与多源路由 | [RouteNLP: Closed-Loop LLM Routing with Conformal Cascading and Distillation Co-Optimization](https://arxiv.org/abs/2604.23577) | 医院分诊把关，拿不准就转专家，事后拿疑难病例回炉训新手 | 虽非范式颠覆，但用失败蒸馏打通路由级联闭环，工程逻辑与图面极清爽。 |
| 74 | #072 | **B** | **11** | 3 | 4 | 4 | ACL 2026 | 表格×图×文档协同 | [PV-SQL: Synergizing Database Probing and Rule-based Verification for Text-to-SQL Agents](https://arxiv.org/abs/2604.17653) | 写SQL前先发小查询摸清底细，写完按需求清单逐条打钩纠错 | 贴近人类习惯的务实双闭环方案，架构图清晰讨喜，但属既有框架精修。 |
| 75 | #119 | **B** | **11** | 3 | 4 | 4 | ACL 2026 | 跨面与多源路由 | [MIRAGE: Defending Long-Form RAG Against Misinformation Pollution](https://arxiv.org/abs/2607.05069) | 新闻交叉核验：只信多方互证论断，冲突过多就弃检索直答 | 干净克制的免训练防御管线，交叉核验加拒检回退的逻辑与画风皆佳。 |
| 76 | #028 | **B** | **11** | 3 | 4 | 4 | ACL 2026 | Agentic RAG 与多跳取证 | [S2G-RAG: Structured Sufficiency and Gap Judging for Iterative Retrieval-Augmented QA](https://arxiv.org/abs/2604.23783) | 写报告先列缺哪几条材料，定向补查后只抄关键句进笔记 | 逻辑清爽、即插即用的多跳迭代控制闭环，虽无范式颠覆但工程品味在线。 |
| 77 | #064 | **B** | **11** | 3 | 4 | 4 | ICLR 2026 | 认识边界与验证抗噪 | [LUMINA: Detecting Hallucinations in RAG System with Context-Knowledge Signals](https://arxiv.org/abs/2509.21875) | 换随机假书测它看没看资料，逐层探查它是否靠背诵抢答 | 干净克制的白盒幻觉探针，双信号直觉优美，但问题设定仍在既有赛道内。 |
| 78 | #075 | **B** | **11** | 3 | 4 | 4 | NeurIPS 2026 | 跨面与多源路由 | [AERO: Adaptive Ensemble-Disagreement Routing for Oracle Feedback in Sample-Efficient Online RLHF](https://arxiv.org/abs/2611.10750) | 评审团意见一致直接给分，吵翻天的疑难题再请大专家裁决。 | 在线RLHF省裁判预算的干净解法，集成共识分流逻辑与图示俱佳。 |
| 79 | #171 | **B** | **11** | 3 | 4 | 4 | arXiv 前沿 2024 | 表格×图×文档协同 | [Graph Retrieval-Augmented Generation: A Survey](https://arxiv.org/abs/2408.08921) | 把图谱RAG梳成建图、分级查图、转格式再生成三阶段。 | 结构正交、图元清晰的教科书式早期综述，主图极具分类导航价值。 |
| 80 | #168 | **B** | **10** | 3 | 4 | 3 | arXiv 前沿 2025 | Agentic RAG 与多跳取证 | [General Agentic Memory Via Deep Research](https://arxiv.org/abs/2511.18423) | 离线只留薄目录和无损原稿，遇题时按目录去原件现查现拼 | JIT式检索记忆思路顺畅，但原创度不及先驱且主图出现离谱英文错词。 |
| 81 | #166 | **B** | **10** | 3 | 4 | 3 | arXiv 前沿 2025 | 表格×图×文档协同 | [E^2GraphRAG: Advancing the Empirical Pareto Frontier in Efficiency and Effectiveness for Graph-based RAG](https://arxiv.org/abs/2505.24226) | 大模型只做摘要树管全局，轻量工具抽实体加双向索引提速 | 以轻量 NLP 替换重型 LLM 抽图思路朴素管用，但偏工程减负而非范式创新。 |
| 82 | #066 | **B** | **10** | 3 | 4 | 3 | ICLR 2026 | Agentic RAG 与多跳取证 | [MC-Search: Evaluating and Enhancing Multimodal Agentic Search with Structured Long Reasoning Chains](https://arxiv.org/abs/2603.00873) | 删去冗余步骤建标准图文检索链，逐跳考核规划并照链教学。 | 扎实的多模态长链过程评测与对齐微调工作，逻辑完整但图面信息偏密集。 |
| 83 | #079 | **B** | **10** | 3 | 4 | 3 | EMNLP 2026 | 表格×图×文档协同 | [Replacing Training with Memory: Listwise Selection for Text-to-SQL](https://arxiv.org/abs/2609.00834) | 不微调硬背题感，改带错题判卷提纲并打乱候选顺序交叉打分 | 以显式错题记忆替微调、排列聚合消偏思路利落，主图略偏概念化漏画半边机制。 |
| 84 | #102 | **B** | **10** | 3 | 4 | 3 | ACL 2026 | 跨面与多源路由 | [LogosKG: Hardware-Optimized Scalable and Interpretable Knowledge Graph Retrieval](https://arxiv.org/abs/2604.18913) | 把图谱化为矩阵连乘算多跳，大图则按度切块加缓存并行。 | 硬核务实的KG检索系统加速方案，线性代数加分片机制扎实但图面略密。 |
| 85 | #090 | **B** | **10** | 3 | 3 | 4 | ICLR 2026 | 表格×图×文档协同 | [G-reasoner: Foundation Models for Unified Reasoning over Graph-structured Knowledge](https://arxiv.org/abs/2509.24276) | 把异构图统一装进四层书架，交图基础模型理清再喂大模型。 | GraphRAG大一统尝试，视觉清晰，但仍属重训练整合而非范式破局。 |
| 86 | #045 | **B** | **10** | 3 | 3 | 4 | SIGIR 2026 | 跨面与多源路由 | [When to Retrieve During Reasoning: Adaptive Retrieval for Large Reasoning Models](https://arxiv.org/abs/2604.26649) | 长推理走到不确定步骤才暂停查一次资料，不盲目频查。 | 大推理模型动态检索的扎实工程适配，主图叙事克制清晰，方法本身创新偏温和。 |
| 87 | #073 | **B** | **10** | 3 | 3 | 4 | ICML 2026 | 表格×图×文档协同 | [Searching for Synergy in Shared Workspace Human-AI Collaboration](https://arxiv.org/abs/2606.18413) | 团队协作光拉人进群会帮倒忙，需靠共享白板与专人把关。 | 泳道对比图极直观，但以模拟人类验证“有审批流程更稳”结论偏常识且效度存疑。 |
| 88 | #118 | **B** | **10** | 3 | 3 | 4 | NeurIPS 2026 | 多智能体与工具编排 | [IntentLens: Grounding Underspecified Multimodal Queries for Recommendation via Tool-Augmented Reasoning](https://arxiv.org/abs/2611.11346) | 先看图翻旧账把模糊需求写清，再给商品补属性交双塔快排 | 解耦意图锚定与双塔快排工程巧妙且配图精致，但动机偏常规组合。 |
| 89 | #022 | **B** | **10** | 3 | 3 | 4 | EMNLP 2026 | 跨面与多源路由 | [Learning What to Retain: Gated-Memory Routing for Efficient Collaboration in Multi-Agent LLM Systems](https://arxiv.org/abs/2609.00237) | 给多智能体配记事本，靠读写门滤废话并够料即停 | 状态压缩直觉合理且架构图整洁，但五路可学习门控偏工程组合。 |
| 90 | #049 | **B** | **10** | 3 | 3 | 4 | EMNLP 2026 | 表格×图×文档协同 | [BIRD-History: A Benchmark for History-Driven Text-to-SQL with Fine-Grained Knowledge Annotations](https://arxiv.org/abs/2608.29345) | 从历史SQL拆出业务口径改写考题，配自动质检返工建库。 | 务实扎实的企业SQL日志评测基准，数据质检闭环清晰，但方法侧创新较常规。 |
| 91 | #122 | **B** | **10** | 3 | 3 | 4 | ACL 2026 | 认识边界与验证抗噪 | [Retrieved But Not Reliable: A Survey on Attacks, and Defenses in Retrieval-Augmented Generation](https://arxiv.org/abs/2608.24977) | 按准确、隐私、公平三类威胁归档RAG攻击，沿流程布防。 | 脉络清楚的RAG安全分类综述，三栏攻击用例图直观好读，创新性常规。 |
| 92 | #137 | **B** | **9** | 4 | 3 | 2 | WWW 2026 | 记忆路由与上下文控制 | [Inference Cost Attacks for Retrieval-Augmented Large Language Models](https://arxiv.org/abs/2606.02643) | 往公开知识库藏绕弯或矛盾诱饵，偷耗模型算力却不改对错。 | 外部语料投毒耗费算力的威胁视角极佳，但方法包装繁复且主图严重过载。 |
| 93 | #132 | **B** | **9** | 4 | 3 | 2 | EMNLP 2026 | Agentic RAG 与多跳取证 | [Intrinsic Attention as Navigator: A Non-Generative Retrieval Method for Multi-Hop Queries](https://arxiv.org/abs/2611.18617) | 不写中间草稿，顺编码器注意力抓线索并扣掉已找信息导向下跳 | 非生成多跳导航脑洞可贵，但落地落入特定层启发式搜索且图面杂乱。 |
| 94 | #143 | **B** | **9** | 4 | 3 | 2 | SIGIR 2026 | Agentic RAG 与多跳取证 | [LLM-Oriented Information Retrieval: A Denoising-First Perspective](https://arxiv.org/abs/2605.00505) | 搜给人看重查全，喂模型看怕分心，全链路改以去噪为核心 | 立场鲜明的IR转型观点文，可惜分类边界泛化且主图退化为黑白文献表。 |
| 95 | #164 | **B** | **9** | 3 | 4 | 2 | arXiv 前沿 2025 | 跨面与多源路由 | [Agent KB: Leveraging Cross-Domain Experience for Agentic Problem Solving](https://arxiv.org/abs/2507.06229) | 建跨团队错题排雷本，开干前查流程、出错查修法、冲突拒用 | 跨框架经验复用与分歧门控思路实用，但主图过于花哨且未能画清架构。 |
| 96 | #167 | **B** | **9** | 3 | 3 | 3 | arXiv 前沿 2023 | 记忆路由与上下文控制 | [Think-in-Memory: Recalling and Post-thinking Enable LLMs with Long-Term Memory](https://arxiv.org/abs/2311.08719) | 聊完记下心得归档，下次直接翻笔记省去重读对话再推理 | 早期“存思考而非存原话”的朴素尝试，思路直观但维护机制与图示偏粗糙。 |
| 97 | #017 | **B** | **9** | 3 | 3 | 3 | ICML 2026 | 跨面与多源路由 | [Agent0-VL: Exploring Self-Evolving Agent for Tool-Integrated Vision-Language Reasoning](https://arxiv.org/abs/2511.19900) | 做题与批改作业都用草稿和工具验算，再拿结果自我强化。 | “让裁判也用工具验算”切口实用，但偏重多权重 RL 管线、框架创新有限。 |
| 98 | #043 | **B** | **9** | 3 | 3 | 3 | ACL 2026 | 记忆路由与上下文控制 | [From Recall to Forgetting: Benchmarking Long-Term Memory for Personalized Agents](https://arxiv.org/abs/2604.20006) | 不只考管家记不记得旧账，还扣分惩罚把过期习惯当真的行为 | 遗忘惩罚指标切点务实，但数据合成管线偏常规模板，整体中规中矩。 |
| 99 | #108 | **B** | **9** | 3 | 3 | 3 | ICLR 2026 | Agentic RAG 与多跳取证 | [HiPRAG: Hierarchical Process Rewards for Efficient Agentic Retrieval Augmented Generation](https://arxiv.org/abs/2510.07794) | 事后逐步复盘：搜了的撤资料重考防白搜，没搜的查有否胡说 | 标准合格的RL过程奖励改进，治过搜思路成立但训练判别开销不小。 |
| 100 | #083 | **B** | **9** | 3 | 3 | 3 | ACL 2026 | 记忆路由与上下文控制 | [From Storage to Experience: A Survey on the Evolution of LLM Agent Memory Mechanisms](https://arxiv.org/abs/2605.06716) | 将智能体记忆演进理成记原账、写复盘、提经验三阶递进 | 框架工整的常规记忆综述，三阶主线清楚但子分类轴偏杂、总图过密。 |
| 101 | #052 | **B** | **9** | 3 | 3 | 3 | NeurIPS 2026 | 多智能体与工具编排 | [ToolSearcher: Optimizing Tool Selection at Scale via Reinforcement Learning](https://arxiv.org/abs/2609.30906) | 按类目翻大工具箱，只在首次找到目标工具那步给学徒记功 | 扎实的RL工具搜索工程解法，模块闭环严谨但缺乏跳出套路的范式惊喜。 |
| 102 | #015 | **B** | **9** | 3 | 3 | 3 | NeurIPS 2025 | 记忆路由与上下文控制 | [A-MEM: Agentic Memory for LLM Agents](https://arxiv.org/abs/2502.12110) | 学卡片盒记笔记，新卡自动关联旧卡并顺手改写旧卡标签。 | 卡片盒动态演化立意讨巧，但底层偏多步提示工程且图示解释力一般。 |
| 103 | #016 | **B** | **9** | 3 | 3 | 3 | ACL 2026 | 表格×图×文档协同 | [Is GraphRAG Needed? From Basic RAG to Graph-/Agentic Solutions with Context Optimization](https://arxiv.org/abs/2606.25656) | 同一道药理题，分别用文档、图谱与工具试做并横评 | 务实的工业选型横评，但方法创新与主图信息量均偏平淡，属稳健常规作。 |
| 104 | #025 | **B** | **9** | 3 | 3 | 3 | NAACL 2025 | 跨面与多源路由 | [Hello Again! LLM-powered Personalized Agent for Long-term Dialogue](https://arxiv.org/abs/2406.05925) | 聊天前先翻记事本查旧事与双方爱好，再拼成回复。 | 典型常规基线框架：需求真实、组件齐全，但缺破局洞察与极简机制提炼。 |
| 105 | #062 | **B** | **9** | 3 | 3 | 3 | KDD 2026 | 跨面与多源路由 | [When Retrieval Helps: Selective Retrieval for Single-Turn Mental-Health QA](https://arxiv.org/abs/2609.03454) | 先闭卷写初稿，按安全与需求打分决定是否查手册重写。 | 验证了敏感场景盲目检索的负迁移，但方法为常规微调加规则门控组合。 |
| 106 | #065 | **B** | **9** | 3 | 3 | 3 | NAACL 2025 | 跨面与多源路由 | [MixLLM: Dynamic Routing in Mixed Large Language Models](https://arxiv.org/abs/2502.18482) | 按标签预估各模型质量花费与耗时，动态挑最优并持续学。 | 贴近线上部署约束的扎实路由方案，但构思与系统管线皆属标准常规水平。 |
| 107 | #067 | **B** | **9** | 3 | 3 | 3 | ACL 2026 | 表格×图×文档协同 | [Query-Efficient Agentic Graph Extraction Attacks on GraphRAG Systems](https://arxiv.org/abs/2601.14662) | 间谍带笔记专挑盲区套话，先记线索再筛假情报拼出隐藏地图 | 受限预算窃取GraphRAG的务实安全工作，机制与图示均属合格顶会基准线。 |
| 108 | #082 | **B** | **9** | 3 | 3 | 3 | ACL 2025 | 表格×图×文档协同 | [HELIOS: Harmonizing Early Fusion, Late Fusion, and LLM Reasoning for Multi-Granular Table-Text Retrieval](https://arxiv.org/abs/2603.02248) | 先找表与文的精准配对边，再按问题顺藤摸瓜扩成小星图 | 中规中矩的表文融合多段管线，设计扎实克制但缺乏范式级突破。 |
| 109 | #088 | **B** | **9** | 3 | 3 | 3 | NeurIPS 2026 | 记忆路由与上下文控制 | [RL-Guided Temporal Localization for Dual-Channel Retrieval in Long-Horizon Agent Memory](https://arxiv.org/abs/2610.23598) | 找某天聚餐先圈定大致日期段，再与按内容搜的结果合并排序 | 痛点切口准确的时序双通道检索，但核心靠四项GRPO奖励堆砌，属标准顶会作。 |
| 110 | #094 | **B** | **9** | 3 | 3 | 3 | ACL 2026 | 多智能体与工具编排 | [ToolOmni: Enabling Open-World Tool Use via Agentic learning with Proactive Retrieval and Grounded Execution](https://arxiv.org/abs/2604.13787) | 先让助手多轮搜齐工具再调用答题，训强化时两阶段分开打分 | 检索与执行两段解耦配多目标 GRPO 工程扎实，属标准合格顶会范式。 |
| 111 | #105 | **B** | **9** | 3 | 3 | 3 | SIGIR 2026 | Agentic RAG 与多跳取证 | [STRIDE: Strategic Iterative Decision-Making for Retrieval-Augmented Multi-Hop Question Answering](https://arxiv.org/abs/2604.17405) | 先拟抽象办事大纲，再按依赖并行派发查询并分工抽推。 | 清晰规整的多跳分层管线与示例图，但角色拆得偏细、未跳出既有规划框架。 |
| 112 | #113 | **B** | **9** | 3 | 3 | 3 | EMNLP 2026 | 记忆路由与上下文控制 | [Continual Graph Memory for Adaptive Recommendation under Intent Drift](https://arxiv.org/abs/2609.04651) | 长期图谱经质检慢更，近期踩坑记入小本本快速提醒重排。 | 冻结参数读写双图记忆思路务实，但创新力度常规且主图有模块重复疏漏。 |
| 113 | #007 | **C** | **8** | 3 | 3 | 2 | ICLR 2025 | 跨面与多源路由 | [OpenHands: An Open Platform for AI Software Developers as Generalist Agents](https://arxiv.org/abs/2407.16741) | 给AI配沙盒IDE、终端与浏览器，按人类程序员方式评测 | 高影响力开源工程与评测底座，但科研方法洞察有限且主图仅靠截图撑场。 |
| 114 | #042 | **C** | **8** | 3 | 3 | 2 | CIKM/WSDM/TACL 2024 | 跨面与多源路由 | [GroupChat-Bench: Benchmarking LLM Agents on Long-Term Understanding of Realistic Group Chats](https://arxiv.org/abs/2406.13144) | 借多季情景喜剧台词考群聊记忆，换人名防模型背剧作弊。 | 场景切口尚可但仍偏常规造数管线，主图文字过密且遗漏关键去泄漏设计。 |
| 115 | #026 | **C** | **8** | 3 | 3 | 2 | ICLR 2026 | 记忆路由与上下文控制 | [REMem: Reasoning with Episodic Memory in Language Agent](https://arxiv.org/abs/2602.13530) | 离线把经历建成时间记忆图，提问时让代理调工具翻图。 | 切分回忆与推理较清晰，但方法仍属图记忆套路且主图沦为刷榜柱状图。 |
| 116 | #068 | **C** | **8** | 3 | 3 | 2 | ICML 2026 | 记忆路由与上下文控制 | [Memory is Reconstructed, Not Retrieved: Graph Memory for LLM Agents](https://arxiv.org/abs/2606.06036) | 按线索与标签卡片盒边想边翻找，顺手剪掉无关岔路 | 包装略大于实质的动态图记忆方案，流程常规且主图微缩过密，借鉴度一般。 |
| 117 | #085 | **C** | **8** | 3 | 3 | 2 | ICLR 2026 | 记忆路由与上下文控制 | [Exploratory Memory-Augmented LLM Agent via Hybrid On- and Off-Policy Optimization](https://arxiv.org/abs/2602.23008) | 先借错题本试错破局，再靠混合RL练成不看本的肌肉记忆。 | 借记忆破RL探索僵局思路务实，但代表图仅画基线卡死、难窥方法核心架构。 |
| 118 | #140 | **C** | **8** | 3 | 3 | 2 | ACL 2026 | 多智能体与工具编排 | [AutoPKG: An Automated Framework for Dynamic E-commerce Product-Attribute Knowledge Graph Construction](https://arxiv.org/abs/2604.16950) | 像电商商品编目线：定类目表头、抽图文值、总编归一入库 | 线上商业收益扎实的应用系统，但科学新意有限且架构图过载拥挤。 |
| 119 | #033 | **C** | **8** | 3 | 3 | 2 | EMNLP 2026 | Agentic RAG 与多跳取证 | [A Tree-based RAG Framework for Evidence-Intensive QA via Adaptive Planning and Topology-Aware Evidence Gathering](https://arxiv.org/abs/2609.04981) | 按树形边拆边查，借用兄弟答案并把同类小题打包批答。 | 树形RAG的常规工程精修，批处理有小巧思，但模块与图示均显繁冗拥挤。 |
| 120 | #035 | **C** | **8** | 3 | 3 | 2 | EMNLP 2023 | 跨面与多源路由 | [Conversation Chronicles: Towards Diverse Temporal and Relational Dynamics in Multi-Session Conversations](https://arxiv.org/abs/2310.13420) | 先把旧聊天压成摘要，再拼人物关系和时间间隔标签续聊 | 常规长对话数据与小模型基线，架构图过度简略且数据流向不够严谨。 |
| 121 | #039 | **C** | **8** | 3 | 3 | 2 | ACL 2026 | 跨面与多源路由 | [MTRouter: Cost-Aware Multi-Turn LLM Routing with History-Model Joint Embeddings](https://arxiv.org/abs/2604.23530) | 拼合对话历史与模型档案，靠回归网络估收益来选模型。 | 常规多轮路由回归方案，主图缺推理决策与成本环节且有拼写失误。 |
| 122 | #041 | **C** | **8** | 3 | 3 | 2 | KDD 2026 | 表格×图×文档协同 | [Toward Agentic Retrieval-Augmented Generation for Enterprise Retail Workflows over Heterogeneous Data Sources](https://arxiv.org/abs/2610.25096) | 先造模拟商城单表原子题，再按实体和答案递归拼成多跳题。 | 面向零售异构场景的务实评测基准，但合成套路偏常规且主图过度拥挤。 |
| 123 | #081 | **C** | **8** | 3 | 3 | 2 | WWW 2026 | Agentic RAG 与多跳取证 | [TRACE: Trajectory-Aware Comprehensive Evaluation for Deep Research Agents](https://arxiv.org/abs/2602.21230) | 除给解题过程多维打分外，还分级给提示测其潜能底线。 | 最小提示潜能评测有巧思，但指标堆砌过重且主图严重过载，叙事效率偏低。 |
| 124 | #092 | **C** | **8** | 3 | 3 | 2 | ACL 2026 | 记忆路由与上下文控制 | [Lightweight LLM Agent Memory with Small Language Models](https://arxiv.org/abs/2604.07798) | 前台派小助理速查短中期笔记，后台夜间由大管家整理图谱 | 务实但常规的小模型记忆工程管线，架构图数据流闭环有疏漏，需引以为戒。 |
| 125 | #123 | **C** | **8** | 3 | 3 | 2 | ACL 2026 | 认识边界与验证抗噪 | [LeakDojo: Decoding the Leakage Threats of RAG Systems](https://arxiv.org/abs/2605.05818) | 把套库拆成检索覆盖与诱导照搬两步，做控制变量评测。 | 忠实度与泄露权衡的实证发现有价值，但架构图冗余且漏画防御模块。 |
| 126 | #151 | **C** | **8** | 3 | 3 | 2 | SIGIR 2026 | 认识边界与验证抗噪 | [Exploring Knowledge Conflicts for Faithful LLM Reasoning: Benchmark and Method](https://arxiv.org/abs/2604.11209) | 把文本或图谱一方改错造冲突题，让模型两步解释答题 | 跨源知识冲突方向切题，但合成无溯源冲突略显理想化且主图冗长多拼写错。 |
| 127 | #152 | **C** | **8** | 3 | 3 | 2 | AAAI 2026 | 认识边界与验证抗噪 | [Faithful in Steps: Improving Generalization and Citation in RAG via Query Decomposition](https://arxiv.org/abs/2611.15538) | 把多跳难题拆成原子小题各自精排证据，防漏线索防引错图 | 中规中矩的分解重排改进，微调拆题泛化发现可取，但主图制作粗糙。 |
| 128 | #023 | **C** | **8** | 2 | 3 | 3 | NeurIPS 2025 | 跨面与多源路由 | [ContextAgent: Context-Aware Proactive LLM Agents with Open-World Sensory Perceptions](https://arxiv.org/abs/2505.14668) | 像随身助理看穿戴画面猜意图，未等开口就主动调工具帮忙 | 典型A+B场景嫁接与基准扩充，方法缺硬核机制，架构图偏宣讲风。 |
| 129 | #098 | **C** | **8** | 2 | 2 | 4 | NeurIPS 2026 | 认识边界与验证抗噪 | [Mitigating Knowledge Conflicts in Retrieval-Augmented Generation via Inference-Time Representation Editing](https://arxiv.org/abs/2612.01132) | 算答对答错的隐空间差向量，推理时给表征统一硬推一把。 | 图面干净但立意流于激活编辑跟风嫁接，无条件全局平移逻辑偏脆。 |
| 130 | #084 | **C** | **7** | 3 | 2 | 2 | ICLR 2026 | 跨面与多源路由 | [Evoking User Memory: Personalizing LLM via Recollection-Familiarity Adaptive Retrieval](https://arxiv.org/abs/2603.09250) | 眼熟的直接查前几条，眼生的拿聚类质心和问题硬混再多搜几轮 | 认知理论包装盖过算法实质，落地沦为多超参启发式扩展且图面拥挤。 |
| 131 | #099 | **C** | **7** | 3 | 2 | 2 | NeurIPS 2026 | 跨面与多源路由 | [AIM: Adaptive Interaction in Multi-Agent Debate for Multimodal LLM Inference](https://arxiv.org/abs/2611.08950) | 先让基础模型自查缺啥证据，再按多道阈值筛模态后开辩论。 | 多模态辩论传切片思路可行，但前置自省与多层剪枝过于繁琐僵硬。 |
| 132 | #103 | **C** | **7** | 3 | 2 | 2 | EMNLP 2026 | 表格×图×文档协同 | [Graph Topology Meets Energy-Driven Pathfinding: Preserving Contextual Consistency in Retrieval-Augmented Generation](https://arxiv.org/abs/2610.29933) | 偏术语包装拼装：切句建三边图、跑扩散剪枝再拼回提示 | 痛点诊断尚可，但方法与主图均犯了硬套物理术语和过度堆砌模块的大忌。 |
| 133 | #121 | **C** | **7** | 3 | 2 | 2 | ACL 2026 | 认识边界与验证抗噪 | [Evidence-Aligned Entity Verification for Hallucination Detection in Retrieval-Augmented Generation](https://arxiv.org/abs/2609.08267) | 算多组实体证据匹配分，再涂改证据测波动，汇总喂分类器。 | 过度符号化与手工特征堆砌的典型：概念包装重、架构图晦涩，因果简明度不足。 |
| 134 | #141 | **C** | **7** | 3 | 2 | 2 | NeurIPS 2026 | 记忆路由与上下文控制 | [MMGraph-Agent: Agentic Multimodal RAG via Cache-Inspired Multimodal Knowledge HyperGraphs](https://arxiv.org/abs/2611.10657) | 偏工程拼装，捆绑本地多模态超图、缓存截断与GRPO路由。 | 顶会主会但仍属热门模块大拼盘，图面元素过度拥挤且组件间缺乏因果紧耦合。 |
| 135 | #046 | **C** | **7** | 2 | 3 | 2 | ACL 2026 | 多智能体与工具编排 | [LegalGraphRAG: Multi-Agent Graph Retrieval-Augmented Generation for Reliable Legal Reasoning](https://arxiv.org/abs/2605.28120) | 按法条案例分层建图，再派查证、审计、裁决三角色流水线 | 典型领域套壳 GraphRAG 加三角色流水线，主图粗糙多错词应避坑。 |
| 136 | #054 | **C** | **7** | 2 | 3 | 2 | SIGIR 2026 | 跨面与多源路由 | [RoTRAG: Rule of Thumb Reasoning for Conversation Harm Detection with Retrieval-Augmented Generation](https://arxiv.org/abs/2604.17301) | 筛出敏感轮次后查道德经验手册记笔记，再综合评定伤害。 | 典型“RAG+门控路由”垂直场景嫁接，提示词流水线偏重、架构图欠精炼。 |
| 137 | #076 | **C** | **7** | 2 | 3 | 2 | NeurIPS 2026 | 跨面与多源路由 | [Learning When to Collaborate: Selective Multi-Agent Medical Reasoning via Uncertainty-Aware Routing](https://arxiv.org/abs/2610.33544) | 首诊医生有把握就直接开方，拿不准才拉专科组会诊讨论 | 朴素分流想法被过度重型训练与花哨多智能体叙事淹没，警惕堆料式包装。 |
| 138 | #091 | **C** | **7** | 2 | 3 | 2 | ACL 2026 | 表格×图×文档协同 | [APEX-MEM: Agentic Semi-Structured Memory with Temporal Reasoning for Long-Term Conversational AI](https://arxiv.org/abs/2604.14362) | 偏工程拼装：只增不删存图账本，查询时调四工具对账 | 典型的热门记忆赛道工程拼装，图面粗糙且未直观呈现时序冲突消解核心。 |
| 139 | #093 | **C** | **7** | 2 | 3 | 2 | ACL 2026 | 记忆路由与上下文控制 | [MemoPhishAgent: Memory-Augmented Multi-Modal LLM Agent for Phishing URL Detection](https://arxiv.org/abs/2602.21394) | 配齐网页截屏与搜索工具排查可疑链接，并记下历史套路复用。 | 务实的垂类工程应用而非方法创新，架构图沦为无连线的四栏产品功能简介。 |
| 140 | #111 | **C** | **7** | 2 | 3 | 2 | EMNLP 2026 | 记忆路由与上下文控制 | [APDMem: Agent-Controlled Progressive Disclosure for Query-Adaptive Long-Term Memory](https://arxiv.org/abs/2610.02472) | 查档案先翻摘要目录，不够再层层挖原聊天记录并理成笔记。 | 旧瓶装新酒的分层记忆多工具流水线，工程偏重且主图塞满小字。 |
| 141 | #116 | **C** | **7** | 2 | 3 | 2 | WWW 2026 | 认识边界与验证抗噪 | [ES-MemEval: Benchmarking Conversational Agents on Personalized Long-Term Emotional Support](https://arxiv.org/abs/2602.01885) | 把长对话记忆五项常规考题搬进长期情感陪聊场景 | 情感支持垂域迁移型基准，样题深度不及宣称且主图退化为纯文本表。 |
| 142 | #127 | **C** | **7** | 2 | 3 | 2 | ACL 2026 | Agentic RAG 与多跳取证 | [AgentGL: Towards Agentic Graph Learning with LLMs via Reinforcement Learning](https://arxiv.org/abs/2604.05846) | 把搜索RL移植到图上：先奖多搜学工具，再换奖励刹过搜 | 典型的热门搜索RL嫁接图场景加两阶段补丁调参，主图严重堆砌不可直读。 |
| 143 | #048 | **C** | **7** | 2 | 2 | 3 | ACL 2026 | 跨面与多源路由 | [CORAL: Adaptive Retrieval Loop for Culturally-Aligned Multilingual RAG](https://arxiv.org/abs/2604.25676) | 先挑语种资料库查书，四维打分觉得不够就换库改写重查 | 典型热点闭环模板跨场景套壳，依赖黑盒打分且图面出现拼写硬伤。 |
| 144 | #080 | **C** | **7** | 2 | 2 | 3 | SIGIR 2026 | Agentic RAG 与多跳取证 | [Personalized Deep Research: A User-Centric Framework, Dataset, and Hybrid Evaluation for Knowledge Discovery](https://arxiv.org/abs/2605.10530) | 偏工程流水线：抽画像→拆问题→私公双搜→写定制报告 | 热点拼装式多阶段 Agent 流水线，图尚工整但缺核心方法壁垒，应避坑。 |
| 145 | #173 | **C** | **7** | 1 | 2 | 4 | arXiv 前沿 2024 | 跨面与多源路由 | [AgentLite: A Lightweight Library for Building and Advancing Task-Oriented LLM Agent System](https://arxiv.org/abs/2402.15538) | 纯工程库封装：统一单代理四件套，再由经理打包派子任务。 | 架构图绘制清爽克制，但全文本质是轻量工程库说明，缺乏科研方法创新。 |
| 146 | #172 | **C** | **6** | 3 | 2 | 1 | arXiv 前沿 2023 | 跨面与多源路由 | [RET-LLM: Towards a General Read-Write Memory for Large Language Models](https://arxiv.org/abs/2305.14322) | 给模型外挂三元组记事本，收到陈述就写入、遇提问就翻查 | 早期概念探索但包装大于实质，图面沦为三盒黑箱，缺乏严谨机制与实证支撑。 |
| 147 | #070 | **C** | **6** | 3 | 2 | 1 | ICML 2026 | 记忆路由与上下文控制 | [SafeHarbor: Defining Precise Decision Boundaries via Hierarchical Memory-Augmented Guardrail for LLM Agent Safety](https://arxiv.org/abs/2605.05704) | 偏工程拼装：堆对抗规则树、豁免库、分类器和快慢双路由 | 模块堆砌失控且摘要“免训练”与图内训 MLP 自相矛盾，图面亦失格。 |
| 148 | #146 | **C** | **6** | 3 | 2 | 1 | EMNLP 2026 | 多智能体与工具编排 | [Can LLM Annotators Match Human Consistency? Benchmarking Human Agreement and Optimizing Multi-Agent with Contrastive Knowledge](https://arxiv.org/abs/2610.32415) | 多人标注测分歧配多代理改提示词，方法偏通用提示工程拼装。 | 多人分歧标注基准有一定价值，但配套多代理方法空泛且主图毫无干货。 |
| 149 | #149 | **C** | **6** | 2 | 3 | 1 | EMNLP 2026 | 表格×图×文档协同 | [Cognition on Graph: Navigating Massive Knowledge Space via Cognitive Cycles and Bidirectional Graph-Text Synergy](https://arxiv.org/abs/2609.12791) | 拟计划同步查图谱和文本，不够就记笔记换词再查下一轮。 | 宏大命名包装常规提示循环，主图堆满案例文字墙成信息传递灾难，应避坑。 |
| 150 | #174 | **C** | **6** | 2 | 2 | 2 | arXiv 前沿 2024 | 跨面与多源路由 | [AI PERSONA: Towards Life-long Personalization of LLMs](https://arxiv.org/abs/2412.13103) | 偏GPT套娃造数：先编人设场景写死问句，再润色去生硬。 | 避坑样例：宏大叙事大于实质创新，主图暴露为卡通堆砌的GPT连环造数流。 |
| 151 | #109 | **C** | **6** | 2 | 2 | 2 | ICML 2026 | 记忆路由与上下文控制 | [SE-GA: Memory-Augmented Self-Evolution for GUI Agents](https://arxiv.org/abs/2605.16883) | 偏工程拼装，强行打包三类记忆、盲逛录屏与多阶自训管线。 | 典型热门技术全家桶拼盘：模块冗余、图面花哨且细节粗糙，应警惕此类堆料。 |
| 152 | #069 | **C** | **6** | 2 | 2 | 2 | ACL 2026 | 记忆路由与上下文控制 | [BMAM: Brain-inspired Multi-Agent Memory Framework](https://arxiv.org/abs/2601.20465) | 偏工程拼装，强行给常见记忆组件冠以脑区智能体名号堆叠。 | 典型脑科学隐喻+多智能体概念堆砌，图面沦为静态盒墙，应警惕此类包装陷阱。 |
| 153 | #074 | **C** | **6** | 2 | 2 | 2 | KDD 2026 | Agentic RAG 与多跳取证 | [AgentWorld: Personality-Aware Reliability Evaluation for Agentic Information Retrieval](https://arxiv.org/abs/2608.24076) | 大而全评测平台拼装：硬塞人格模拟、多指标与六种导出。 | 应避坑的过度工程化案例：概念堆砌远超验证规模，架构图极度臃肿。 |
| 154 | #024 | **C** | **6** | 2 | 2 | 2 | ICLR 2025 | 跨面与多源路由 | [From Commands to Prompts: LLM-based Semantic File System for AIOS](https://arxiv.org/abs/2410.11843) | 偏工程拼装，用向量库检索与LLM套壳假装语义文件系统 | 典型概念套壳与工程拼装，OS术语包装掩盖不了底层普通RAG本质。 |
| 155 | #032 | **C** | **6** | 2 | 2 | 2 | EMNLP 2026 | 认识边界与验证抗噪 | [Hallucination-Aware Multi-Agent RAG via Internal Attention Rewards](https://arxiv.org/abs/2610.35056) | 偏拼装：给多智能体 RAG 奖励外挂注意力幻觉打分器 | 多模块套壳嫁接典型，跨域探针假设脆弱且图面繁杂，应避坑此类堆砌。 |
| 156 | #053 | **C** | **6** | 2 | 2 | 2 | ACL 2026 | 认识边界与验证抗噪 | [Decoupling Semantics and Logic: A Training-Free Coarse-to-Fine Pipeline for Video Retrieval-Augmented Generation](https://arxiv.org/abs/2606.07924) | 偏竞赛工程拼装：粗排避开噪点，精排重融并用规则卡格式。 | 典型比赛系统工程堆料与术语过度包装，应避坑生造缩写和白皮书式框图。 |
| 157 | #058 | **C** | **6** | 2 | 2 | 2 | ACL 2026 | 多智能体与工具编排 | [SEMA-RAG: A Self-Evolving Multi-Agent Retrieval-Augmented Generation Framework for Medical Reasoning](https://arxiv.org/abs/2605.17101) | 偏工程拼装：把拆题、循环改写检索、裁决包装成三智能体 | 概念包装远大于实质，冻结检索循环硬套自演化与卡通贴图，应避坑。 |
| 158 | #100 | **C** | **6** | 2 | 2 | 2 | ACL 2026 | 表格×图×文档协同 | [SCAIR: Schema-Conditioned Agentic Iterative Reasoning for Enterprise Knowledge Graphs](https://arxiv.org/abs/2607.22571) | 查企业图谱前把Schema说明书塞进提示词，属常规补丁 | 把老生常谈的Schema提示工程包装成新框架，图面空洞，缺乏核心方法壁垒。 |
| 159 | #101 | **C** | **6** | 2 | 2 | 2 | ACL 2026 | 记忆路由与上下文控制 | [Memory-Augmented LLM-based Multi-Agent System for Automated Feature Generation on Tabular Data](https://arxiv.org/abs/2604.20261) | 偏弱耦合拼装：派多智能体试写特征并塞入四种记忆模块。 | 典型热门概念往应用任务硬套，多记忆堆砌且架构图存在前后模块脱节。 |
| 160 | #125 | **C** | **6** | 2 | 2 | 2 | ACL 2026 | 记忆路由与上下文控制 | [Evo-Attacker: Memory-Augmented Reinforcement Learning for Long-Horizon Tool Attacks on LLM-MAS](https://arxiv.org/abs/2605.25389) | 偏套路嫁接：用历史经验库配强化学习挑时机篡改工具返回。 | 记忆与 GRPO 拼装做工具攻击的跟风之作，架构图堆砌符号与装饰负担过重。 |
| 161 | #129 | **C** | **6** | 2 | 2 | 2 | EMNLP 2026 | 认识边界与验证抗噪 | [TRIO: Task Refinement with Individual Optimization for Retrieval-Augmented Generation](https://arxiv.org/abs/2611.02810) | 偏工程拼装，拆出改写裁判作答三模型各写奖励分别微调。 | 泛泛动机配三模型分治拼装，卡通化图面与脱节奖励设计是典型反面教材。 |
| 162 | #135 | **C** | **6** | 2 | 2 | 2 | KDD 2026 | 多智能体与工具编排 | [Multi-Agent Collaborative Reasoning with Tool-Augmented Evidence for Urban Region Profiling](https://arxiv.org/abs/2607.13558) | 偏工程拼装：四模态智能体训GRPO后互相辩论猜GDP。 | 热门智能体与GRPO硬套城市回归的堆料文，因果薄弱且主图杂乱。 |
| 163 | #136 | **C** | **6** | 2 | 2 | 2 | WWW 2026 | 表格×图×文档协同 | [A Unified Framework for Context-Aware and Relation-Aware Graph Retrieval-Augmented Generation](https://arxiv.org/abs/2606.18075) | 偏工程拼装，缺乏直观类比：实体图与块图硬拼再套聚类摘要 | 典型“既要又要”式GraphRAG多组件缝合怪，逻辑拼凑且主图细节粗糙。 |
| 164 | #159 | **C** | **5** | 2 | 2 | 1 | arXiv 前沿 2025 | Agentic RAG 与多跳取证 | [Agentic Retrieval-Augmented Generation: A Survey on Agentic RAG](https://arxiv.org/abs/2501.09136) | 偏概念清单拼盘，将热门代理模式与开源框架罗列汇总。 | 抢风口的概念词条大拼盘，分类自相重叠且主图零因果还带错别字。 |
| 165 | #063 | **C** | **5** | 2 | 2 | 1 | WWW 2026 | 表格×图×文档协同 | [RPO-RAG: Aligning Small LLMs with Relation-aware Preference Optimization for Knowledge Graph Question Answering](https://arxiv.org/abs/2601.19225) | 偏工程拼装：聚类采样、检索、DPO与模板四件套叠加。 | 典型小模型KGQA多技巧拼装文，且主架构图存在严重编码乱码。 |
| 166 | #114 | **C** | **5** | 2 | 2 | 1 | SIGIR 2026 | 记忆路由与上下文控制 | [H-MAPS: Hierarchical Memory-Augmented Proactive Search Assistant for Scientific Literature](https://arxiv.org/abs/2605.10097) | 偏工具拼装：读屏结合背景记忆，自动猜问题本地搜论文弹窗。 | 避坑警示：功能级工具集成且主图沦为空洞黑盒框图，看不到核心方法。 |
| 167 | #126 | **C** | **5** | 2 | 2 | 1 | ACL 2026 | 记忆路由与上下文控制 | [SEARL: Joint Optimization of Policy and Tool Graph Memory for Self-Evolving Agents](https://arxiv.org/abs/2604.07791) | 偏热点拼装：借工具锚点加密强化奖励，并把工具建图复用。 | 反面教材：热点概念全锅乱炖，架构图极度堆砌且存在多处英文拼写硬伤。 |
| 168 | #133 | **C** | **5** | 2 | 2 | 1 | EMNLP 2026 | 多智能体与工具编排 | [BizSage: A Self-Evolving Multi-Agent Framework for Business Research with Efficient Knowledge Retrieval](https://arxiv.org/abs/2609.22235) | 纯角色拼装，让十余智能体分工拆文建图、模拟开会写稿互审。 | 严重避坑样本：热门技术套壳商科叠加满屏熊猫口号杂乱配图，审美与逻辑双失。 |
| 169 | #148 | **C** | **5** | 2 | 2 | 1 | EMNLP 2026 | 跨面与多源路由 | [Where to Look and What to Use: Retrieve-Localize-Generate for Long-Term Conversational Memory Question Answering](https://arxiv.org/abs/2609.07093) | 纯工程重度堆料：本是检索后标重点，硬叠图传播与反思RL | 典型“大水漫灌式”过度工程反例：用极端繁复的图传播与RL堆砌简单思路。 |
| 170 | #107 | **C** | **5** | 2 | 1 | 2 | WWW 2026 | 表格×图×文档协同 | [When to Trust: A Causality-Aware Calibration Framework for Accurate Knowledge Graph Retrieval-Augmented Generation](https://arxiv.org/abs/2601.09241) | 包装过重：让模型假装答错重答两次，再自评概率选稳妥答案 | 典型伪因果包装避坑样本：无真实图干预却套因果术语，图面割裂堆字。 |
| 171 | #071 | **C** | **5** | 1 | 2 | 2 | NAACL 2025 | 跨面与多源路由 | [Hybrid AI for Responsive Multi-Turn Online Conversations with Novel Dynamic Routing and Feedback Adaptation](https://arxiv.org/abs/2506.02097) | 偏工程拼装：先查缓存与FAQ，低置信再走RAG并调阈值 | 避坑案例：工业常见FAQ+RAG拼装缺乏科学问题意识，图面杂乱如连线网。 |
| 172 | #078 | **C** | **5** | 1 | 2 | 2 | ACL 2026 | 多智能体与工具编排 | [MASS-RAG: Multi-Agent Synthesis Retrieval-Augmented Generation](https://arxiv.org/abs/2604.18509) | 偏工程拼装：拆摘要抽取推理三角色读文档后再汇总。 | 避坑样例：热点多智能体硬套RAG的典型拼装，连主图标题都有拼写硬伤。 |
| 173 | #142 | **C** | **5** | 1 | 2 | 2 | ACL 2026 | 多智能体与工具编排 | [MM-StanceDet: Retrieval-Augmented Multi-modal Multi-agent Stance Detection](https://arxiv.org/abs/2604.27934) | 纯模块堆叠：找示例、三角色分析、辩论吵架再自我反思 | 典型四大流行提示词积木生硬堆叠，蛇形文字墙架构图更应引以为戒。 |
| 174 | #110 | **C** | **4** | 2 | 1 | 1 | ACL 2026 | 认识边界与验证抗噪 | [MODE-RAG: Manifold Outlier Diagnosis and Energy-based Retrieval-Augmented Generation Evaluation](https://arxiv.org/abs/2606.17449) | 纯术语拼装流水线：硬把自由能、树搜索与七智能体串一起。 | 反面教材：概念缝合与七代理堆砌严重，连主图术语都多处拼写错误。 |
