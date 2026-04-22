import pandas as pd

# 读取QA1.csv文件
df_qa1 = pd.read_csv('QA1.csv', encoding='utf-8-sig', dtype=str)

# 按采集日期分组并统计数量
date_counts = df_qa1['采集日期'].value_counts().sort_index()

# 打印结果
print("QA1中各个日期的数据条数:")
print("-" * 40)
for date, count in date_counts.items():
    print(f"日期: {date}, 数据条数: {count}")
print("-" * 40)
print(f"总计: {len(df_qa1)}")
