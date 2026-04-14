from app.crawler.baidu import fetch_baidu_trends
from app.evaluator.rule_based import evaluate_trend

baidu = fetch_baidu_trends()
print("原始数据:", baidu[:2])

for trend in baidu[:2]:
    evaluated = evaluate_trend(trend)
    print(f"\n关键词: {evaluated.get('keyword')}")
    print(f"原始热度: {trend.get('heat_current')}")
    print(f"评估后热度: {evaluated.get('heat_current')}")
    print(f"来源URL: {evaluated.get('source_url')}")