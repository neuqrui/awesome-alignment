# 独立复核

请先阅读[人工审查手册](../docs/screening.zh.md)。pilot_reviewer_1.csv 和 pilot_reviewer_2.csv 各含同一批 25 条试筛记录，取自当前两张正式表的前 25 行。试筛后冻结规则并在正式表重新判断。

本地用 Python 3.9 以上运行 `MAKE_FORMS=1 python3 scripts/build.py`。生成的 public_reviewer_1.csv 和 public_reviewer_2.csv 覆盖公开数据库检索并去重后的全部候选条目，不显示机器优先级和原审计结论。分开交给两位读者，独立记录协议版本和判断。初筛用 include、exclude 或 uncertain，待定项进入全文复审。全文明确排除理由和原文定位。裁决前保留原始分歧，裁决另填 public_adjudication.csv。CSV 只保存在本地，不纳入 Git。脚本按 paper_id 保留已有填写内容。

在预备试筛后再冻结下一轮标准。对同一研究的预印本与会议版做归并，保留差异。先单独标注多模态工作、推理诊断、部署防护和安全训练，再判定能否支持对应的安全主张。所有 published 和 preprint 计数需要复核来源与版本。
