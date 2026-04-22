import pandas as pd

# 读取QA.csv和QA1.csv文件
df_qa = pd.read_csv('QA.csv', encoding='utf-8-sig', dtype=str)
df_qa1 = pd.read_csv('QA1.csv', encoding='utf-8-sig', dtype=str)

# 打印原始数据行数
print(f"QA.csv行数: {len(df_qa)}")
print(f"QA1.csv行数: {len(df_qa1)}")

# 生成唯一标识（session_id + 段落序号）
qa_keys = set(zip(df_qa['session_id'], df_qa['段落序号']))
qa1_keys = set(zip(df_qa1['session_id'], df_qa1['段落序号']))

# 找出两个表中重复的键
common_keys = qa_keys.intersection(qa1_keys)

print(f"\nQA和QA1中重复的记录数: {len(common_keys)}")

if len(common_keys) > 0:
    print("\n重复的session_id和段落序号组合:")
    # 显示前10个重复的键作为示例
    for key in list(common_keys)[:10]:
        print(f"session_id: {key[0]}, 段落序号: {key[1]}")
    
    if len(common_keys) > 10:
        print("... 更多重复记录")
else:
    print("\nQA和QA1中没有重复的记录")

# 检查重复记录的详细信息
if len(common_keys) > 0:
    print("\n重复记录详情:")
    # 从QA中提取重复记录
    qa_duplicate_mask = df_qa.apply(lambda row: (row['session_id'], row['段落序号']) in common_keys, axis=1)
    qa_duplicates = df_qa[qa_duplicate_mask]
    
    # 从QA1中提取重复记录
    qa1_duplicate_mask = df_qa1.apply(lambda row: (row['session_id'], row['段落序号']) in common_keys, axis=1)
    qa1_duplicates = df_qa1[qa1_duplicate_mask]
    
    # 显示重复记录的关键信息
    print("\nQA中的重复记录:")
    print(qa_duplicates[['session_id', '段落序号', '采集日期', '采集时间']].head())
    
    print("\nQA1中的重复记录:")
    print(qa1_duplicates[['session_id', '段落序号', '采集日期', '采集时间']].head())
