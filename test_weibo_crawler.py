from app.crawler.weibo import fetch_weibo_trends

# 测试微博爬虫
weibo_trends = fetch_weibo_trends()
print(f"微博爬虫返回的数据数量: {len(weibo_trends)}")

# 打印前3条数据
if weibo_trends:
    print("\n前3条微博数据:")
    for i, trend in enumerate(weibo_trends[:3]):
        print(f"\n第{i+1}条:")
        print(f"关键词: {trend.get('keyword')}")
        print(f"热度: {trend.get('heat_current')}")
        print(f"平台: {trend.get('platform')}")
        print(f"source_url: {trend.get('source_url')}")