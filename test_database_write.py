import sqlite3
from app.crawler.weibo import fetch_weibo_trends
from app.evaluator.rule_based import evaluate_trend

# 测试微博爬虫
weibo_trends = fetch_weibo_trends()
print(f"微博爬虫返回的数据数量: {len(weibo_trends)}")

if weibo_trends:
    # 获取前5条数据
    for i, trend in enumerate(weibo_trends[:5]):
        evaluated_trend = evaluate_trend(trend)
        print(f"\n第{i+1}条:")
        print(f"关键词: {evaluated_trend.get('keyword')}")
        print(f"平台: {evaluated_trend.get('platform')}")
        print(f"source_url: {evaluated_trend.get('source_url')}")
        print(f"source_url类型: {type(evaluated_trend.get('source_url'))}")

# 直接向数据库中插入一条微博数据
print("\n测试数据库写入...")
if weibo_trends:
    trend = weibo_trends[0]
    evaluated_trend = evaluate_trend(trend)
    
    # 连接数据库
    conn = sqlite3.connect('/app/data/hot_trends.db')
    cursor = conn.cursor()
    
    # 插入数据
    cursor.execute('''
    INSERT INTO hot_trends (keyword, sources, heat_current, heat_1h_increase, platforms, ai_level, ai_category, ai_risk_level, ai_recommend_account_type, ai_suggestion, ai_confidence) 
    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    ''', (
        evaluated_trend.get('keyword'),
        evaluated_trend.get('source_url'),
        evaluated_trend.get('heat_current'),
        evaluated_trend.get('heat_1h_increase', 0),
        evaluated_trend.get('platform'),
        evaluated_trend.get('ai_level'),
        evaluated_trend.get('ai_category'),
        evaluated_trend.get('ai_risk_level'),
        evaluated_trend.get('ai_recommend_account_type'),
        evaluated_trend.get('ai_suggestion'),
        evaluated_trend.get('ai_confidence')
    ))
    
    # 提交事务
    conn.commit()
    
    # 查询刚刚插入的数据
    cursor.execute('SELECT * FROM hot_trends WHERE id = last_insert_rowid()')
    result = cursor.fetchone()
    print(f"\n插入的数据库数据:")
    print(f"ID: {result[0]}")
    print(f"关键词: {result[1]}")
    print(f"sources: {result[2]}")
    print(f"平台: {result[5]}")
    
    # 关闭连接
    conn.close()

print("\n测试完成！")