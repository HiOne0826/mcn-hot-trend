from sqlalchemy import create_engine, Column, Integer, String, Float, DateTime, func
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from app.config import DATABASE_PATH

Base = declarative_base()

# 创建数据库引擎
engine = create_engine(f'sqlite:///{DATABASE_PATH}', echo=False)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

class HotTrend(Base):
    __tablename__ = "hot_trends"
    
    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    keyword = Column(String, nullable=False, index=True)
    sources = Column(String)
    heat_current = Column(Integer, index=True)
    heat_1h_increase = Column(Integer, index=True)
    platforms = Column(String, index=True)
    ai_level = Column(String, index=True)
    ai_category = Column(String, index=True)
    ai_risk_level = Column(String, index=True)
    ai_recommend_account_type = Column(String)
    ai_suggestion = Column(String)
    ai_confidence = Column(Float)
    created_at = Column(DateTime, default=func.current_timestamp())
    updated_at = Column(DateTime, default=func.current_timestamp(), onupdate=func.current_timestamp())

# 初始化数据库
def init_database():
    Base.metadata.create_all(bind=engine)

# 依赖项：获取数据库会话
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# 初始化数据库
init_database()