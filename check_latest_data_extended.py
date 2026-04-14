import sqlite3

# 连接数据库
conn = sqlite3.connect('/app/data/hot_trends.db')
cursor = conn.cursor()

# 查询最新的50条数据，按创建时间降序排序
cursor.execute('SELECT id, keyword, sources, platforms, created_at FROM hot_trends ORDER BY created_at DESC LIMIT 50;')
latest_data = cursor.fetchall()

# 输出结果
print("数据库中的最新50条数据 (按创建时间排序):")
for row in latest_data:
    print(f"ID: {row[0]}, 关键词: {row[1]}, sources: {row[2]}, 平台: {row[3]}, 创建时间: {row[4]}")

# 检查是否有来源URL
print("\n检查是否有来源URL:")
for i, row in enumerate(latest_data):
    if "https://" in str(row[2]):
        print(f"第{i+1}条数据有URL: {row[2]}")
    else:
        print(f"第{i+1}条数据没有URL: {row[2]}")

# 检查各平台的数据
print("\n检查各平台的数据:")
platform_counts = {}
for row in latest_data:
    platform = row[3]
    if platform not in platform_counts:
        platform_counts[platform] = 0
    platform_counts[platform] += 1

for platform, count in platform_counts.items():
    print(f"{platform}: {count} 条")

conn.close()