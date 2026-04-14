from app.crawler.zhihu import fetch_zhihu_trends
from app.crawler.douyin import fetch_douyin_trends
from app.crawler.weibo import fetch_weibo_trends
from app.crawler.baidu import fetch_baidu_trends
from app.processor.dedup import deduplicate_trends
from app.processor.sorter import sort_trends_by_heat_increase
from app.evaluator.rule_based import evaluate_trend
from app.models.database import get_db, HotTrend

print("抓取各平台热点...")
douyin_trends = fetch_douyin_trends()
weibo_trends = fetch_weibo_trends()
baidu_trends = fetch_baidu_trends()
zhihu_trends = fetch_zhihu_trends()

print(f"抖音: {len(douyin_trends)} 条, 热度: {douyin_trends[0]['heat_current'] if douyin_trends else 'N/A'}")
print(f"微博: {len(weibo_trends)} 条, 热度: {weibo_trends[0]['heat_current'] if weibo_trends else 'N/A'}")
print(f"百度: {len(baidu_trends)} 条, 热度: {baidu_trends[0]['heat_current'] if baidu_trends else 'N/A'}")
print(f"知乎: {len(zhihu_trends)} 条, 热度: {zhihu_trends[0]['heat_current'] if zhihu_trends else 'N/A'}")

all_trends = douyin_trends + weibo_trends + baidu_trends + zhihu_trends
print(f"\n总数据量: {len(all_trends)}")

unique_trends = deduplicate_trends(all_trends)
print(f"去重后: {len(unique_trends)}")

sorted_trends = sort_trends_by_heat_increase(unique_trends)

db = next(get_db())
stored_count = 0

for trend in sorted_trends:
    evaluated_trend = evaluate_trend(trend)
    keyword = evaluated_trend.get("keyword")
    if keyword:
        db_trend = HotTrend(
            keyword=keyword,
            sources=evaluated_trend.get("source_url"),
            heat_current=evaluated_trend.get("heat_current"),
            heat_1h_increase=evaluated_trend.get("heat_1h_increase", 0),
            platforms=evaluated_trend.get("platform"),
            ai_level=evaluated_trend.get("ai_level"),
            ai_category=evaluated_trend.get("ai_category"),
            ai_risk_level=evaluated_trend.get("ai_risk_level"),
            ai_recommend_account_type=evaluated_trend.get("ai_recommend_account_type"),
            ai_suggestion=evaluated_trend.get("ai_suggestion"),
            ai_confidence=evaluated_trend.get("ai_confidence")
        )
        db.add(db_trend)
        stored_count += 1

db.commit()
print(f"\n存储总数: {stored_count}")

print("\n各平台数据统计:")
for platform in ["抖音", "微博", "百度", "知乎"]:
    count = db.query(HotTrend).filter(HotTrend.platforms == platform).count()
    avg_heat = db.query(HotTrend).filter(HotTrend.platforms == platform).all()
    avg = sum(t.heat_current for t in avg_heat) / len(avg_heat) if avg_heat else 0
    print(f"{platform}: {count} 条, 平均热度: {avg:.0f}")