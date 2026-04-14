import sqlite3

# 连接数据库
conn = sqlite3.connect('/app/data/hot_trends.db')
cursor = conn.cursor()

# 查询所有sources字段为["微博"]的数据
cursor.execute("SELECT id, keyword, sources, platforms, created_at FROM hot_trends WHERE sources = '[\"\\u5fae\\u535a\"]' LIMIT 10;")
old_data = cursor.fetchall()

# 输出结果
print("数据库中的旧数据 (sources = '[\"\\u5fae\\u535a\"]'):")
for row in old_data:
    print(f"ID: {row[0]}, 关键词: {row[1]}, sources: {row[2]}, 平台: {row[3]}, 创建时间: {row[4]}")

# 查询最新的10条数据，按ID降序排序
cursor.execute('SELECT id, keyword, sources, platforms, created_at FROM hot_trends ORDER BY id DESC LIMIT 10;')
latest_data = cursor.fetchall()

# 输出结果
print("\n数据库中的最新10条数据 (按ID排序):")
for row in latest_data:
    print(f"ID: {row[0]}, 关键词: {row[1]}, sources: {row[2]}, 平台: {row[3]}, 创建时间: {row[4]}")

conn.close()