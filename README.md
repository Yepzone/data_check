# 数据处理项目

## 项目简介

本项目是一个数据处理工具集，主要用于处理和分析CSV格式的数据文件，包含去重、比对和还原等操作。

## 脚本说明

- **check_qa_qa1_duplicates.py** — 检查 QA.csv 和 QA1.csv 之间的重复记录，基于 session_id + 段落序号匹配
- **count_qa1_by_date.py** — 统计 QA1.csv 中各日期的数据条数
- **remove_qa_dups.py** — 从 QA1.csv 中删除与 QA.csv 重复的行，基于 session_id + 段落序号匹配
- **restore_qa1.py** — 还原 QA1.csv 数据，同时创建 QA2.csv 作为备份，并比对 QA 与 QA2 的差异

## 数据文件

- **QA.csv** — 主数据文件
- **QA1.csv** — 处理中的数据文件（可能已去重）
- **QA2.csv** — 还原后的备份文件
- **03.csv** — 原始数据文件
- **march26_from_04.csv** — 3月26日备份数据
- **missing_in_01.csv / missing_in_02.csv** — 两表比对后的差异记录
- **resoure.csv** — 资源数据文件

## 重复数据判断规则

以"向下镜头视频链接"和"向前镜头视频链接"两列组合为准判断是否重复。

## 环境要求

- Python 3.x
- pandas

## 使用方法

```
python check_qa_qa1_duplicates.py
python count_qa1_by_date.py
python remove_qa_dups.py
python restore_qa1.py
```

## 注意事项

- 所有脚本使用 UTF-8 编码读写 CSV 文件
- 运行前请备份原始数据文件
