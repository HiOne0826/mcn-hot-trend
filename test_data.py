from app.crawler.weibo import fetch_weibo_trends
from app.evaluator.rule_based import evaluate_trend

# 测试微博爬虫
trends = fetch_weibo_trends()
print(f"微博爬虫返回的数据数量: {len(trends)}")

# 测试评估函数
if trends:
    evaluated_trend = evaluate_trend(trends[0])
    print("\n评估后的趋势数据:")
    print(f"关键词: {evaluated_trend.get('keyword')}")
    print(f"热度: {evaluated_trend.get('heat_current')}")
    print(f"平台: {evaluated_trend.get('platform')}")
    print(f"来源URL: {evaluated_trend.get('source_url')}")
    print(f"AI瓜级: {evaluated_trend.get('ai_level')}")
    print(f"AI类目: {evaluated_trend.get('ai_category')}")
    print(f"AI风险等级: {evaluated_trend.get('ai_risk_level')}")
    print(f"AI推荐账号类型: {evaluated_trend.get('ai_recommend_account_type')}")
