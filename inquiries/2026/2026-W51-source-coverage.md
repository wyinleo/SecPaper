# 2026-W51 检索与来源覆盖

北京时间检索窗口：2026-12-08—12-14，截止本次2026-12-14上午运行。

## 三阶段计划

1. 检索、去重和来源核验。
2. 全文精读，同步写入Easycatch与结构化周报。
3. 历史回查、实体维护、构建验证与发布。

运行前7个用户修改已保存差异及哈希到 /private/tmp/papernote-w51；本次保留原状。

## 近四期与轮换

W47—W50内部40条，按全库CCF审核后的公开口径28篇：安全会议12篇（42.86%）、软件系统会议6篇（21.43%）、AI会议7篇（25%），TOSEM期刊3篇（10.71%）。内部另外12条为排除状态，未用来充抵公开会议覆盖。逐周数据见sources.json。

轮换起点为CCS、POPL、AAAI；三组全部扫描后再查看arXiv。CCS无链接表格、ICML的p.title列表已单独解析，纠正通用锚点扫描的遗漏。NeurIPS使用完整官方下载目录，ACL覆盖主会与其他赛道，入选仅使用Long Papers。

## 来源覆盖

以下计数是相关标题筛选记录，可能含不同页面元素重复和非论文入口，不宣称为去重论文总数。完整原始页面已留存；逐项候选、来源、日期待核验状态及未选原因见JSON。

|来源|HTTP|相关记录|入选|
|---|---:|---:|---:|
|CCS|200|290|1|
|S&P|200|162|1|
|USENIX|200|261|1|
|NDSS|200|175|1|
|POPL|200|26|0|
|FSE|200|117|1|
|OOPSLA|200|28|0|
|ASE|200|174|0|
|ICSE|200|174|0|
|ISSTA|200|96|0|
|OSDI|200|18|0|
|FM|200|10|0|
|SOSP|200|16|0|
|PLDI|200|26|0|
|AAAI|520|0|0|
|NeurIPS|200|1329|0|
|ACL|200|1290|1|
|CVPR|200|355|1|
|ICML|200|930|1|
|ICLR|200|682|0|
|ICCV|200|196|0|
|Google Project Zero|error|0|0|
|Google Threat Intelligence / Mandiant|200|13|0|
|Microsoft Security / MSRC|200|22|0|
|Unit 42|200|34|0|
|Cisco Talos|200|10|0|
|腾讯玄武实验室|200|1|0|
|腾讯科恩实验室|200|2|0|
|Anthropic Research / Frontier Red Team|200|5|0|
|OpenAI Security Research|200|0|0|
|NIST Cybersecurity|200|23|0|
|CISA|200|19|0|
|Gartner|403|0|0|
|Forrester|404|0|0|
|IDC Security|200|4|0|

Project Zero旧入口失败后已通过projectzero.google恢复；AAAI归档入口520且备用连接失败，Gartner 403、Forrester 404保留覆盖缺口。入口失败不支持“无论文”的判断。

出版查询读取ACM窗口内815条记录；IEEE按online-pub-date查询返回0条，此查询结果不代表全部IEEE出版活动。发现TOSEM和PACMMOD候选后逐一追查出版元数据、正式列表及作者页面。Middleware为CCF B，Computing Surveys未进入本次已核验A类范围；均不入选。TrustTrade与Transaction Order作者页缺正文，进入询证。

## 最终候选

|论文|来源|真实出版时间|属性|正文页数|
|---|---|---|---|---:|
|A Causal Perspective on the Role of Training Dynamics for Interpreting Privacy Risks in Code Models|TOSEM|2026-12-11|本期|27|
|Enforcement of In-Kernel Stateful Security Policies via eBPF|ACM CCS 2026|2026-11-14|近一年补充|25|
|Camveil: Unveiling Security Camera Vulnerabilities Through Multi-Protocol Coordinated Fuzzing|IEEE S&P 2026|2026-05-18|近一年补充|16|
|Breaking the Boundaries: Analyzing QUIC Frame-Packet Interactions With QUIC-Attacker|USENIX Security 2026|2026-08|近一年补充|19|
|AirSnitch: Demystifying and Breaking Client Isolation in Wi-Fi Networks|NDSS 2026|2026-02|近一年补充|18|
|AgentBound: Securing Execution Boundaries of AI Agents|ACM FSE 2026|2026-06-30|近一年补充|24|
|VPJoin: Verifiable and Privacy-Preserving Multi-Way Join Verification via Zero-Knowledge Proofs|SIGMOD 2027|2026-12-10|本期|29|
|Privacy-R1: Privacy-Aware Multi-LLM Agent Collaboration via Reinforcement Learning|ACL 2026|2026-07|近一年补充|14|
|AdapAction: Adaptive Target Action Backdoor Attack against GUI Agents|CVPR 2026|2026-06|近一年补充|12|
|Uncovering Hidden Triggers: Backdoor Attribution in Language Models|ICML 2026|2026-09-29|近一年补充|19|

共10篇，2篇窗口内正式出版与8篇近一年补充，范围2025-12-14—2026-12-14，无需扩展第二年。全部统一进入W51，保留真实日期，公开卡片不加补充徽标。安全/软件系统/AI固定会议组为4/1/3；另有SIGMOD 1篇和TOSEM期刊1篇，优先本期正式出版导致软件组软配额偏离。安全组四会各1篇。正式来源9篇会议完整论文、1篇期刊论文，预印填充0篇。六主领域由后续阅读验证。

CCF 2026目录重新下载，SHA-256与既有目录一致（271b630b576bf8a4f802e767f5694caded93680e22b3a19bef7902591c45c1d3）。SIGMOD在第35页A类；VPJoin经SIGMOD 2027正式Research Papers列表及PACMMOD DOI核对，发表于2026-12-10。新增来源只影响收录资格，保持既有三组会议计分范围。

到期22项均已访问原入口并更新至W52；两项作者接收声明仍需正式出处，不升级状态。Screen虽有搜索索引页面，完整PDF/HTML仍受限；继续等待正文。QRTT被全键去重发现已收录，已换为AgentBound。行业5篇已取得正文，其中两篇日期不在窗口，后续仅分析符合本期要求者；不为凑数转载。

## 第一阶段检查

- [x] 完整加载并遍历索引、观察清单及行业事实文件，完整读取最新周报。
- [x] 10篇按DOI、arXiv ID、正式URL、规范化标题去重；既有QRTT已排除。
- [x] 每篇有正式出版与CCF A证据，预印仅作作者全文来源。
- [x] 全部候选取得可对应完整PDF；203页正文及14页AdapAction补充材料待阅读。
- [x] 固定三组会议与行业池已扫描，访问缺口如实保留。
- [x] 近四期公开分布、轮换起点、软配额及偏离原因已记录。
- [x] 本期出版2篇、近一年补充8篇，统一计10篇，逐项保留真实日期。
- [x] 暂缓候选已记录原因与下次检查周；没有据摘要撰写正文分析。

第一阶段候选门槛通过。扫描存在已登记的访问缺口，未声称穷尽全部会议或出版商。
