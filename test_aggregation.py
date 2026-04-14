from app.crawler.weibo import fetch_weibo_trends
from app.crawler.baidu import fetch_baidu_trends
from app.crawler.zhihu import fetch_zhihu_trends
from app.crawler.douyin import fetch_douyin_trends
from app.processor.dedup import deduplicate_trends
from app.processor.sorter import sort_trends_by_heat_increase
from app.evaluator.rule_based import evaluate_trend

# 测试所有平台的爬虫
print("测试各平台爬虫...")
douyin_trends = fetch_douyin_trends()
weibo_trends = fetch_weibo_trends()
baidu_trends = fetch_baidu_trends()
zhihu_trends = fetch_zhihu_trends()

print(f"抖音: {len(douyin_trends)} 条")
print(f"微博: {len(weibo_trends)} 条")
print(f"百度: {len(baidu_trends)} 条")
print(f"知乎: {len(zhihu_trends)} 条")

# 测试数据聚合和处理
print("\n测试数据聚合和处理...")
all_trends = douyin_trends + weibo_trends + baidu_trends + zhihu_trends
print(f"合并后: {len(all_trends)} 条")

# 检查微博数据
print("\n检查微博数据...")
for i, trend in enumerate(weibo_trends[:5]):
    print(f"第{i+1}条微博数据:")
    print(f"关键词: {trend.get('keyword')}")
    print(f"平台: {trend.get('platform')}")
    print(f"source_url: {trend.get('source_url')}")
    print(f"source_url类型: {type(trend.get('source_url'))}")

# 测试去重
print("\n测试去重...")
unique_trends = deduplicate_trends(all_trends)
print(f"去重后: {len(unique_trends)} 条")

# 检查去重后的数据
print("\n检查去重后的数据...")
weibo_count = 0
for i, trend in enumerate(unique_trends[:20]):
    if trend.get('platform') == '微博':
        weibo_count += 1
        print(f"第{i+1}条去重后数据:")
        print(f"关键词: {trend.get('keyword')}")
        print(f"平台: {trend.get('platform')}")
        print(f"source_url: {trend.get('source_url')}")

print(f"\n去重后微博数据数量: {weibo_count}")

# 测试排序
print("\n测试排序...")
sorted_trends = sort_trends_by_heat_increase(unique_trends)
print(f"排序后: {len(sorted_trends)} 条")

# 检查排序后的数据
print("\n检查排序后的数据...")
weibo_count = 0
for i, trend in enumerate(sorted_trends[:20]):
    if trend.get('platform') == '微博':
        weibo_count += 1
        print(f"第{i+1}条排序后数据:")
        print(f"关键词: {trend.get('keyword')}")
        print(f"平台: {trend.get('platform')}")
        print(f"source_url: {trend.get('source_url')}")

print(f"\n排序后微博数据数量: {weibo_count}")

print("\n测试完成！")