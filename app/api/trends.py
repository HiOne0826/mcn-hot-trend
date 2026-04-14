from fastapi import APIRouter, Query, Depends
from sqlalchemy.orm import Session
from app.models.database import get_db, HotTrend
from app.crawler.douyin import fetch_douyin_trends
from app.crawler.weibo import fetch_weibo_trends
from app.crawler.baidu import fetch_baidu_trends
from app.crawler.zhihu import fetch_zhihu_trends
from app.processor.dedup import deduplicate_trends
from app.processor.sorter import sort_trends_by_heat_increase
from app.evaluator.rule_based import evaluate_trend

router = APIRouter()

@router.get("/trends")
async def get_trends(
    level: list[str] = Query(None, description="瓜级筛选"),
    risk_level: str = Query(None, description="风险等级筛选"),
    category: list[str] = Query(None, description="类目筛选"),
    platform: list[str] = Query(None, description="平台筛选"),
    sort_by: str = Query("increase", description="排序方式: increase(涨幅), absolute(绝对热度)"),
    limit: int = Query(200, description="数据量限制"),
    db: Session = Depends(get_db)
):
    query = db.query(HotTrend)
    
    # 筛选
    if level:
        query = query.filter(HotTrend.ai_level.in_(level))
    if risk_level:
        query = query.filter(HotTrend.ai_risk_level == risk_level)
    if category:
        query = query.filter(HotTrend.ai_category.in_(category))
    if platform:
        query = query.filter(HotTrend.platforms.in_(platform))
    
    # 排序
    if sort_by == "absolute":
        query = query.order_by(HotTrend.id.desc(), HotTrend.heat_current.desc())
    else:
        query = query.order_by(HotTrend.id.desc(), HotTrend.heat_1h_increase.desc())
    
    # 限制数据量
    trends = query.limit(limit).all()
    return [{
        "id": t.id,
        "keyword": t.keyword,
        "sources": t.sources,
        "source_url": t.sources,  # 确保返回source_url字段
        "heat_current": t.heat_current,
        "heat_1h_increase": t.heat_1h_increase,
        "platforms": t.platforms,
        "ai_level": t.ai_level or "小瓜",
        "ai_category": t.ai_category or "其他",
        "ai_risk_level": t.ai_risk_level or "低",
        "ai_recommend_account_type": t.ai_recommend_account_type or "综合账号",
        "ai_suggestion": t.ai_suggestion or "可做",
        "ai_confidence": t.ai_confidence or 0.8,
        "created_at": t.created_at,
        "updated_at": t.updated_at
    } for t in trends]

@router.get("/trends/{trend_id}")
async def get_trend(trend_id: int, db: Session = Depends(get_db)):
    trend = db.query(HotTrend).filter(HotTrend.id == trend_id).first()
    if not trend:
        return {"error": "Trend not found"}
    return {
        "id": trend.id,
        "keyword": trend.keyword,
        "sources": trend.sources,
        "heat_current": trend.heat_current,
        "heat_1h_increase": trend.heat_1h_increase,
        "platforms": trend.platforms,
        "ai_level": trend.ai_level,
        "ai_category": trend.ai_category,
        "ai_risk_level": trend.ai_risk_level,
        "ai_recommend_account_type": trend.ai_recommend_account_type,
        "ai_suggestion": trend.ai_suggestion,
        "ai_confidence": trend.ai_confidence,
        "created_at": trend.created_at,
        "updated_at": trend.updated_at
    }

@router.post("/refresh")
async def refresh_trends(db: Session = Depends(get_db)):
    # 抓取各平台热点
    douyin_trends = fetch_douyin_trends()
    weibo_trends = fetch_weibo_trends()
    baidu_trends = fetch_baidu_trends()
    zhihu_trends = fetch_zhihu_trends()
    
    # 合并去重
    all_trends = douyin_trends + weibo_trends + baidu_trends + zhihu_trends
    unique_trends = deduplicate_trends(all_trends)
    sorted_trends = sort_trends_by_heat_increase(unique_trends)
    
    # 评估并存储
    stored_count = 0
    for trend in sorted_trends:
        # 评估热点
        evaluated_trend = evaluate_trend(trend)
        
        # 确保keyword不为None
        keyword = evaluated_trend.get("keyword")
        if keyword:
            # 存储到数据库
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
    return {"status": "success", "count": stored_count}