# W52 维护核验

[历史回查](2026-W52-history.json)核对 211 条书目。首轮 179 条题名对应，其余经重试、作者比对和替代来源恢复。题名匹配仅用于书目核对。未发现有足够证据升级为主会或正式期刊的历史预印。

- W42 三个正式题名修正对应 [NDSS](https://doi.org/10.14722/ndss.2026.240483)、[FSE 论文一](https://doi.org/10.1145/3808178) 和 [FSE 论文二](https://doi.org/10.1145/3797129)。三者作者顺序与库内一致。
- W38 [EnchTable v2](https://arxiv.org/abs/2511.09880v2) 于 12 月 16 日上传，W42 [NPM v3](https://arxiv.org/abs/2603.27549v3) 于 11 月 20 日上传。对比相邻稿件，原精读引用的核心数值仍能定位，未以版本号认定实质变化。
- W47 [搜索匿名研究 v3](https://arxiv.org/abs/2611.17012v3) 增加时间窗口对照，[ReA-Bench v6](https://arxiv.org/abs/2611.16493v6) 新版扩充审计对照。已根据新版表格更新原卡及 Easycatch。这两项保留内部预印状态。
- 三条行业记录分别对应 [Unit 42 云端身份事件](https://unit42.paloaltonetworks.com/identity-extortion-cloud-lateral-movement/)、[Open VSX 调查](https://unit42.paloaltonetworks.com/open-vsx-solidity-malware-ethereum/) 与 [CISA 12 月 18 日公告](https://www.cisa.gov/news-events/alerts/2026/12/18/cisa-adds-10-known-exploited-vulnerabilities-catalog)。

## 作者与单位

本期 84 位作者，新增 78 条学者记录、22 家单位，保留历史稳定 ID。ContextLens 作者的论文邮箱与本人主页对应。ARGUS 同名作者也署名北航，缺直接交叉证据，暂独立计数。后续优先核查两篇论文的共同身份。复用悉尼大学、苏黎世联邦理工学院与香港科技大学既有实体。

|署名|本期核验显示名|依据|
|---|---|---|
|Marco Alecci|Marco Alecci|[核验页](https://orbilu.uni.lu/profile?uid=50065122)|
|Jacques Klein|Jacques Klein|[核验页](https://jacquesklein2302.github.io/publications/publicationsPerYear)|
|Jiayuan Zhou|Jiayuan Zhou|[核验页](https://www.jiayuanzhou.com/)|
|Hui Zou|邹慧|[核验页](https://www.cnic.cas.cn/yjsjy/202506/t20250612_7802398.html)|
|Yanbiao Li|李彦彪|[核验页](https://english.cnic.cas.cn/scientists/)|
|Collins W. Munyendo|Collins W. Munyendo|[核验页](https://collinsmunyendo.github.io/publications.html)|
|Haoran Li|李浩然|[核验页](https://teapotliid.github.io/)|
|Sirui Han|韓斯睿|[核验页](https://researchportal.hkust.edu.hk/en/persons/sirui-han/)|
|Yangqiu Song|宋陽秋|[核验页](https://cse.hkust.edu.hk/admin/people/faculty/profile/yqsong?u=yqsong)|
|Kang-Yang Huang|黃康洋|[核验页](https://aimm.cmlab.csie.ntu.edu.tw/member.html)|
|Yu-Wen Tseng|曾昱文|[核验页](https://aimm.cmlab.csie.ntu.edu.tw/member.html)|
|Hong-Han Shuai|帥宏翰|[核验页](https://scholar.nycu.edu.tw/zh/persons/hong-han-shuai/)|
|Wen-Huang Cheng|鄭文皇|[核验页](https://www.csie.ntu.edu.tw/~wenhuang/)|

待核验中文名及本人页按实际英文署名保留。各论文剩余未登记主页的作者如下，包含无需中文名的外语署名。

- TaskFlow
  - Marc Miltenberger、Steven Arzt、Tegawendé F. Bissyandé
- Revisiting Vulnerability Patch Identification on Data in the Wild
  - Ivana Clairine Irsan、Ratnadira Widyasari、Ting Zhang、Huihui Huang
  - Ferdian Thung、Yikun Li、Lwin Khin Shar、Eng Lieh Ouh
  - Hong Jin Kang
- Detecting Protracted Vulnerabilities in Open Source Projects
  - Arjun Sridharkumar、Sara Al Hajj Ibrahim、Yuliang Wang、Safwat Hassan
  - Ahmed E. Hassan、Shurui Zhou
- PathProb
  - Yingqian Hao、Lu Zhou、Yuxuan Chen
- “I Wonder if These Warnings are Accurate”
  - Veronica A. Rivera、Jackie Hu、Emmanuel Tweneboah、Amna Shahnawaz
  - Karen Sowon、Dilara Keküllüoğlu、Marcos Silva、Yue Deng
  - Mercy Omeiza、Gayatri Priyadarsini Kancherla、Maria Rosario Niniz Silva、Abhishek Bichhawat
  - Maryam Mustafa、Francisco Marmolejo-Cossio、Elissa M. Redmiles、Yixin Zou
- Anchors that Don't Lift
  - Ritwik Badola、Rajdeep Ghosh、Ashita Gupta、Chester Rebeiro
  - Mainack Mondal
- Lex
  - François Hublet、Jakob Merane、Jonas Degelo、Wei-En Hsieh
  - Srđan Krstić、David Basin
- Extracting Database Access-Control Policies from Web Applications
  - Wen Zhang、Dev Bali、Jamison Kerney、Aurojit Panda
  - Scott Shenker
- ContextLens
  - Yulin Chen、Huihao Jing、Wenbin Hu、Tsz Ho Li
  - Chanhou Lou、Hong Ting Tsang
- TriDF
  - Jian-Yu Jiang-Lin、Kang-Yang Huang、Ling Zou、Ling Lo
  - Sheng-Ping Yang、Yu-Wen Tseng、Kun-Hsiang Lin、Chia-Ling Chen
  - Yu-Ting Ta、Yan-Tsung Wang、Po-Ching Chen、Hongxia Xie

## 本地验证

- 构建和检查通过。217 篇公开记录、217 份 Easycatch、6 个主领域、87 条行业观点。关系图覆盖 217/217，285 家单位，1,075 位学者，625 条合作边。三组会议已核验下界 209 篇，学者最近论文最多 3 篇。
- 37 项 Python 和 5 项 JavaScript 测试通过。Chrome 在 1440×900 和 390×844 两种尺寸下验证本期 10 张卡片、实际日期和三类入口。论文到学者、最近论文返回、同一论文回环、排行、详情词条和全文检索均通过。
- 首次运行的停止理由已纠正。提前同步远端 8 次访问量图表提交，原有七个用户改动文件单独保留。发布状态以 GitHub Actions 和公开页面复核为准。
