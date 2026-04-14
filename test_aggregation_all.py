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

# 测试去重
print("\n测试去重...")
unique_trends = deduplicate_trends(all_trends)
print(f"去重后: {len(unique_trends)} 条")

# 检查去重后的数据
print("\n检查去重后的数据...")
platform_counts = {}
for trend in unique_trends:
    platform = trend.get('platform')
    if platform:
        if platform not in platform_counts:
            platform_counts[platform] = 0
        platform_counts[platform] += 1

print("去重后各平台数据数量:")
for platform, count in platform_counts.items():
    print(f"{platform}: {count} 条")

# 检查微博数据
print("\n检查微博数据...")
weibo_data = [trend for trend in unique_trends if trend.get('platform') == '微博']
if weibo_data:
    print(f"微博数据数量: {len(weibo_data)}")
    for i, trend in enumerate(weibo_data[:5]):
        print(f"第{i+1}条: {trend.get('keyword')} (热度: {trend.get('heat_current')}, URL: {trend.get('source_url')})")
else:
    print("没有微博数据")

# 测试排序
print("\n测试排序...")
sorted_trends = sort_trends_by_heat_increase(unique_trends)
print(f"排序后: {len(sorted_trends)} 条")

# 检查排序后的数据
print("\n检查排序后的数据...")
platform_counts_sorted = {}
for trend in sorted_trends:
    platform = trend.get('platform')
    if platform:
        if platform not in platform_counts_sorted:
            platform_counts_sorted[platform] = 0
        platform_counts_sorted[platform] += 1

print("排序后各平台数据数量:")
for platform, count in platform_counts_sorted.items():
    print(f"{platform}: {count} 条")

# 检查排序后的微博数据
print("\n检查排序后的微博数据...")
weibo_data_sorted = [trend for trend in sorted_trends if trend.get('platform') == '微博']
if weibo_data_sorted:
    print(f"微博数据数量: {len(weibo_data_sorted)}")
    for i, trend in enumerate(weibo_data_sorted[:5]):
        print(f"第{i+1}条: {trend.get('keyword')} (热度: {trend.get('heat_current')}, URL: {trend.get('source_url')})")
else:
    print("没有微博数据")

# 检查排序后的前20条数据
print("\n检查排序后的前20条数据...")
for i, trend in enumerate(sorted_trends[:20]):
    print(f"第{i+1}条: {trend.get('keyword')} (平台: {trend.get('platform')}, 热度: {trend.get('heat_current')})")

print("\n测试完成！")