# W50 精读证据与待补充记录

检索窗口：2026-12-01 至 2026-12-07。阅读范围：10篇正文与关键附录；本次未复现实验或独立重证全部定理。Easycatch 的8点推理与两段正文在结构卡片写入前形成。

## 逐篇正文记录

| 论文 ID | 读取正文 | 页数 | 关键证据页 | 正文 SHA-256 |
|---|---|---:|---|---|
| dlt26-sakib-ownership | [全文](https://arxiv.org/pdf/2408.17184v1) | 30 | 16, 21, 23, 25, 26, 27 | `352a0565efa11010ab03ed350fc26f9a2ac710c2f08da5b2aa94920e13a86311` |
| tops26-tassa-distributed-mpc | [全文](https://www.openu.ac.il/Lists/MediaServer_Documents/Distributed_OT_and_OPE.pdf) | 41 | 10, 11, 13, 20, 21, 24, 25, 26 | `6bcd5da47af01cad21707e44183dfa4bb0bd1ca073b47a337c0c337c1476baa4` |
| ndss26-zhang-bacnet | [全文](https://www.ndss-symposium.org/wp-content/uploads/2026-s794-paper.pdf) | 18 | 6, 9, 10, 11, 12, 13, 14, 17, 18 | `c6a37099f55a888b32487ce68c7579afaf8d02c96bdeca3664c98ed96ed43471` |
| ccs26-zhou-porta | [全文](https://security.csl.toronto.edu/wp-content/uploads/2026/10/zhouz_ccs2026_porta.pdf) | 15 | 3, 6, 7, 8, 9, 10, 11, 13 | `049bfb66b42b16c15f5c36d3d89826eefab4195aee01c2fea7cd55a53bc1ef30` |
| sp26-thomas-riscy | [全文](https://misc0110.net/files/i2sc_sp26.pdf) | 18 | 4, 5, 6, 10, 11, 12, 13, 17, 18 | `1bf3924695872ade1beccfe0dc1015864e7a46c77161e01b99b6127881615db1` |
| usenix-sec26-spyridakis-health | [全文](https://www.usenix.org/system/files/usenixsecurity26-spyridakis.pdf) | 21 | 5, 6, 7, 8, 9, 10, 12, 13, 14 | `671daf439cbc98d9ac0424faf2d0cce1d91a3cf53c09327b26b8d9d4354016c6` |
| pldi26-hansen-memory-safety | [全文](https://arxiv.org/pdf/2507.11282v2) | 65 | 4, 5, 6, 11, 15, 16, 17, 18, 20, 22, 31, 34, 35, 54, 60 | `eb030877d370c18f55545f76c6c2e31f40387e8eaaa1ba5cfcd00a3148b901bf` |
| oopsla26-ziad-cufuzz | [全文](https://arxiv.org/pdf/2603.12485) | 28 | 7, 8, 11, 12, 13, 17, 20, 21, 22, 23, 25 | `a4e6213d971e8cc6496e22452830867a695fea42e790319529429680120ac323` |
| iclr26-chang-chatinject | [全文](https://arxiv.org/pdf/2509.22830v3) | 28 | 3, 4, 5, 9, 10, 15, 16, 17, 19, 20, 21 | `5663314dea6dbc4e91f801b5bb29b0564f45cdc87b54bc2c6f7f242442e4f76a` |
| icml26-yu-minim | [全文](https://raw.githubusercontent.com/mlresearch/v306/main/assets/yu26bq/yu26bq.pdf) | 17 | 1, 3, 4, 5, 6, 7, 8, 12, 13, 14 | `482bd9a17e8b27925899886cefced1049bb7fe8a7aabc0b1d310d5715c04820a` |
| issta26-bendrissou-repairfuzz | [全文](https://srg.doc.ic.ac.uk/files/papers/repairfuzz-issta-26.pdf) | 24 | 12 | `d6e060151fd052878742902cdf8e6f5b748dc7b784a2c537b0f2984d43a5f999` |
| icml26-kim-causalarmor | [全文](https://raw.githubusercontent.com/mlresearch/v306/main/assets/kim26bj/kim26bj.pdf) | 23 | 20 | `ab8f476c1f64276d78d46d6f93e000de015a437b70a07d897bc8e7fecb67263a` |

每篇已渲染并检查至少一个证据页面；cuFuzz 表3、ChatInject 表1、MINIM 表1—2的数值经图像核对。长证明论文阅读正文与关键证明段落，未逐行独立验证全部附录。

## 待人工补充论文正文

- 高优先级：VulnBridge，DOI [10.1145/3860539](https://doi.org/10.1145/3860539)，2026-12-01正式出版。需要完整方法、评估和作者单位页，暂未计入精读。
- 高优先级：“We Want to Quit but Can’t”，DOI [10.1145/3859275](https://doi.org/10.1145/3859275)，2026-12-05正式出版。需要完整用户研究方法与结论边界，暂未计入精读。

## 作者身份与规范名称

- 已核验罗军舟：[东南大学本人页](https://cse.seu.edu.cn/2019/0102/c23024a257045/page.htm)，英文名及邮箱与论文一致。
- 已核验凌振：[东南大学本人页](https://cs.seu.edu.cn/2019/0218/c10343a262969/page.htm)，英文名及邮箱与论文一致。
- 已核验张悦：[本人主页](https://yue.zyueinfosec.com/)，中文名、山东大学单位及邮箱一致；避免与其他同名作者合并。
- 福建福耀科技大学采用[教育主管部门公布的正式全称](https://jyt.fujian.gov.cn/jglb/gdjycsxwb/gjdt/202503/t20250314_6779526.htm)，英文对应以[学校官网](https://fyust.edu.cn/)和论文署名为据。
- Qiguang Zhang、Chongqing Lei 与 Xinwen Fu：本次保留英文署名，中文名尚缺本人一一对应证据。
- Zixu Zhou、Xiangyu Guo：本次保留英文，未推断中文名。
- Hexuan Yu、Chaoyu Zhang、Heng Jin、Shanghao Shi：按正文英文署名，中文名待核。
- Ning Zhang、Y. Thomas Hou、Wenjing Lou：按正文与现有身份记录保留英文，不自动翻译。

## 论文内部证据边界

- RISCy Cache Coherence 表8的部分提升差值与原始成功次数不符；卡片只记录原始成功率与时间，限定 AES T-table 实验。
- ChatInject 表1中 Grok-2 的多轮差值与10.4、1.6两个值不符，表2部分结果与表1有细微差异；本卡采用表1及附录E中一致的 Qwen-3 原始值。模板迁移与嵌入相似性仅支持行为关联，闭源模板结构保留推断边界。
- MINIM：要求补充训练测试是否按原始界面树分组、验证阈值数据划分、分域表10与全体表1如何汇总。第4节示例与公式对无关验证码的动作表述有差异，本卡按公式解释。图3高必要高敏感分组中大量 Keep 与文字解释的对应，需要预测分组口径说明；99.31%只表示节点保留。
- cuFuzz：43个缺陷为多配置并集，默认36个，持久35个；每配置3次24小时且报告最佳值，避免把资源总量误写为单卡24小时。
- PORTA：88.5%是按轮均值，226/252是归并后总量；两者分别使用。已知漏洞召回的11项可比子集与18项较宽集合分别报告。
- Health Connect：69/351是作者将全部设备外传输计为泄漏的口径，包含第一方服务；采集时全授权、受会员及设备条件筛选，真实违规需依据用途与声明继续判断。

## 行业阅读边界

两条精选均已读取可访问正文。重发邮件样本无法支持所有企业网关的通用绕过率；Neural Override 依据公开源码分析区分可工作函数、空实现和缺失模块。其他扫描源的可访问性见来源覆盖文件；本期行业来源集中于 Unit 42，后续优先补充独立研究或跨厂商复核。

## 第二阶段检查

- [x] 10篇有正文；缺正文项目单列且未补写。
- [x] 10张卡片14字段顺序完整，各有2个名词解释；方法示例与证据条件明确。
- [x] 10条 Easycatch 在原文阅读时形成，已保存并通过来源字段摘要检查。
- [x] 状态均为正式论文接收，时间线保留真实发表时间，10篇补充项统一归入W50。
- [x] 唯一主领域及受控标签已校验；作者与单位按正文匹配，中文歧义保留英文。
- [x] 索引按4种标识去重；2条行业内容含证据、限制与商业利益字段。

- 维护阶段核验：[李云峰本人页面](https://security.csl.toronto.edu/students/)明确标注 David Lie 与中文名，复用原稳定ID并补充主页。Chaoyu Zhang、Shanghao Shi 及两位 Virginia Tech 教授的主页经机构成员页链接核验。

## 历史回查补充与残余缺口

原始逐条审计见 `2026-W50-history.json`：193条目标均已尝试，首轮127条HTTP 200、66条超时或访问受限。随后通过浏览器检索重试了26条预印记录，恢复 RoleFuzzer、Silent Blindness、Weakest Agent、LinEra、Multimodal-SEA、Glasswing、CodeQL 和 CapLite 的元数据。搜索匿名化另有本次检索阶段取得的v2元数据。成功访问只代表本次来源可读，未自动推断其已正式发表；首轮失败且无补充证据者仍待核。

- Weakest Agent：[官方日程](https://meta-agents-workshop.github.io/)逐篇列出标题；按非归档 workshop 接收记录，12月11日活动尚未举行。复读[正文v1](https://arxiv.org/html/2611.17520v1)第3—4节、表1及第8节，移除过时的待核接收说明，复核并修订 Easycatch；没有写成NeurIPS主会接收。
- Multimodal-SEA：[v2正文](https://arxiv.org/html/2611.08281v2)已复核署名、第2—5节、表2—3与结论。Chi Him Zheng 对应原记录同一作者位置和单位，保留原稳定ID及旧署名别名；7.1—34.5%明确为中英任务合并结果。Easycatch 将“核验次数”修正为“核验覆盖”。
- [搜索匿名化v2](https://arxiv.org/abs/2611.17012v2)署名为 Benet Manzanares-Salor；同一论文同一作者位置，保留原ID。v2正文获取失败，卡片明确保留v1精读链接，实验结论未据摘要改写。
- [NPM检测器v3](https://arxiv.org/abs/2603.27549v3)为11月20日更新；[zkFuzz v3](https://arxiv.org/abs/2504.11961v3)为5月23日更新。本次补版本时间线，两篇新版PDF重试仍失败，具体版本差异待正文核对；既有实验分析未宣称已经完成新版逐节比对。
- 未恢复的预印来源包括：2610.36603、2611.09808、2611.09026、2611.10099；2611.04672、2610.40716、2610.40744、2610.41307；2610.38595、2610.38543、2611.06135、2611.08811；2611.08884、2611.11305、2611.18442、2611.18293、2611.16493。具体条目和错误见审计，后续继续回查。

## CCF纠正后的替补阅读

- RepairFuzz：13个确认缺陷为多配置并集；默认Full为8、Partial为7。完整正文与表2—3已读，参考文献未逐项追溯。
- CausalArmor：正文及关键附录已读，表1、表4分别对应不同环境。表1的88.87与附录C.3文字89.47存在差异，卡片采用表格；DoomArena受攻击任务效用均为0，良性效用单独报告。
- Google Cloud AI Research按正文署名登记，所在地未明确，国家字段留空。新增作者保留英文；已核验的主页写入实体表。
