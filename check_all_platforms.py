import sqlite3

# 连接数据库
conn = sqlite3.connect('/app/data/hot_trends.db')
cursor = conn.cursor()

# 检查所有平台的数据
platforms = ['微博', '百度', '知乎', '抖音']
for platform in platforms:
    cursor.execute('SELECT id, keyword, sources, platforms, created_at FROM hot_trends WHERE platforms = ? ORDER BY id DESC LIMIT 3;', (platform,))
    results = cursor.fetchall()
    print(f"\n平台: {platform}")
    for row in results:
        print(f"ID: {row[0]}, 关键词: {row[1]}, sources: {row[2]}, 平台: {row[3]}, 创建时间: {row[4]}")

conn.close()