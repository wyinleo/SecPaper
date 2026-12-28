# SecPaper 保存约定

`papers/easycatch.json` 是正式条目的唯一正文来源。顶层 `schema_version` 保持 1，`papers` 的键沿用 `papers/index.jsonl` 稳定 ID。格式由每篇的 `skill_version` 决定。v3、v4 保留原有两段短文，老条目不补长稿、不刷新版本或修订号。历史事实如需纠正，先回原文复核，仍沿用原格式。仅在用户明确要求迁移时才给历史稿换格式。

## 新增 v5

- `paragraphs` 存三个非空纯文本段落，第二段单独提出核心问题。
- `dialogue` 为按顺序排列的对象列表。每条有 `speaker` 和纯文本 `text`。三位说话人是主持人、小林、研究员。可穿插“图表”作为阅读注解，给出具体图号与读法，替换导演提示。正文要让没打开图片的读者也能读懂。
- `source_sha256` 使用项目 `scripts/build_site.py` 中的 `easycatch_source_hash(details)`，传入同次精读核对过的字段。摘要覆盖核心问题、方法与贡献、方法示例、实验与证据和局限与风险。它只标记事实变化。变化时复核该条目已有的各版正文，禁止只换摘要。
- `revision` 从 1 起，实际改写任一版时该篇递增一次。新稿 `skill_version` 为 5。新周报按项目模板另存列表导读和证据出处。两版 EasyCatch 不复制进周报，也不手改站点生成文件。

## 把审定稿转成数据

短稿用空行分段。长稿把角色写成单独一段，例如 `**小林**`，空行后写发言，注解用 `**图表**`。书目信息与原文链接使用原有精读字段。以下命令在技能目录运行，可用内置范文试验。命令只输出正文与格式版本，不写库。

```sh
python3 scripts/pack.py references/cost-short.md references/cost-long.md
```

把自己的两份文件作为参数，检查输出，补完来源摘要和修订号后只写本篇。两份 COST 范文来自 [原文](https://www.usenix.org/conference/hotos15/workshop-program/presentation/mcsherry)，短版数字可查 [图 6 与第 4.2 节](https://files.usenix.org/s3fs-public/cdn/hotos15-paper-mcsherry.pdf#page=4)。范文不计入论文库。另一份 [开场范文](opening.md) 对应 [Lost in the Middle](https://aclanthology.org/2024.tacl-1.9/)。

回项目根目录执行 `python3 scripts/build_site.py --check`。确认旧条目未受影响，新详情先显示短版，展开长版能跟着小林复述作者的核心贡献。只写试稿时不修改这些文件。
