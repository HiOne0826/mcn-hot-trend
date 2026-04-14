import sqlite3

# 连接数据库
conn = sqlite3.connect('/app/data/hot_trends.db')
cursor = conn.cursor()

# 查询不同平台的数据
platforms = ['微博', '百度', '知乎', '抖音']
for platform in platforms:
    cursor.execute('SELECT sources FROM hot_trends WHERE platforms = ? ORDER BY id DESC LIMIT 3;', (platform,))
    results = cursor.fetchall()
    print(f"\n平台: {platform}")
    for row in results:
        print(f"sources: {row[0]}")

conn.close()