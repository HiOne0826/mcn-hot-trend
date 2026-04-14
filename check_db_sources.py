import sqlite3

# 连接数据库
conn = sqlite3.connect('/app/data/hot_trends.db')
cursor = conn.cursor()

# 查询最新的5条数据
cursor.execute('SELECT id, keyword, sources, platforms FROM hot_trends ORDER BY id DESC LIMIT 5;')
latest_data = cursor.fetchall()

# 输出结果
print("数据库中的最新5条数据:")
for row in latest_data:
    print(f"ID: {row[0]}, 关键词: {row[1]}, sources: {row[2]}, 平台: {row[3]}")

conn.close()