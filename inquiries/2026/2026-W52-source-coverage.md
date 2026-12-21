# 2026-W52 来源覆盖与筛选

北京时间 12 月 15—21 日，截止 21 日上午检索。近四期公开 36 篇，其中安全 14（38.9%），软件系统 7（19.4%），AI 10（27.8%），其他 5（TOSEM 4、SIGMOD 1）。逐周会议见 [审计数据](2026-W52-sources.json) 的 prior。轮换从 NDSS、ASE 和 NeurIPS 开始，优先检查近四期较少的来源。最后扫描 arXiv，仅作未评审观察。

|入口|HTTP|初筛记录|入选|其余处理|
|---|---:|---:|---:|---|
|NDSS|200|265|1|重复或未优先，逐条见 JSON|
|S&P|200|254|1|重复或未优先，逐条见 JSON|
|USENIX|200|380|1|重复或未优先，逐条见 JSON|
|CCS|200|486|1|重复或未优先，逐条见 JSON|
|ASE|200|110|0|重复或未优先，逐条见 JSON|
|ICSE|200|127|0|重复或未优先，逐条见 JSON|
|SOSP|200|6|0|重复或未优先，逐条见 JSON|
|OOPSLA|200|23|0|重复或未优先，逐条见 JSON|
|POPL|200|6|0|重复或未优先，逐条见 JSON|
|PLDI|200|8|0|重复或未优先，逐条见 JSON|
|FM|200|3|0|重复或未优先，逐条见 JSON|
|FSE|200|90|0|重复或未优先，逐条见 JSON|
|ISSTA|200|57|0|重复或未优先，逐条见 JSON|
|OSDI|200|14|1|重复或未优先，逐条见 JSON|
|NeurIPS|200|1263|0|官方下载目录可读，正式卷未确认|
|ICLR|200|746|0|重复或未优先，逐条见 JSON|
|ICCV|200|292|0|2025 年 10 月已超近一年|
|AAAI|520|0|0|520，官网替代入口 SSL 失败，DBLP 验证页|
|ACL|200|922|1|只取主会长文|
|CVPR|200|455|1|重复或未优先，逐条见 JSON|
|ICML|200|1024|0|重复或未优先，逐条见 JSON|
|cr|200|201|0|预印观察|
|se|200|41|0|预印观察|

安全会取论文列表，其他组对整页题名按安全相关词初筛，含部分非主会记录。CCS、SOSP 读无链接表，Researchr 包括弹窗标题，ICML 读题名段落。JSON 候选列依次为题名、子链接、库内 ID、日期、正文和处理。空链接回看所属入口，空日期未确认。未入围初筛项未逐篇核验全文。ACM 和 IEEE 按 Crossref 在线日期查询分别取得 420 和 0 条，该结果仅限该字段。TOSEM 三篇的 DOI 建档在春季，正式卷 36(1) 在线日期均为 12 月 16 日，印刷日期为 2027 年 1 月 31 日。作者稿另记。

[CCF 第七版](https://www.ccf.org.cn/Academic_Evaluation/By_category/2026-03-31/870181.shtml)采用库中 2026 目录，重取 PDF 的 SHA-256 与登记一致。逐篇核对正式会刊及完整论文类型。近一年从 2025-12-21 起，已取得 10 篇，无需第二年。3 篇本期正式期刊，7 篇会议补充，预印占位 0。三组会议 4/1/2，占 40%/10%/20%，期刊 30%。优先本周三篇 TOSEM，软件和 AI 会议分别低于目标 2 篇和 1 篇。软件组优先保留数据库权限主题。领域另按阅读内容划分。

|候选|来源|出版|选择依据|
|---|---|---|---|
|[TaskFlow: LLMs for Android Taint Specification](https://doi.org/10.1145/3815184)|TOSEM|2026-12-16 本周|移动端敏感数据源定义|
|[Revisiting Vulnerability Patch Identification on Data in the Wild](https://doi.org/10.1145/3806044)|TOSEM|2026-12-16 本周|真实提交分布与补丁分类|
|[Detecting Protracted Vulnerabilities in Open Source Projects](https://doi.org/10.1145/3809490)|TOSEM|2026-12-16 本周|缺陷处置时间与维护优先级|
|[PathProb: Probabilistic Inference and Path Scoring for Enhanced and Flexible BGP Route Leak Detection](https://www.ndss-symposium.org/ndss-paper/pathprob-probabilistic-inference-and-path-scoring-for-enhanced-and-flexible-bgp-route-leak-detection/)|NDSS 2026|2026-02 补充|路由泄漏监测|
|[“I Wonder if These Warnings are Accurate”: Security and Privacy Advice in Nine Majority World Countries](https://doi.org/10.1109/sp63933.2026.00005)|IEEE S&P 2026|2026-05-18 补充|跨国用户如何判断隐私建议|
|[Anchors that Don't Lift: Understanding Supply Chain Driven Kernel Lock-In and Governance-Mediated Mitigation Strategies in SOHO Devices](https://www.usenix.org/conference/usenixsecurity26/presentation/badola)|USENIX Security 2026|2026-08 补充|联网设备内核维护|
|[Lex: Turning Laws into Enforceable Security Policies](https://doi.org/10.1145/3830454.3846777)|ACM CCS 2026|2026-11-14 补充|授权规则可执行性|
|[Extracting Database Access-Control Policies from Web Applications](https://www.usenix.org/conference/osdi26/presentation/zhang-wen)|USENIX OSDI 2026|2026-07 补充|应用权限下沉到数据库|
|[ContextLens: Modeling Imperfect Privacy and Safety Context for Legal Compliance](https://aclanthology.org/2026.acl-long.294/)|ACL 2026|2026-07 补充|法律场景信息不足时的模型判断|
|[TriDF: Evaluating Perception, Detection, and Hallucination for Interpretable DeepFake Detection](https://openaccess.thecvf.com/content/CVPR2026/html/Jiang-Lin_TriDF_Evaluating_Perception_Detection_and_Hallucination_for_Interpretable_DeepFake_Detection_CVPR_2026_paper.html)|CVPR 2026|2026-06 补充|深伪判断的证据质量|

论文索引、候选清单与行业库均已加载，按 DOI、arXiv、链接、题名去重。22 个到期项已回查并登记 W53，IEEE 同名杂志与 S&P 会议分开处理。14 个行业入口均已尝试，Project Zero 改用新站，Gartner 403、Forrester 404。5 条正文候选按链接、标题和来源日期核对，详见 blogs。前期 TrustTrade 和 Transaction Order 出版商全文仍返回 403。

第一阶段检查通过。十篇来源和正文已对应，含 TriDF 附录。出版证据与作者稿分记，未对未读候选作实验判断。访问缺口保留在案。
