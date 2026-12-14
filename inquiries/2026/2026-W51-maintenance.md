# 2026-W51 维护与发布审计

## 历史回查

原存量 238 条中应查 201 条，全部发起请求；初次 105 条取得可读元数据，重试后 171 条可读，30 条访问受限。未发现具有充分正式证据、需要升级接收状态的历史条目。完整请求与结果见 `2026-W51-history.json`。

- AGENTSAFE：原 arXiv 2506.14967 对应无关物理论文，已根据[正确记录](https://arxiv.org/abs/2506.14697)的标题及全部作者修正为 2506.14697，并同步 W43 原卡链接。
- MIP：根据[arXiv 版本历史](https://arxiv.org/abs/2503.10809)补记 2026-01-27 v3，索引和 W40 时间线同步；保留原正式版本精读，新稿差异待查。
- Revelio 与 Secure Logging 的标题存在预印稿到正式版的变动，未建立重复条目。Attack Tree Distance 的作者稿注释内部存在版本说明矛盾，需出版稿对照，仍为既有 CCF-B 排除条目。

### 访问待查清单

|条目|来源|状态|
|---|---|---|
|ccs25-todt-bfid|[原入口](https://doi.org/10.1145/3719027.3765062)|403；重试未取得完整元数据|
|ccs25-zhang-uabscan|[原入口](https://doi.org/10.1145/3719027.3765199)|403；重试未取得完整元数据|
|ccs25-hao-syzspec|[原入口](https://doi.org/10.1145/3719027.3744811)|403；重试未取得完整元数据|
|ccs25-kim-jenga|[原入口](https://doi.org/10.1145/3719027.3765217)|403；重试未取得完整元数据|
|arxiv-2610-40716-module-shadowing|[原入口](https://arxiv.org/abs/2610.40716)|连接失败；重试未取得完整元数据|
|arxiv-2610-40744-clic|[原入口](https://arxiv.org/abs/2610.40744)|连接失败；重试未取得完整元数据|
|arxiv-2610-41307-erase|[原入口](https://arxiv.org/abs/2610.41307)|连接失败；重试未取得完整元数据|
|arxiv-2610-38789-federated-selection|[原入口](https://arxiv.org/abs/2610.38789)|连接失败；重试未取得完整元数据|
|arxiv-2610-38595-risk-landscape|[原入口](https://arxiv.org/abs/2610.38595)|连接失败；重试未取得完整元数据|
|arxiv-2610-38543-privacy-assessment|[原入口](https://arxiv.org/abs/2610.38543)|连接失败；重试未取得完整元数据|
|arxiv-2611-06135-sbvul|[原入口](https://arxiv.org/abs/2611.06135)|连接失败；重试未取得完整元数据|
|arxiv-2611-08281-multimodal-sea|[原入口](https://arxiv.org/abs/2611.08281)|连接失败；重试未取得完整元数据|
|arxiv-2611-08811-thought-injection|[原入口](https://arxiv.org/abs/2611.08811)|连接失败；重试未取得完整元数据|
|arxiv-2611-08884-audience-privacy|[原入口](https://arxiv.org/abs/2611.08884)|连接失败；重试未取得完整元数据|
|arxiv-2611-11305-intent-auditing|[原入口](https://arxiv.org/abs/2611.11305)|连接失败；重试未取得完整元数据|
|arxiv-2611-06629-glasswing-evidence|[原入口](https://arxiv.org/abs/2611.06629)|连接失败；重试未取得完整元数据|
|arxiv-2611-18442-cantraj|[原入口](https://arxiv.org/abs/2611.18442)|连接失败；重试未取得完整元数据|
|arxiv-2611-18312-magnetic-rail|[原入口](https://arxiv.org/abs/2611.18312)|连接失败；重试未取得完整元数据|
|arxiv-2611-18293-privacypr|[原入口](https://arxiv.org/abs/2611.18293)|连接失败；重试未取得完整元数据|
|arxiv-2611-17123-codeql-rewrites|[原入口](https://arxiv.org/abs/2611.17123)|连接失败；重试未取得完整元数据|
|arxiv-2611-18133-linera|[原入口](https://arxiv.org/abs/2611.18133)|连接失败；重试未取得完整元数据|
|arxiv-2611-17115-caplite|[原入口](https://arxiv.org/abs/2611.17115)|连接失败；重试未取得完整元数据|
|arxiv-2611-17520-weakest-agent|[原入口](https://arxiv.org/abs/2611.17520)|连接失败；重试未取得完整元数据|
|arxiv-2611-16493-rea-bench|[原入口](https://arxiv.org/abs/2611.16493)|连接失败；重试未取得完整元数据|
|tosem26-sajadi-ai-patches|[原入口](https://arxiv.org/abs/2507.02976)|连接失败；重试未取得完整元数据|
|ozchi26-nansen-age-verification|[原入口](https://arxiv.org/abs/2605.00368)|连接失败；重试未取得完整元数据|
|tosem26-mccormack-unsafe-rust|[原入口](https://arxiv.org/abs/2404.02230)|连接失败；重试未取得完整元数据|
|tosem26-li-state-update|[原入口](https://arxiv.org/abs/2508.06192)|连接失败；重试未取得完整元数据|
|sp26-luo-oauth-linking|[原入口](https://doi.org/10.1109/SP63933.2026.00128)|202；重试未取得完整元数据|
|sp26-thomas-riscy|[原入口](https://doi.org/10.1109/SP63933.2026.00192)|202；重试未取得完整元数据|

## 实体及分类

本期 10 篇共 48 位作者均映射稳定实体；新增 38 条学者记录，归并 Jorg/Jörg Schwenk 后实体表净增 37 条。新增 10 个单位，均有来源。7 位作者中文名由主页或学校页面核实，其他保留论文署名。Kun Wang [NTU] 与既有 Alibaba AAIG 同名实体分开，待有直接身份联系证据再考虑合并。

Jorg/Jörg Schwenk 归并至既有 `joerg-schwenk`；Zico Kolter 两个署名键共用原稳定 ID，按[本人主页](https://zicokolter.com/)统一显示名。构建器通过同一已登记实体 ID 校验署名别名，保留各篇原始 publication_name。

中国新单位使用官方中文名；深圳河套学院独立登记，两个深圳校区独立处理。Abel AI 和 Squirrel Ai Learning 只有论文署名作为本次所在地依据，国家字段留空，未按企业总部或学者姓名推断。

### 本期名称及主页核验结果

下表“论文证据”表示身份可对应原文，中文名或个人主页仍未核实；外文姓名保留拉丁字母。

|论文署名|显示名|主页／核验来源|
|---|---|---|
|Hua Yang|Hua Yang|[论文证据；主页待查](https://arxiv.org/pdf/2611.18293v1)|
|Alejandro Velasco|Alejandro Velasco|[论文证据；主页待查](https://arxiv.org/pdf/2512.07814v3)|
|Sen Fang|Sen Fang|[论文证据；主页待查](https://arxiv.org/pdf/2512.07814v3)|
|Bowen Xu|Bowen Xu|[主页已核验](https://www.bowenxu.me/)|
|Denys Poshyvanyk|Denys Poshyvanyk|[论文证据；主页待查](https://arxiv.org/pdf/2512.07814v3)|
|Letterio Galletta|Letterio Galletta|[论文证据；主页待查](https://link.springer.com/content/pdf/10.1007/978-3-032-26204-2_24.pdf)|
|Fuchen Ma|马福辰|[主页已核验](https://fcorleone.github.io/)|
|Yuqiao Yang|Yuqiao Yang|[论文证据；主页待查](http://wingtecher.com/themes/WingTecherResearch/assets/papers/paper_from_26/camveil_s%26p26.pdf)|
|Yuanliang Chen|Yuanliang Chen|[论文证据；主页待查](http://wingtecher.com/themes/WingTecherResearch/assets/papers/paper_from_26/camveil_s%26p26.pdf)|
|Yanyang Zhao|Yanyang Zhao|[论文证据；主页待查](http://wingtecher.com/themes/WingTecherResearch/assets/papers/paper_from_26/camveil_s%26p26.pdf)|
|Ting Chen|陈厅|[主页已核验](https://faculty.uestc.edu.cn/chenting/zh_CN/index.htm)|
|Yu Jiang|Yu Jiang|[主页已核验](https://sites.google.com/site/jiangyu198964/home)|
|Nurullah Erinola|Nurullah Erinola|[论文证据；主页待查](https://www.usenix.org/conference/usenixsecurity26/presentation/merget)|
|Marcel Maehren|Marcel Maehren|[论文证据；主页待查](https://www.usenix.org/conference/usenixsecurity26/presentation/merget)|
|Marcus Brinkmann|Marcus Brinkmann|[论文证据；主页待查](https://www.usenix.org/conference/usenixsecurity26/presentation/merget)|
|Jörg Schwenk|Jörg Schwenk|[论文证据；主页待查](https://www.usenix.org/conference/usenixsecurity26/presentation/erinola)|
|Xin’an Zhou|Xin’an Zhou|[主页已核验](https://xinanzhou.com/publications/)|
|Juefei Pu|Juefei Pu|[论文证据；主页待查](https://doi.org/10.1145/3719027.3744811)|
|Zhutian Liu|Zhutian Liu|[论文证据；主页待查](https://www.ndss-symposium.org/wp-content/uploads/2026-f1282-paper.pdf)|
|Zhiyun Qian|Zhiyun Qian|[主页已核验](https://www.cs.ucr.edu/~zhiyunq/)|
|Zhaowei Tan|Zhaowei Tan|[论文证据；主页待查](https://www.ndss-symposium.org/wp-content/uploads/2026-f1282-paper.pdf)|
|Srikanth V. Krishnamurthy|Srikanth V. Krishnamurthy|[论文证据；主页待查](https://www.ndss-symposium.org/wp-content/uploads/2026-f1282-paper.pdf)|
|Mathy Vanhoef|Mathy Vanhoef|[论文证据；主页待查](https://www.ndss-symposium.org/wp-content/uploads/2026-f1282-paper.pdf)|
|Christoph Bühler|Christoph Bühler|[论文证据；主页待查](https://me.cbue.ch/assets/papers/agentbound-fse-2026.pdf)|
|Matteo Biagiola|Matteo Biagiola|[论文证据；主页待查](https://me.cbue.ch/assets/papers/agentbound-fse-2026.pdf)|
|Luca Di Grazia|Luca Di Grazia|[论文证据；主页待查](https://me.cbue.ch/assets/papers/agentbound-fse-2026.pdf)|
|Guido Salvaneschi|Guido Salvaneschi|[论文证据；主页待查](https://me.cbue.ch/assets/papers/agentbound-fse-2026.pdf)|
|Binbin Gu|Binbin Gu|[主页已核验](https://tuzijun111.github.io/)|
|Yihua Hu|Yihua Hu|[论文证据；主页待查](https://tuzijun111.github.io/paper/VPJoin.pdf)|
|Wei Dong|Wei Dong|[论文证据；主页待查](https://web-cloak.github.io/)|
|Zheng Hui|Zheng Hui|[论文证据；主页待查](https://aclanthology.org/2026.acl-long.2130.pdf)|
|Yijiang River Dong|Yijiang River Dong|[论文证据；主页待查](https://aclanthology.org/2026.acl-long.2130.pdf)|
|Sanhanat Sivapiromrat|Sanhanat Sivapiromrat|[论文证据；主页待查](https://aclanthology.org/2026.acl-long.2130.pdf)|
|Ehsan Shareghi|Ehsan Shareghi|[论文证据；主页待查](https://aclanthology.org/2026.acl-long.2130.pdf)|
|Nigel Collier|Nigel Collier|[论文证据；主页待查](https://aclanthology.org/2026.acl-long.2130.pdf)|
|Baicheng Chen|陈柏成|[主页已核验](https://baichengdanny.github.io/)|
|Mingda Zhang|Mingda Zhang|[论文证据；主页待查](https://openaccess.thecvf.com/content/CVPR2026/papers/Chen_AdapAction_Adaptive_Target_Action_Backdoor_Attack_against_GUI_Agents_CVPR_2026_paper.pdf)|
|Min Zhang|张民|[主页已核验](https://zhangmin-nlp-ai.github.io/cn_homepage/)|
|Haizhou Li|李海洲|[主页已核验](https://sds.cuhk.edu.cn/teacher/498)|
|Baoyuan Wu|吴保元|[主页已核验](https://sai.cuhk.edu.cn/teacher/121)|
|Miao Yu|余淼|[主页已核验](https://ymm-mmy.github.io/)|
|Zhenhong Zhou|Zhenhong Zhou|[论文证据；主页待查](https://raw.githubusercontent.com/mlresearch/v306/main/assets/yu26bw/yu26bw.pdf)|
|Moayad Aloqaily|Moayad Aloqaily|[论文证据；主页待查](https://raw.githubusercontent.com/mlresearch/v306/main/assets/yu26bw/yu26bw.pdf)|
|Kun Wang|Kun Wang|[论文证据；主页待查](https://raw.githubusercontent.com/mlresearch/v306/main/assets/yu26bw/yu26bw.pdf)|
|Biwei Huang|Biwei Huang|[论文证据；主页待查](https://raw.githubusercontent.com/mlresearch/v306/main/assets/yu26bw/yu26bw.pdf)|
|Stephen Wang|Stephen Wang|[论文证据；主页待查](https://raw.githubusercontent.com/mlresearch/v306/main/assets/yu26bw/yu26bw.pdf)|
|Yueming Jin|Yueming Jin|[论文证据；主页待查](https://raw.githubusercontent.com/mlresearch/v306/main/assets/yu26bw/yu26bw.pdf)|
|Qingsong Wen|Qingsong Wen|[主页已核验](https://qingsongedu.github.io/)|

## 数据验证

- 公开论文 207 篇；Easycatch 207 篇；W51 10 篇；主领域 6 个；行业观点 84 条。
- 图谱覆盖 207/207 篇，262 个单位、997 位学者；202 篇纳入三组 CCF-A 会议计分，其他 5 篇保留公开但不计三组分数。
- 全部作者 ID 可解析；每位学者 recent_papers 最多 3 篇；无图谱自合作边。
- 新增 2 条微软行业观点，正文已阅读；来源集中原因及证据边界见 reading.md。
- 本期精读正文未在维护阶段补写或只刷新摘要；新增历史版本仅补记元数据。

## 构建与交互

- [x] `python3 scripts/build_site.py --check` 与正式构建通过。
- [x] 本地论文作者 → 学者 → 最近论文 → 返回通过，循环只有一个弹层且回退历史去重。
- [x] 排行 Jörg Schwenk 打开详情，归并后 5 篇、最近 3 篇。
- [x] 主卡保留真实正式日期；名词解释只在详情；顶部三种入口可见。
- [x] 桌面 1440×900 与手机 390×844 检查通过；手机页面宽度 390，无横向溢出，本期仅 10 张论文卡。正文搜索“240 纳秒”准确命中 BPFence，三种入口可用，浏览器控制台无错误。
- [x] 从 Git 暂存区导出独立副本，构建与 --check 均通过；别名双重规范化测试通过，无关身份仍被拒绝。
- [x] 内容提交 `80c4436aea87bf8250e03bdc489c3bdd4daa592c`，合并远端 9 条访问量提交后以 `a2899e5837e4608001f69b3fc3534a4038389f55` 推送 main；[Pages 49193659774](https://github.com/wyinleo/SecPaper/actions/runs/49193659774) 构建和部署均成功。普通公开首页及 data.js?v=16 返回本期 10 篇、全站 207 篇，资源版本 app.js?v=25 已更新。
- [x] 37 项 Python 回归测试通过；增加真实署名别名往返验证，旧测试的固定论文总数改为允许增长，同时保留排除项在所有公开资源中的缺席检查。
- [ ] 线上视觉复查：浏览器服务连续超时，最后返回会话失效；未声称完成。桌面与手机交互验证来自本地站点。

## 改动与资源

新增本期周报、精读及检索证据；维护事实与实体后重建图谱。前端修正其他 CCF-A 来源标签和已核验下界标签；构建器修复已登记同一实体的署名规范化校验。README 同步访客可见标签，长期规则未重复扩散。

保留运行前 7 个文件的用户改动；scripts/build_site.py 中仅暂存本任务两个修复块，用户注释与报错文案修改留在工作区。PDF 与临时解析依赖位于 `/private/tmp/papernote-w51`，未增加系统级依赖、云机器或 GPU，未购买服务，未执行攻击实验。API 计费金额未提供，无法量化。临时目录含下载、依赖及提交验证副本，当前约 247 MB。

## 发布后待办

本审计记录首轮内容发布的真实状态。随后的测试与审计提交 SHA、最终 Pages 状态在本次自动化最终报告及 memory 留档。下一期优先补齐全文缺口、重试 30 条历史来源，并复核未解决的身份与版本差异。
