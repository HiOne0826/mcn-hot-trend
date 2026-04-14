from apscheduler.schedulers.background import BackgroundScheduler
from app.crawler import process_trends
from app.config import DOUYIN_INTERVAL_MINUTES, WEIBO_INTERVAL_MINUTES, BAIDU_INTERVAL_MINUTES, ZHIHU_INTERVAL_MINUTES

scheduler = BackgroundScheduler()

def start_scheduler():
    # 为每个平台单独配置定时任务
    # 抖音：每小时1次
    scheduler.add_job(
        process_trends,
        'interval',
        minutes=DOUYIN_INTERVAL_MINUTES,
        id='process_douyin_trends',
        replace_existing=True,
        args=["douyin"]
    )
    
    # 微博：每30分钟1次
    scheduler.add_job(
        process_trends,
        'interval',
        minutes=WEIBO_INTERVAL_MINUTES,
        id='process_weibo_trends',
        replace_existing=True,
        args=["weibo"]
    )
    
    # 百度：每小时1次
    scheduler.add_job(
        process_trends,
        'interval',
        minutes=BAIDU_INTERVAL_MINUTES,
        id='process_baidu_trends',
        replace_existing=True,
        args=["baidu"]
    )
    
    # 知乎：每小时1次
    scheduler.add_job(
        process_trends,
        'interval',
        minutes=ZHIHU_INTERVAL_MINUTES,
        id='process_zhihu_trends',
        replace_existing=True,
        args=["zhihu"]
    )
    
    scheduler.start()
    print("Scheduler started")