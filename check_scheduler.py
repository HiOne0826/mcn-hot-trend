from app.scheduler import scheduler

# 检查定时任务列表
jobs = scheduler.get_jobs()
print("定时任务列表:")
for job in jobs:
    print(f"ID: {job.id}")
    print(f"名称: {job.name}")
    print(f"触发器: {job.trigger}")
    print(f"参数: {job.args}")
    print(f"下次执行时间: {job.next_run_time}")
    print("---")
