import os
from dotenv import load_dotenv

# 加载环境变量
load_dotenv(dotenv_path="config/.env")

# API Keys
TIKHUB_API_KEY = os.getenv("TIKHUB_API_KEY")
VOLC_ACCESS_KEY = os.getenv("VOLC_ACCESS_KEY")
VOLC_SECRET_KEY = os.getenv("VOLC_SECRET_KEY")

# 抓取配置
DOUYIN_INTERVAL_MINUTES = int(os.getenv("DOUYIN_INTERVAL_MINUTES", "60"))
WEIBO_INTERVAL_MINUTES = int(os.getenv("WEIBO_INTERVAL_MINUTES", "30"))
BAIDU_INTERVAL_MINUTES = int(os.getenv("BAIDU_INTERVAL_MINUTES", "60"))
ZHIHU_INTERVAL_MINUTES = int(os.getenv("ZHIHU_INTERVAL_MINUTES", "60"))

# 相似度阈值
SIMILARITY_THRESHOLD = float(os.getenv("SIMILARITY_THRESHOLD", "0.8"))

# 数据库配置
DATABASE_PATH = "data/hot_trends.db"