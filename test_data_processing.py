from app.crawler.weibo import fetch_weibo_trends
from app.processor.dedup import deduplicate_trends
from app.processor.sorter import sort_trends_by_heat_increase

# 测试微博爬虫
weibo_trends = fetch_weibo_trends()
print(f"微博爬虫返回的数据数量: {len(weibo_trends)}")

# 打印前3条原始数据
if weibo_trends:
    print("\n前3条原始微博数据:")
    for i, trend in enumerate(weibo_trends[:3]):
        print(f"\n第{i+1}条:")
        print(f"关键词: {trend.get('keyword')}")
        print(f"热度: {trend.get('heat_current')}")
        print(f"平台: {trend.get('platform')}")
        print(f"source_url: {trend.get('source_url')}")

# 测试去重
print("\n\n测试去重:")
deduplicated = deduplicate_trends(weibo_trends)
print(f"去重后的数据数量: {len(deduplicated)}")

# 打印前3条去重后的数据
if deduplicated:
    print("\n前3条去重后的数据:")
    for i, trend in enumerate(deduplicated[:3]):
        print(f"\n第{i+1}条:")
        print(f"关键词: {trend.get('keyword')}")
        print(f"热度: {trend.get('heat_current')}")
        print(f"平台: {trend.get('platform')}")
        print(f"source_url: {trend.get('source_url')}")

# 测试排序
print("\n\n测试排序:")
sorted_trends = sort_trends_by_heat_increase(deduplicated)
print(f"排序后的数据数量: {len(sorted_trends)}")

# 打印前3条排序后的数据
if sorted_trends:
    print("\n前3条排序后的数据:")
    for i, trend in enumerate(sorted_trends[:3]):
        print(f"\n第{i+1}条:")
        print(f"关键词: {trend.get('keyword')}")
        print(f"热度: {trend.get('heat_current')}")
        print(f"平台: {trend.get('platform')}")
        print(f"source_url: {trend.get('source_url')}")