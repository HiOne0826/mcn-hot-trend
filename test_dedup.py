from app.crawler.weibo import fetch_weibo_trends
from app.crawler.douyin import fetch_douyin_trends
from app.processor.dedup import deduplicate_trends
from app.services.embedding import get_embedding, calculate_similarity

# 测试微博和抖音的爬虫
weibo_trends = fetch_weibo_trends()
douyin_trends = fetch_douyin_trends()

print(f"微博: {len(weibo_trends)} 条")
print(f"抖音: {len(douyin_trends)} 条")

# 检查前5条微博数据
print("\n前5条微博数据:")
for i, trend in enumerate(weibo_trends[:5]):
    print(f"第{i+1}条: {trend.get('keyword')} (热度: {trend.get('heat_current')})")

# 检查前5条抖音数据
print("\n前5条抖音数据:")
for i, trend in enumerate(douyin_trends[:5]):
    print(f"第{i+1}条: {trend.get('keyword')} (热度: {trend.get('heat_current')})")

# 测试相似度计算
print("\n测试相似度计算:")
if weibo_trends and douyin_trends:
    weibo_keyword = weibo_trends[0].get('keyword')
    douyin_keyword = douyin_trends[0].get('keyword')
    
    print(f"微博关键词: {weibo_keyword}")
    print(f"抖音关键词: {douyin_keyword}")
    
    weibo_embedding = get_embedding(weibo_keyword)
    douyin_embedding = get_embedding(douyin_keyword)
    
    similarity = calculate_similarity(weibo_embedding, douyin_embedding)
    print(f"相似度: {similarity}")

# 测试精确去重
print("\n测试精确去重:")
all_trends = weibo_trends + douyin_trends
keyword_map = {}
for trend in all_trends:
    keyword = trend.get("keyword", "")
    if keyword:
        if keyword in keyword_map:
            existing = keyword_map[keyword]
            if trend.get("heat_current", 0) > existing.get("heat_current", 0):
                keyword_map[keyword] = trend
        else:
            keyword_map[keyword] = trend

unique_trends = list(keyword_map.values())
print(f"精确去重后: {len(unique_trends)} 条")

# 检查精确去重后的数据
print("\n精确去重后的数据:")
weibo_count = 0
douyin_count = 0
for trend in unique_trends[:20]:
    platform = trend.get('platform')
    if platform == '微博':
        weibo_count += 1
    elif platform == '抖音':
        douyin_count += 1
    print(f"关键词: {trend.get('keyword')}, 平台: {platform}, 热度: {trend.get('heat_current')}")

print(f"\n精确去重后微博数据数量: {weibo_count}")
print(f"精确去重后抖音数据数量: {douyin_count}")

print("\n测试完成！")