import json
import sqlite3

# 连接数据库
conn = sqlite3.connect('/app/data/hot_trends.db')
cursor = conn.cursor()

# 查询最新的10条数据，按创建时间降序排序
cursor.execute('SELECT id, keyword, sources, platforms, created_at FROM hot_trends ORDER BY created_at DESC LIMIT 10;')
latest_data = cursor.fetchall()

# 输出结果
print("数据库中的最新10条数据 (按创建时间排序):")
for row in latest_data:
    print(f"ID: {row[0]}, 关键词: {row[1]}, sources: {row[2]}, 类型: {type(row[2])}, 平台: {row[3]}, 创建时间: {row[4]}")

# 检查是否有来源URL
print("\n检查是否有来源URL:")
for i, row in enumerate(latest_data):
    if "https://" in str(row[2]):
        print(f"第{i+1}条数据有URL: {row[2]}")
    else:
        print(f"第{i+1}条数据没有URL: {row[2]}")

# 尝试解析sources字段
print("\n尝试解析sources字段:")
for i, row in enumerate(latest_data):
    try:
        parsed = json.loads(row[2])
        print(f"第{i+1}条数据的sources字段是一个JSON: {parsed}, 类型: {type(parsed)}")
    except:
        print(f"第{i+1}条数据的sources字段不是一个JSON: {row[2]}")

conn.close()