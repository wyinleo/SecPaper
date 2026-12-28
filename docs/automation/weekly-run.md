# 分篇试写与合并

从项目根目录运行。主编依次执行检索、分篇写稿、核稿合并。每个写稿会话只处理一篇公开论文。目录示意中的 WORK 指库外的本期工作目录，MANIFEST 是本期筛选记录的绝对路径。首次运行先创建 WORK，把核过的 PDF 放在其 raw 目录。Python 需提供 PyMuPDF，模型使用已登录 ChatGPT 的 Codex CLI。

## 锁定选择

先按检索分片审查全文身份、轨道和日期。参考 2026-W53 的 sources.json。保留三组的独立检索范围和来源缺口。selection 每条要有稳定 ID、正式记录和已读 PDF 的 URL、文件名与 SHA-256，并记录真实页数和分组。补选用 kind=supplement 和原发表日期。本期论文用 kind=current，另附 discovery_events，逐条提供 week、date、kind、source。实质更新另记版本和变化。期刊与行业报告单列。

## 逐篇写稿

先运行第一行，和账号列出的最新版正式 GPT 比对。后两行合为一条命令。只有通过来源和重复校验后，才会提交公开 PDF 的逐页图像。每轮都用 high 并复核实际路由。三轮输出按 ID 放在库外，涉及订阅的操作只在这里发生。

```sh
python3 scripts/weekly_writer.py
python3 scripts/weekly_writer.py --selection "$MANIFEST" --raw "$WORK/raw" \
  --out "$WORK/writers" --jobs 3
```

指定 --id 可只补一篇。已经完成的会话在正文、提示词指纹和模型仍相同时复用。恢复前核对错误原因。若写稿端已经答完却未保存，先核对原会话，避免重复收费。原始会话标识、逐页图片和未审稿不入库。用量以每篇最后一次完整会话的累计记录为准，避免把同一线程的三次累计数相加。

## 整期编辑

先逐篇打开 opening.json、continue.json 和 card.json。复核引文与证据页，检查长稿转折，删去导演提示，给读者直接看得懂的文字。仅在核稿后把原稿指纹写入本篇 reviewed_sha256。对照以下命令取得指纹，参数为作者目录。修改原稿会让指纹失效。

```sh
python3 scripts/weekly_issue.py --fingerprints "$WORK/writers"
```

参考 [编辑清单示例](../../templates/weekly-editorial.json)。示例只展示一篇的结构，正式清单须覆盖所有入选 ID。每篇记录作者单位与主题，dialogue 为审定的完整长稿，corrections 只覆盖需要编辑的卡片字段。复用已有实体，新实体须核实，新旧同名学者用论文级映射区分。主编补齐本期概览、和既有论文的关系、筛选说明及另外两类材料。

```sh
python3 scripts/weekly_issue.py --selection "$MANIFEST" --raw "$WORK/raw" \
  --writers "$WORK/writers" --editorial "$WORK/editorial.json" --out "$WORK/check-01"
python3 scripts/weekly_preview.py --issue "$WORK/check-01/issue.json" \
  --editorial "$WORK/editorial.json" --out "$WORK/index.html"
```

每次选择新的检查目录。整合程序核对同篇三轮、跨篇隔离、已审版本和证据落点，然后在副本构建站点，逐条比较历史卡片。直接打开单文件预览，无需 Web 服务。核查完整站点时使用本地 HTTP 服务。试跑到此结束。

正式任务仅在检查全部通过后由主编按副本差异合入本期新增事实，复核历史记录和运行前的工作区差异，按第二阶段更新候选清单。第三阶段单独执行维护与发布，禁止用副本覆盖整个工作区。
