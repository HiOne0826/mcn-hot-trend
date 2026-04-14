import sqlite3
from app.crawler.weibo import fetch_weibo_trends
from app.evaluator.rule_based import evaluate_trend

# 测试微博爬虫
weibo_trends = fetch_weibo_trends()
print(f"微博爬虫返回的数据数量: {len(weibo_trends)}")

if weibo_trends:
    # 获取第一条数据
    trend = weibo_trends[0]
    evaluated_trend = evaluate_trend(trend)
    
    print(f"\n原始数据 source_url: {trend.get('source_url')}")
    print(f"评估后数据 source_url: {evaluated_trend.get('source_url')}")
    print(f"评估后数据平台: {evaluated_trend.get('platform')}")
    
    # 直接向数据库中插入数据
    conn = sqlite3.connect('/app/data/hot_trend_test.db')
    cursor = conn.cursor()
    
    # 创建表
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS hot_trends (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        keyword TEXT NOT NULL,
        sources TEXT,
        heat_current INTEGER,
        platforms TEXT
    )
    ''')
    
    # 插入数据
    cursor.execute('''
    INSERT INTO hot_trends (keyword, sources, heat_current, platforms) 
    VALUES (?, ?, ?, ?)
    ''', (evaluated_trend.get('keyword'), evaluated_trend.get('source_url'), evaluated_trend.get('heat_current'), evaluated_trend.get('platform')))
    
    # 提交事务
    conn.commit()
    
    # 查询数据
    cursor.execute('SELECT * FROM hot_trends')
    result = cursor.fetchone()
    print(f"\n数据库中的数据:")
    print(f"ID: {result[0]}")
    print(f"关键词: {result[1]}")
    print(f"sources: {result[2]}")
    print(f"热度: {result[3]}")
    print(f"平台: {result[4]}")
    
    # 关闭连接
    conn.close()

print("\n测试完成！")