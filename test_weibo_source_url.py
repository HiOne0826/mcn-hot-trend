from app.crawler.weibo import fetch_weibo_trends
from app.processor.dedup import deduplicate_trends
from app.processor.sorter import sort_trends_by_heat_increase
from app.evaluator.rule_based import evaluate_trend

# 测试微博爬虫
print("测试微博爬虫...")
weibo_trends = fetch_weibo_trends()
print(f"微博数据数量: {len(weibo_trends)}")

# 检查微博数据
print("\n检查微博数据...")
for i, trend in enumerate(weibo_trends[:5]):
    print(f"第{i+1}条: {trend.get('keyword')} (source_url: {trend.get('source_url')})")

# 测试去重
print("\n测试去重...")
unique_trends = deduplicate_trends(weibo_trends)
print(f"去重后数据数量: {len(unique_trends)}")

# 检查去重后的数据
print("\n检查去重后的数据...")
for i, trend in enumerate(unique_trends[:5]):
    print(f"第{i+1}条: {trend.get('keyword')} (source_url: {trend.get('source_url')})")

# 测试排序
print("\n测试排序...")
sorted_trends = sort_trends_by_heat_increase(unique_trends)
print(f"排序后数据数量: {len(sorted_trends)}")

# 检查排序后的数据
print("\n检查排序后的数据...")
for i, trend in enumerate(sorted_trends[:5]):
    print(f"第{i+1}条: {trend.get('keyword')} (source_url: {trend.get('source_url')})")

# 测试评估
print("\n测试评估...")
evaluated_trends = [evaluate_trend(trend) for trend in sorted_trends]
print(f"评估后数据数量: {len(evaluated_trends)}")

# 检查评估后的数据
print("\n检查评估后的数据...")
for i, trend in enumerate(evaluated_trends[:5]):
    print(f"第{i+1}条: {trend.get('keyword')} (source_url: {trend.get('source_url')})")

print("\n测试完成！")