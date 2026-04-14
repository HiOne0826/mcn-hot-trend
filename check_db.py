import sqlite3
import json

# 连接数据库
conn = sqlite3.connect('/app/data/hot_trends.db')
cursor = conn.cursor()

# 查询最新的10条数据
cursor.execute('SELECT keyword, platforms, heat_current, sources FROM hot_trends ORDER BY id DESC LIMIT 10;')
latest_data = cursor.fetchall()

# 查询各平台的热度统计
cursor.execute('SELECT platforms, COUNT(*), AVG(heat_current), MAX(heat_current) FROM hot_trends GROUP BY platforms;')
platform_stats = cursor.fetchall()

# 输出结果
print("最新10条数据:")
for row in latest_data:
    print(f"关键词: {row[0]}, 平台: {row[1]}, 热度: {row[2]}, 来源: {row[3]}")

print("\n各平台热度统计:")
for row in platform_stats:
    print(f"平台: {row[0]}, 数量: {row[1]}, 平均热度: {row[2]:.0f}, 最高热度: {row[3]}")

conn.close()