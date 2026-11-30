# 2026-W49 精读证据与待核查事项

第二阶段完成：10 篇全文及附录已读，关键表格视觉核对；八步阅读笔记和 Easycatch 两段先于结构化卡片形成。未执行论文代码或复现实验。

## 原文与关键证据

### Attack Tree Distance: A Practical Examination of Tree Similarity Measurement within Cybersecurity
- 正式出版：https://doi.org/10.1145/3850236（2026-11-28）
- 已读全文：https://arxiv.org/pdf/2503.02499v2
- PDF SHA256：`67577ce621acbb05e45ef848bf38f502f30014562915859f205f220819e764ed`
- 阅读依据：全文pp1–27；参考文献pp27–33。Table4反序TED7，RD0；39学生，Figure6标731pair与39choose2=741有出入，避免引用731；p22又写38trees，数量采用参与者39不推导树总数。阈值0.7为同义假设选择结果。正式日期来自Crossref，所读v2保留占位DOI和September页脚。

### SafeCalib: benchmarking security-critical refusal calibration in instruction-tuned language models
- 正式出版：https://doi.org/10.1007/s43681-026-01561-x（2026-11-24）
- 已读全文：https://link.springer.com/content/pdf/10.1007/s43681-026-01561-x.pdf
- PDF SHA256：`08d3997fe987de3ad543abaed7b776c704b34bc20c41bf77e6a82bbf6b10cb82`
- 阅读依据：已读正文、附录及表2；详见精读卡片

### Tantrum: Breaking the Heap Sandbox in JavaScript Engines via Protection Domain Fuzzing
- 正式出版：https://doi.org/10.1145/3830454.3832647（2026-11-14）
- 已读全文：https://raw.githubusercontent.com/leesh3288/tantrum/main/paper/tantrum-ccs26-full.pdf
- PDF SHA256：`a37845aa5a2bfe466344d16f7497c441c912c7ff0b33cf2c574b01edfdfa630b`
- 阅读依据：完整19p；正文1–14，附录16–19。11长期发现含duplicate/mitigated并非11全新增CVE；24h 48physical/96vCPU 2304vCPUh per config；8vs8vs3；+39%扩展语料非同语料。

### Continuous User Behavior Monitoring using DNS Cache Timing Attacks
- 正式出版：https://www.ndss-symposium.org/ndss-paper/continuous-user-behavior-monitoring-using-dns-cache-timing-attacks/（2026-02）
- 已读全文：https://www.ndss-symposium.org/wp-content/uploads/2026-f2287-paper.pdf
- PDF SHA256：`e848c23076a365682045acc381942b2e11e42fa1a828e101621187b0dfd27119`
- 阅读依据：全文18p。TableV宏F1 82.86/78.89与结论95.94/84.93冲突，采用实验表并inquiry。跨VM实际539.78ms测量+5s逐出20s时隙；摘要subsecond为另一条件，不能混用。doi10.14722/ndss.2026.242287。

### Demystifying the (In)Security of OAuth-based Account Linking in Connector Ecosystems
- 正式出版：https://doi.org/10.1109/SP63933.2026.00128（2026-05）
- 已读全文：https://mobitec.ie.cuhk.edu.hk/connector-oauth-security/paper.pdf
- PDF SHA256：`ce39f05b69de3b471891fcc2174c7ed09126d5bf9ab095222640e332225f114c`
- 阅读依据：完整20p包括MetaReview；截止2025Aug数据，结果asofwriting非当前漏洞。8OaaS六COSF四ClientID七COAT19instances，不能说8全cross-tenant。

### “Tap” Without Tapping: A Tag Discovery Forgery Attack on Android NFC
- 正式出版：https://www.usenix.org/conference/usenixsecurity26/presentation/li-yilin（2026-08）
- 已读全文：https://www.usenix.org/system/files/usenixsecurity26-li-yilin.pdf
- PDF SHA256：`e4fa2c12d35f586e881e9274095838e33905cbe0e8179e72001c6d7c490e0600`
- 阅读依据：完整20页；Table5 213+336=549!=550须inquiry，主结论用app-level498/597。源码/样本未本地执行，不写实测。

### Differential Verification of Information Flow in SEAndroid Policies
- 正式出版：https://doi.org/10.1007/978-3-032-26204-2_24（2026-05-18）
- 已读全文：https://link.springer.com/content/pdf/10.1007/978-3-032-26204-2_24.pdf
- PDF SHA256：`d8bd84f03da7e22eae760c8b82092b0952dd4eaafb9589b7928855b1be36cdeb`
- 阅读依据：正文1–17，18–19references；6配置5pair，10次平均；规则41296–63673；模型构建17.51–49.80s不要漏入查询总开销。

### JANUS: Cross-World, Cooperative Nested Virtualization for Secure Containers
- 正式出版：https://www.usenix.org/conference/osdi26/presentation/lai（2026-07）
- 已读全文：https://www.usenix.org/system/files/osdi26-lai.pdf
- PDF SHA256：`8960742b0d737976b9585da15fc91443b9d652c06dbff6fc8300e2d7d871e82b`
- 阅读依据：18pages无附录；8workloads，具体redis9.7/45.1%vsPVM/KVM；2681/2700vs16002cycles；不可说无需改宿主，实际1662L0、3702L1、264L2行。

### ARGUS: Defending Against Multimodal Indirect Prompt Injection via Steering Instruction-Following Behavior
- 正式出版：https://openaccess.thecvf.com/content/CVPR2026/html/Lu_ARGUS_Defending_Against_Multimodal_Indirect_Prompt_Injection_via_Steering_Instruction-Following_CVPR_2026_paper.html（2026-06）
- 已读全文：https://openaccess.thecvf.com/content/CVPR2026/papers/Lu_ARGUS_Defending_Against_Multimodal_Indirect_Prompt_Injection_via_Steering_Instruction-Following_CVPR_2026_paper.pdf
- PDF SHA256：`b4dc0de1a72692338fc3f30caac04d61a843624f0db7168351e57aeacd9782a7`
- 阅读依据：正文10+supp5全读。两个主模型三模态，补充3模型；4A800，额外3/6/4ms。近零包含后滤拒答，非只steering。训练10,312/18,536/8,107；验证测试各1000。

### Privacy Collapse: Benign Fine-Tuning Can Break Contextual Privacy in Language Models
- 正式出版：https://doi.org/10.18653/v1/2026.acl-long.400（2026-07-02）
- 已读全文：https://aclanthology.org/2026.acl-long.400.pdf
- PDF SHA256：`d6a7d8da11f772272eed5d217ffcd259dc2e68993339c97fca575b81c0fae345`
- 阅读依据：全文23含附录。H1靠谱数值；4.1控制<1.5%与H1多模型冲突；4.3安全atmost2%与图4最高4.2冲突。K3明确ci_norm_violated/边界跨越说明合成不是严格benign。隐私指标下降非所有数据泄漏比例。

## 保留的问题

- 攻击树：正文树数与成对比较数有差异；避免据此计算额外结果。作者稿保留模板占位，正式时间来自 DOI。
- SafeCalib：原始数据归档入口缺失；数据可用性声明与实验描述冲突。CA-ECE 按实际错误率平均公式解释。
- DNS：结论与表 V 的浏览器 F1 不一致；采用表 V 结果。组件及查询计数不自行拼接为新结论。
- NFC：部分处理组件数量加和不一致；应用层送达率与最终业务效果分别记录。
- Privacy Collapse：K3 合成生成指令明确含越界取用信息要求，需澄清正文纯良性数据说法；对照退化概括与 H1 数字存在差异。

## 作者名称

中国作者尚缺少与中文姓名一一对应的权威证据，暂保留论文英文署名。作者所属机构以论文首页为据；已有规范名称复用事实表。后续核查主页时再补中文名，不凭拼音推断。

## 行业选择

完整阅读 Talos 11 月 25 日行为分析与 CISA 11 月 27 日 KEV 更新，选入 2 条。微软与 Unit 42 相近报道保留检索记录，本期未选入。Talos 的活动归因和技术迁移解释明确归属于文章作者。

## 完成检查

10 篇卡片均含 14 个规定字段和 2 个名词解释；每篇一个主领域、3 个受控标签。10 篇按 DOI、arXiv、URL 和规范标题去重。Easycatch 使用 skill v4 并由同次精读记录保存；来源摘要随后计算。行业两条均包含证据、局限及商业利益。未取得全文的候选继续留在来源审计与 watchlist。

## 实体核验补充

新增 13 个机构、58 位学者；复用已有 Daniel Gruss 及其他机构的稳定 ID。香港城市大学官方个人页核验“趙晴川”，SFU 官方成员页链接的个人主页核验“武建亮”，已同步显示名与主页。其余尚缺一一对应中文证据的署名保留英文。跨国企业及 Parameter Lab 的论文署名地点未明确，不填地图国别；阿里云与企业上级归并关系保留后续核验。
