# 2026-W50 检索与来源覆盖

检查时间：2026-12-07T01:09:41.449303+00:00。北京时间窗口：2026-12-01—12-07，截止本次运行。

## 执行计划

1. 检索与证据核验。
2. 原文精读及同步 Easycatch。
3. 历史回查、实体维护、构建验证和发布。

运行前7个用户修改保留；哈希与完整差异存于 /private/tmp/papernote-w50/user-before-sha.json 和 user-before.patch。

## 近四期与轮换

W46—W49共40篇：安全会议8篇、软件系统会议3篇、AI会议4篇；另有5篇期刊、2篇其他会议与18篇预印。三组会议分别占全部阅读20%、7.5%、10%；其余来源62.5%。预印按正式来源单独统计。轮换起点NDSS、SOSP、ICCV；未因候选满10篇停止其他组扫描。逐周来源和状态计数见JSON。

## 来源覆盖

|来源|返回|候选记录数|入选|处理说明|
|---|---:|---:|---:|---|
|NDSS|200|141|1|完整入口快照与逐项标题保存在JSON；候选日期未经证实处保持空值|
|CCS|200|485|1|完整入口快照与逐项标题保存在JSON；候选日期未经证实处保持空值|
|S&P|200|131|1|完整入口快照与逐项标题保存在JSON；候选日期未经证实处保持空值|
|USENIX|200|201|1|完整入口快照与逐项标题保存在JSON；候选日期未经证实处保持空值|
|SOSP|200|0|0|完整列表覆盖有缺口；不能据此判断无论文|
|PLDI|200|20|1|完整入口快照与逐项标题保存在JSON；候选日期未经证实处保持空值|
|POPL|200|18|0|完整入口快照与逐项标题保存在JSON；候选日期未经证实处保持空值|
|FSE|200|194|0|完整入口快照与逐项标题保存在JSON；候选日期未经证实处保持空值|
|OOPSLA|200|59|1|完整入口快照与逐项标题保存在JSON；候选日期未经证实处保持空值|
|ASE|200|253|0|完整入口快照与逐项标题保存在JSON；候选日期未经证实处保持空值|
|ICSE|200|293|0|完整入口快照与逐项标题保存在JSON；候选日期未经证实处保持空值|
|ISSTA|200|149|0|完整入口快照与逐项标题保存在JSON；候选日期未经证实处保持空值|
|OSDI|200|5|0|完整入口快照与逐项标题保存在JSON；候选日期未经证实处保持空值|
|FM|200|8|0|完整入口快照与逐项标题保存在JSON；候选日期未经证实处保持空值|
|ICCV|200|274|0|2025论文超出近一年优先范围；已由2026来源补足，无需启动第二年扩展|
|AAAI|200|0|0|完整列表覆盖有缺口；不能据此判断无论文|
|NeurIPS|200|418|0|完整入口快照与逐项标题保存在JSON；候选日期未经证实处保持空值|
|ACL|200|360|0|完整入口快照与逐项标题保存在JSON；候选日期未经证实处保持空值|
|CVPR|200|324|0|完整入口快照与逐项标题保存在JSON；候选日期未经证实处保持空值|
|ICML|200|255|1|完整入口快照与逐项标题保存在JSON；候选日期未经证实处保持空值|
|ICLR|200|300|1|完整入口快照与逐项标题保存在JSON；候选日期未经证实处保持空值|
|Google Project Zero|error|0|0|完整入口快照与逐项标题保存在JSON；候选日期未经证实处保持空值|
|Google Threat Intelligence / Mandiant|200|6|0|完整入口快照与逐项标题保存在JSON；候选日期未经证实处保持空值|
|Microsoft Security / MSRC|200|30|0|完整入口快照与逐项标题保存在JSON；候选日期未经证实处保持空值|
|Unit 42|200|31|0|完整入口快照与逐项标题保存在JSON；候选日期未经证实处保持空值|
|Cisco Talos|200|9|0|完整入口快照与逐项标题保存在JSON；候选日期未经证实处保持空值|
|腾讯玄武实验室|200|0|0|完整入口快照与逐项标题保存在JSON；候选日期未经证实处保持空值|
|腾讯科恩实验室|200|2|0|完整入口快照与逐项标题保存在JSON；候选日期未经证实处保持空值|
|Anthropic Research / Frontier Red Team|200|2|0|完整入口快照与逐项标题保存在JSON；候选日期未经证实处保持空值|
|OpenAI Security Research|200|0|0|完整入口快照与逐项标题保存在JSON；候选日期未经证实处保持空值|
|NIST Cybersecurity|200|27|0|完整入口快照与逐项标题保存在JSON；候选日期未经证实处保持空值|
|CISA|200|32|0|完整入口快照与逐项标题保存在JSON；候选日期未经证实处保持空值|
|Gartner|403|0|0|完整入口快照与逐项标题保存在JSON；候选日期未经证实处保持空值|
|Forrester|404|0|0|完整入口快照与逐项标题保存在JSON；候选日期未经证实处保持空值|
|IDC Security|200|1|0|完整入口快照与逐项标题保存在JSON；候选日期未经证实处保持空值|

ACM出版查询完整读取两页，共1078条记录；安全关键词候选逐项保留出版日期和早期日期。PDF限制及作者页缺正文的VulnBridge、邮件安全研究待补；Effects论文有正式证据但作者/会议页只链出版商，暂缓。NeurIPS已取得完整官方下载入口，接收与正式论文集出版分别判断。arXiv最后扫描，cs.CR 353条及cs.SE 253条记录作为观察来源。

## 入选与门槛

|论文|分类|真实正式出版时间|正文页数|
|---|---|---|---:|
|Secure Ownership Management and Transfer of Consumer Internet of Things Devices using Self-sovereign Identity|本期动态|2026-12-01|30|
|Information-Theoretically Secure Distributed Protocols for Two-Party MPC Primitives|本期动态|2026-12-02|41|
|BACnet or “BADnet”? On the (In)Security of Implicitly Reserved Fields in BACnet|补充阅读|2026-02|18|
|PORTA: Systematic Discovery of Vulnerabilities in Identity Brokers|补充阅读|2026-11-14|15|
|RISCy Cache Coherence: Timer-Free Architectural Cache Attacks via Instruction/Data Cache Incoherence|补充阅读|2026-05-18|18|
|Health Hazard, Handle with Care: Investigating the Privacy Risks of Android’s Health Connect|补充阅读|2026-08|21|
|The Downgrading Semantics of Memory Safety|补充阅读|2026-06-08|65|
|Hunting CUDA Bugs at Scale with cuFuzz|补充阅读|2026-04-10|28|
|ChatInject: Abusing Chat Templates for Prompt Injection in LLM Agents|补充阅读|2026-04|28|
|MINIM: Privacy-Aware Minimal View for Agents via Trusted Local Sanitization|补充阅读|2026-09-29|17|

总计10篇，2篇本期正式出版、8篇近一年补充；全部统一归入W50，不设独立分类。安全/软件系统/AI会议4/2/2，另2篇期刊，偏离4/3/3原因是保留本窗口正式期刊动态。六主领域均有候选。补充范围2025-12-07—2026-12-07，已满足数量与正文门槛，无需扩展第二年。

IoT所有权使用2024年作者稿；正式条目标题使用using，作者稿使用with，七位作者与核心对象对应，版本差异留待正文记录。MPC优先使用作者机构41页完整稿，替代28页镜像。MINIM采用整卷明确出版日期2026-09-29，会议举办于7月。正式日期与已读稿日期分别记录。

22条到期观察项均访问原入口并更新检查时间；暂缺证据项目保留，下次W51。两篇历史新版本进入维护阶段原ID对照。行业保留5候选，其中Microsoft SoftwareOK直接下载失败需回退；其余有HTML或web工具全文入口，全部正文分析后再决定入库。

## 第一阶段检查

- [x] 规定事实文件已完整加载并遍历，最新周报已读。
- [x] 10篇逐一按DOI、arXiv ID、URL及标题去重，均无全库重复。
- [x] 正式来源有出版商或会议原始依据；预印未用于补足。
- [x] 2篇动态与8篇补充具备全文；作者稿版本边界明确。
- [x] 三组会议及14项行业入口均已尝试，列表覆盖缺口与软配额偏离明确保留。
- [x] 候选逐项记录来源、正文状态和取舍；到期队列已更新。
- [x] 已形成第二阶段10篇候选；尚未写公开正文分析。

第一阶段通过候选核验；访问缺口保持公开的审计边界，不能据此声称穷尽全部正式论文。
