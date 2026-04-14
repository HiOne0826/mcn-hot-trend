from app.crawler.weibo import fetch_weibo_trends
from app.crawler.douyin import fetch_douyin_trends
from app.processor.dedup import deduplicate_trends
from app.processor.sorter import sort_trends_by_heat_increase

# 测试微博和抖音的爬虫
weibo_trends = fetch_weibo_trends()
douyin_trends = fetch_douyin_trends()

print(f"微博: {len(weibo_trends)} 条")
print(f"抖音: {len(douyin_trends)} 条")

# 检查微博数据的热度涨幅
print("\n检查微博数据的热度涨幅:")
for i, trend in enumerate(weibo_trends[:10]):
    print(f"第{i+1}条: {trend.get('keyword')} (热度: {trend.get('heat_current')}, 涨幅: {trend.get('heat_1h_increase', 0)})")

# 检查抖音数据的热度涨幅
print("\n检查抖音数据的热度涨幅:")
for i, trend in enumerate(douyin_trends[:10]):
    print(f"第{i+1}条: {trend.get('keyword')} (热度: {trend.get('heat_current')}, 涨幅: {trend.get('heat_1h_increase', 0)})")

# 测试数据聚合和处理
print("\n测试数据聚合和处理...")
all_trends = weibo_trends + douyin_trends
unique_trends = deduplicate_trends(all_trends)
sorted_trends = sort_trends_by_heat_increase(unique_trends)

print(f"去重后: {len(unique_trends)} 条")
print(f"排序后: {len(sorted_trends)} 条")

# 检查排序后的数据
print("\n检查排序后的数据...")
platform_counts = {}
for trend in sorted_trends:
    platform = trend.get('platform')
    if platform:
        if platform not in platform_counts:
            platform_counts[platform] = 0
        platform_counts[platform] += 1

print("排序后各平台数据数量:")
for platform, count in platform_counts.items():
    print(f"{platform}: {count} 条")

# 检查前200条数据
print("\n检查前200条数据...")
platform_counts_top200 = {}
for trend in sorted_trends[:200]:
    platform = trend.get('platform')
    if platform:
        if platform not in platform_counts_top200:
            platform_counts_top200[platform] = 0
        platform_counts_top200[platform] += 1

print("前200条数据各平台数量:")
for platform, count in platform_counts_top200.items():
    print(f"{platform}: {count} 条")

print("\n测试完成！")