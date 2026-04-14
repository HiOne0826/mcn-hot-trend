from app.crawler.weibo import fetch_weibo_trends
from app.evaluator.rule_based import evaluate_trend

# 测试微博爬虫
weibo_trends = fetch_weibo_trends()
print(f"微博爬虫返回的数据数量: {len(weibo_trends)}")

# 测试评估
if weibo_trends:
    print("\n测试评估:")
    trend = weibo_trends[0]
    evaluated_trend = evaluate_trend(trend)
    print(f"原始数据 source_url: {trend.get('source_url')}")
    print(f"评估后数据 source_url: {evaluated_trend.get('source_url')}")
    print(f"评估后数据类型: {type(evaluated_trend.get('source_url'))}")
    print(f"评估后数据平台: {evaluated_trend.get('platform')}")

# 测试其他平台
print("\n\n测试其他平台:")
from app.crawler.baidu import fetch_baidu_trends
from app.crawler.zhihu import fetch_zhihu_trends
from app.crawler.douyin import fetch_douyin_trends

baidu_trends = fetch_baidu_trends()
if baidu_trends:
    baidu_trend = baidu_trends[0]
    evaluated_baidu_trend = evaluate_trend(baidu_trend)
    print(f"百度数据 source_url: {evaluated_baidu_trend.get('source_url')}")
    print(f"百度数据平台: {evaluated_baidu_trend.get('platform')}")

zhihu_trends = fetch_zhihu_trends()
if zhihu_trends:
    zhihu_trend = zhihu_trends[0]
    evaluated_zhihu_trend = evaluate_trend(zhihu_trend)
    print(f"知乎数据 source_url: {evaluated_zhihu_trend.get('source_url')}")
    print(f"知乎数据平台: {evaluated_zhihu_trend.get('platform')}")

douyin_trends = fetch_douyin_trends()
if douyin_trends:
    douyin_trend = douyin_trends[0]
    evaluated_douyin_trend = evaluate_trend(douyin_trend)
    print(f"抖音数据 source_url: {evaluated_douyin_trend.get('source_url')}")
    print(f"抖音数据平台: {evaluated_douyin_trend.get('platform')}")