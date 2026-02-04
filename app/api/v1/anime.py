# app/api/v1/anime.py
from fastapi import APIRouter
from app.services.image_service import generate_anime_video_pipeline  # 导入服务方法

router = APIRouter()

# 创建生成动漫视频的 API 路由
@router.post("/api/v1/generate/anime-video")
async def generate_anime_video(prompt: str):
    """
    生成动漫视频的接口
    :param prompt: 输入的提示词，用于生成动漫视频
    :return: 视频生成成功信息
    """
    try:
        # 调用生成动漫视频的服务方法
        video_path = generate_anime_video_pipeline(prompt)
        return {"message": "Video generated successfully", "video_path": video_path}
    except Exception as e:
        return {"error": str(e)}
