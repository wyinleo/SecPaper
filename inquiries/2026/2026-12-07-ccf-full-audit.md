# 全库CCF来源复核（2026-12-07）

前次仅检查W50以后新增记录，历史条目仍进入公开目录。本次统一全库公开资格校验，移除周次豁免。

## 结果

- 内部索引保留238条及其精读；公开目录保留197条。
- 41条移出公开目录：31条预印、3条workshop，以及7条非A类来源。
- 所有公开输出同步过滤，包括论文卡片、搜索与学术关系；来源图使用过滤后的数据计算。历史周次显示实际保留数量，W50仍为10篇。
- 原有周报保留历史阅读过程；过滤原因逐条保存在索引及本审计JSON，后续取得合格正式证据时原ID复核恢复。

## 来源与范围

- [CCF正式发布说明](https://www.ccf.org.cn/Academic_Evaluation/By_category/2026-03-31/870181.shtml)要求会议论文为Full/Regular paper，列明workshop与Findings等排除类型。
- [2026目录PDF镜像](https://scdm-shu.github.io/ccf/2026-CCF-Ranking.pdf)：第14页CoNEXT为B，第18页TOPS为B；全目录未检出HOST、SaTML、WACV、OzCHI与AI and Ethics，未给这些来源编造B/C等级。
- [NeurIPS 2025赛道官方说明](https://neurips.cc/Conferences/2025/CallForDatasetsBenchmarks)与三篇逐篇论文集页面确认Datasets and Benchmarks为主会论文集完整论文，予以保留。SECODEPLT题名按正式页同步更正为Code GenAI。
- 本次复核现有来源元数据及目录等级；预印待发表状态沿用原始证据，不把来源未核实的条目强行定级。

## 移出公开目录的正式来源与workshop

|论文ID|来源|原因|
|---|---|---|
|arxiv-2607-18063-adaptive-adversaries|Second Workshop on Agents in the Wild: Safety, Security, and Beyond (NeurIPS 2026)|伴随workshop不继承主会CCF等级。|
|arxiv-2607-16487-fuzz-emup|IEEE HOST 2026|当前CCF A目录未收录该来源；CoNEXT与TOPS为B类，其余来源未在2026目录中检出。|
|arxiv-2608-08939-not-a11y|AGENT-SEC 2026|伴随workshop不继承主会CCF等级。|
|satml26-debenedetti-camel|IEEE SaTML 2026|当前CCF A目录未收录该来源；CoNEXT与TOPS为B类，其余来源未在2026目录中检出。|
|arxiv-2610-41642-tadp|WACV 2027|当前CCF A目录未收录该来源；CoNEXT与TOPS为B类，其余来源未在2026目录中检出。|
|arxiv-2611-17520-weakest-agent|Meta-Agents Workshop 2026|伴随workshop不继承主会CCF等级。|
|conext26-stoeger-authenticated-browsing|CoNEXT 2026 / PACMNET|当前CCF A目录未收录该来源；CoNEXT与TOPS为B类，其余来源未在2026目录中检出。|
|ozchi26-nansen-age-verification|OzCHI 2026|当前CCF A目录未收录该来源；CoNEXT与TOPS为B类，其余来源未在2026目录中检出。|
|tops26-schiele-attack-tree-distance|TOPS|当前CCF A目录未收录该来源；CoNEXT与TOPS为B类，其余来源未在2026目录中检出。|
|aiethics26-hafeez-safecalib|AI and Ethics|当前CCF A目录未收录该来源；CoNEXT与TOPS为B类，其余来源未在2026目录中检出。|

## 校验与影响

- 构建与数据检查通过，36项Python测试通过；地图、懒加载和统计脚本的现有JavaScript检查通过。回归用例覆盖历史非A条目重新混入、出处变化后旧排除记录失效，以及公开详情/搜索/关系图均无排除条目ID。
- 公开来源统计、顶会计分与目录共用同一CCF来源表；补齐原计分器遗漏的OSDI、PLDI等合格系列。197篇包含194篇会议论文与3篇TOSEM期刊论文。
- 历史周报目录按实际合格数量重算：W48与W49各8篇，W47为2篇，W45为1篇；W46现有记录全为预印，保留内部周报并从公开空目录移出。W50仍为10篇。
- 原有7处用户修改保留；本次只暂存新增校验及相关展示、数据和审计文件。无新增云资源或付费服务采购；实际模型与Actions账单不可见。
