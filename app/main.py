from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from fastapi.requests import Request

from app.api import trends
from app.scheduler import start_scheduler

app = FastAPI()

# 挂载静态文件
app.mount("/static", StaticFiles(directory="app/static"), name="static")

# 模板目录
templates = Jinja2Templates(directory="app/templates")

# 注册路由
app.include_router(trends.router, prefix="/api")

@app.on_event("startup")
async def startup_event():
    start_scheduler()

@app.get("/")
async def root(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

@app.get("/api/scheduler/jobs")
async def get_scheduler_jobs():
    """获取定时任务列表"""
    from app.scheduler import scheduler
    jobs = []
    for job in scheduler.get_jobs():
        jobs.append({
            "id": job.id,
            "name": job.name,
            "trigger": str(job.trigger),
            "args": job.args,
            "next_run_time": job.next_run_time.isoformat() if job.next_run_time else None
        })
    return {"jobs": jobs}