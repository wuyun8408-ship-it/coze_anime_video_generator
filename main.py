# main.py
from fastapi import FastAPI
from app.api.v1.anime import router as anime_router
from app.services.image_service import generate_anime_video_pipeline

app = FastAPI()

# 将路由包含到 FastAPI 应用中
app.include_router(anime_router)

# 在应用启动时自动执行某些任务
@app.on_event("startup")
async def auto_run_on_startup():
    prompt = "一位武侠少女在山巅舞剑，雪花飘飞，国漫风格"
    print(f"自动生成动漫视频：{prompt}")
    # 调用生成动漫视频的服务方法
    video_path = generate_anime_video_pipeline(prompt)
    print(f"生成的视频文件路径: {video_path}")

scheduler.add_job(auto_generate_anime_video, 'interval', minutes=10)

scheduler.start()
@app.get("/")
async def root():
    return {"message": "Hello FastAPI"}
@app.on_event("startup")
async def startup_event():
    print("应用已启动，定时任务已开始。")