# 2026-W53 来源覆盖与筛选

执行计划：①检索并核验候选；②重新读取阅读分片后精读与落库；③重新读取维护分片后回查、构建、验证与发布。三个阶段串行；发布门槛失败则不推送。

窗口为北京时间 2026-12-22—28，截止本次抓取时间。检索阶段保留运行前已有改动。

近四期 W49—W52 当前公开 38 篇：安全会议 16（42.1%），软件系统会议 7（18.4%），AI 会议 10（26.3%），其他 A 类来源 5（13.2%）。W49 两篇已撤回记录不计公开分母，历史原始十篇中非 A 记录仍在内部索引。逐周分布见同名 sources.json 的 prior。轮换从 CCS、ICSE、ICLR 开始，扫描其他全部会议后补查 arXiv。

| 来源 | 原始列表项数 | 初筛去重题名数 | 入选 | 覆盖限制 |
|---|---:|---:|---:|---|
| NDSS | 265 | 265 | 1 | 完整入口题名筛查；未入围者未逐篇精读 |
| S&P | 254 | 254 | 1 | 本次完整响应与上期哈希相同；复用已验证的列表解析 |
| USENIX | 378 | 377 | 1 | 完整入口题名筛查；未入围者未逐篇精读 |
| CCS | 486 | 486 | 1 | 本次完整响应与上期哈希相同；复用已验证的列表解析 |
| ASE | 705 | 142 | 0 | 完整入口题名筛查；未入围者未逐篇精读 |
| ICSE | 1010 | 142 | 1 | 完整入口题名筛查；未入围者未逐篇精读 |
| SOSP | 62 | 6 | 1 | 本次完整响应与上期哈希相同；复用已验证的列表解析 |
| OOPSLA | 343 | 25 | 0 | 完整入口题名筛查；未入围者未逐篇精读 |
| POPL | 246 | 7 | 0 | 完整入口题名筛查；未入围者未逐篇精读 |
| PLDI | 236 | 6 | 0 | 完整入口题名筛查；未入围者未逐篇精读 |
| FM | 111 | 4 | 0 | 完整入口题名筛查；未入围者未逐篇精读 |
| FSE | 661 | 101 | 0 | 完整入口题名筛查；未入围者未逐篇精读 |
| ISSTA | 420 | 66 | 0 | 完整入口题名筛查；未入围者未逐篇精读 |
| OSDI | 137 | 28 | 1 | 完整入口题名筛查；未入围者未逐篇精读 |
| NeurIPS | 9281 | 1309 | 0 | 官方下载清单可读；正式论文集目录尚未提供2026卷 |
| ICLR | 5482 | 643 | 1 | 完整入口题名筛查；未入围者未逐篇精读 |
| ICCV | 0 | 0 | 0 | 入口及替代入口失败；覆盖缺口，不据此判断无候选 |
| AAAI | 0 | 0 | 0 | 入口及替代入口失败；覆盖缺口，不据此判断无候选 |
| ACL | 11074 | 468 | 0 | 完整入口题名筛查；未入围者未逐篇精读 |
| CVPR | 0 | 0 | 0 | 入口及替代入口失败；覆盖缺口，不据此判断无候选 |
| ICML | 6552 | 903 | 2 | 完整入口题名筛查；未入围者未逐篇精读 |
| cr | 309 | 164 | 0 | 完整入口题名筛查；未入围者未逐篇精读 |
| se | 215 | 96 | 0 | 完整入口题名筛查；未入围者未逐篇精读 |

Researchr 原始数量含重复日程与非研究轨道；候选已按题名去重，入选另核完整论文。CCS/SOSP 无链接表未漏掉。每项保留原始入口与题名；空日期表示尚未逐篇核定，不能解释为没有本周事件。

ACM Crossref 在线日期查询重试后返回 955/955 条，IEEE 同字段查询为 0；其覆盖仅限注册的在线日期。另作本周出版公开检索。TOSEM 的 SDN 综述正式日期为 12 月 24 日，已取得 122 篇研究的完整作者稿。TOIS 的 Target User Attack 等其他来源候选尚未完成本库目录与全文核验，未纳入。TOPS 仍为 B 类；会议 Companion、workshop 不继承主会等级。

按新规则复核后，原先占用会议名额的 TOSEM 综述转为期刊观察，软件与系统组补选 OSDI 的 Timelock Drive。下表只统计已核验合格的会议候选。原抓取截止时间不变，本次复核另记于 JSON 的 `revision`。

| 组别 | 本期窗口 | 近一年补选（2025-12-28 至 2026-12-21） | 第二年 | 合计 |
|---|---:|---:|---|---:|
| 安全 | 0 | 4 | 未扩展 | 4 / 4 |
| 软件与系统 | 0 | 3 | 未扩展 | 3 / 3 |
| 人工智能安全 | 0 | 3 | 未扩展 | 3 / 3 |

本期 10 篇会议候选均为补充阅读，组别占比为 40%、30%、30%。期刊观察 1 篇，预印本占位 0 篇。入口覆盖缺口见上表，窗口内的 0 仅指已核验入选数。

| 候选 | 来源 | 实际出版时间 | 正文页数 |
|---|---|---|---:|
| [eMicro: Real-Time Multi-Hop Access Control for Microservices with eBPF](https://doi.org/10.1145/3830454.3832688) | ACM CCS 2026 | 2026-11-14 补充阅读 | 15 |
| [From Perception to Protection: A Developer-Centered Study of Security and Privacy Threats in Extended Reality (XR)](https://www.ndss-symposium.org/ndss-paper/from-perception-to-protection-a-developer-centered-study-of-security-and-privacy-threats-in-extended-reality-xr/) | NDSS 2026 | 2026-02 补充阅读 | 18 |
| [Toward Inclusive Security and Privacy for Deaf and Hard-of-Hearing People: A Community-Based Interview Study](https://doi.org/10.1109/SP63933.2026.00027) | IEEE S&P 2026 | 2026-05-18 补充阅读 | 20 |
| [CULPA: Universal Detection of Memory-Safety Bugs in Unsafe Rust Through the Lens of Safety Requirements](https://www.usenix.org/conference/usenixsecurity26/presentation/chen-hung-mao) | USENIX Security 2026 | 2026-08 补充阅读 | 21 |
| [AgentSpec: Customizable Runtime Enforcement for Safe and Reliable LLM Agents](https://doi.org/10.1145/3744916.3764546) | ICSE 2026 | 2026-04-12 补充阅读 | 12 |
| [Big Bird: Resilient Privacy Budgeting Across Untrusted Web Domains](https://doi.org/10.1145/3830418.3843897) | ACM SOSP 2026 | 2026-09-28 补充阅读 | 35 |
| [Timelock Drive: Isolated Time-Based Defense for Storage Systems](https://www.usenix.org/conference/osdi26/presentation/rosenblum) | USENIX OSDI 2026 | 2026-07 补充阅读 | 17（含封面） |
| [ST-WebAgentBench: A Benchmark for Evaluating Safety and Trustworthiness in Web Agents](https://iclr.cc/virtual/2026/poster/10009904) | ICLR 2026 | 2026-04 补充阅读 | 42 |
| [Contextualized Privacy Defense for LLM Agents](https://proceedings.mlr.press/v306/wen26k.html) | ICML 2026 | 2026-09-29 补充阅读 | 28 |
| [The Oversight Game: Learning to Cooperatively Balance an AI Agent’s Safety and Autonomy](https://proceedings.mlr.press/v306/overman26b.html) | ICML 2026 | 2026-09-29 补充阅读 | 34 |

AgentSpec Crossref 区分 4 月 12 日印刷与 9 月 11 日在线；本期记录前者并保留两条证据。ICML 使用 PMLR 页面明确的 9 月 29 日出版日期。ICLR 正式页面和终稿共同确认完整论文，日期采用会议出版月精度。ST-WebAgentBench 正文署名含 Nir Mashkif，官方活动页简表缺此人，阅读按完整正文署名并保留差异。

**期刊观察**　[SDN 软件安全综述](https://doi.org/10.1145/3877281) 发表于 TOSEM，2026-12-24，作者稿 34 页。SDN 作者稿与旧 arXiv 摘要的版本对应待维护阶段核对，不能将旧摘要的 58 篇计数混入当前 122 篇正文。

原扫描的 14 个固定行业入口均已尝试，Project Zero 新站和微软规范入口补查成功；Unit 42、Gartner 与 Forrester 存在访问缺口。已取得 5 篇候选正文（见 JSON blogs），按 URL、标题与来源日期去重；其余入口未选项不由营销页面推断技术结果。22 个到期候选逐项回查，未确认新正式状态，移至 2027-W01；原有等级排除条目保持不动。两篇 ISSTA 正文与 NeurIPS 正式卷仍待补。

新增复核 [OpenAI 调查目录](https://openai.com/index/disrupting-malicious-uses-of-ai/)和 [Anthropic 威胁情报目录](https://www.anthropic.com/threat-intelligence)。两处可见的最新案例均为 12 月 15 日，早于本期窗口。保留已有 5 篇行业候选，含两家机构 12 月 22 日的其他研究材料。

第一阶段完成检查：输入完整加载；候选去重通过；10 篇都有正式 A 类来源、真实日期和正文；三组扫描及近四期占比已记；5 篇行业正文待分析；清单缺口与检查时间已更新；受限入口无缺席推断，未根据题名排除整期任务。本阶段仅核验书目和正文身份，未代写实验分析。
