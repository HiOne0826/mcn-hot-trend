import sqlite3

# 连接数据库
conn = sqlite3.connect('/app/data/hot_trends.db')
cursor = conn.cursor()

# 只查询微博平台的数据，按ID降序排序
cursor.execute('SELECT id, keyword, sources, platforms, created_at FROM hot_trends WHERE platforms = "微博" ORDER BY id DESC LIMIT 10;')
weibo_data = cursor.fetchall()

# 输出结果
print("微博平台的最新10条数据:")
for row in weibo_data:
    print(f"ID: {row[0]}, 关键词: {row[1]}, sources: {row[2]}, 平台: {row[3]}, 创建时间: {row[4]}")

# 检查最近的微博数据
if weibo_data:
    latest_id = weibo_data[0][0]
    print(f"\n最新微博数据ID: {latest_id}")
    
    # 检查是否有来源URL
    for i, row in enumerate(weibo_data):
        if "https://" in str(row[2]):
            print(f"第{i+1}条数据有URL: {row[2]}")
        else:
            print(f"第{i+1}条数据没有URL: {row[2]}")

conn.close()