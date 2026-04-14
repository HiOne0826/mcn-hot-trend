from app.crawler.douyin import fetch_douyin_trends
from app.crawler.weibo import fetch_weibo_trends
from app.crawler.baidu import fetch_baidu_trends
from app.crawler.zhihu import fetch_zhihu_trends
from app.models.database import SessionLocal, HotTrend
from sqlalchemy import desc
from datetime import datetime, timedelta
import json

def calculate_increase(db, keyword, platform, current_heat):
    """计算涨幅"""
    # 查找最近一次的同关键词同平台数据
    recent_trend = db.query(HotTrend).filter(
        HotTrend.keyword == keyword,
        HotTrend.platforms.contains(platform)
    ).order_by(desc(HotTrend.created_at)).first()
    
    if recent_trend:
        # 计算涨幅
        increase = current_heat - recent_trend.heat_current
        return max(0, increase)  # 确保涨幅不为负
    else:
        # 第一次抓取，涨幅为0
        return 0

def process_trends(platform=None):
    """处理热点数据"""
    db = SessionLocal()
    try:
        all_trends = []
        
        # 根据平台参数抓取对应平台的热点
        if platform is None or platform == "douyin":
            try:
                douyin_trends = fetch_douyin_trends()
                all_trends.extend(douyin_trends)
                print("Douyin trends fetched successfully")
            except Exception as e:
                print(f"Fetch douyin trends error: {e}")
        
        if platform is None or platform == "weibo":
            try:
                weibo_trends = fetch_weibo_trends()
                all_trends.extend(weibo_trends)
                print("Weibo trends fetched successfully")
            except Exception as e:
                print(f"Fetch weibo trends error: {e}")
        
        if platform is None or platform == "baidu":
            try:
                baidu_trends = fetch_baidu_trends()
                all_trends.extend(baidu_trends)
                print("Baidu trends fetched successfully")
            except Exception as e:
                print(f"Fetch baidu trends error: {e}")
        
        if platform is None or platform == "zhihu":
            try:
                zhihu_trends = fetch_zhihu_trends()
                all_trends.extend(zhihu_trends)
                print("Zhihu trends fetched successfully")
            except Exception as e:
                print(f"Fetch zhihu trends error: {e}")
        
        # 处理每个热点
        processed_count = 0
        for trend in all_trends:
            # 跳过关键词为 None 或空的情况
            if not trend.get("keyword"):
                continue
            
            # 计算涨幅
            trend["heat_1h_increase"] = calculate_increase(
                db, trend["keyword"], trend["platform"], trend["heat_current"]
            )
            
            # 保存到数据库
            # 这里需要注意去重逻辑，暂时先简单保存
            new_trend = HotTrend(
                keyword=trend["keyword"],
                platforms=trend["platform"],
                heat_current=trend["heat_current"],
                heat_1h_increase=trend["heat_1h_increase"],
                sources=json.dumps([trend["platform"]])
            )
            db.add(new_trend)
            processed_count += 1
        
        db.commit()
        print(f"Processed {processed_count} trends")
        return all_trends
    except Exception as e:
        print(f"Process trends error: {e}")
        db.rollback()
        return []
    finally:
        db.close()
