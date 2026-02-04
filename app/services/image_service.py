# app/services/image_service.py
from app.services.video_service import images_to_video  # 导入视频生成方法

def generate_anime_video_pipeline(prompt: str):
    """
    生成动漫视频的完整流程
    :param prompt: 提示词
    :return: 生成的视频文件路径
    """
    # 调用图像生成的相关逻辑（假设你已经实现图像生成）
    # 生成图像列表（这里用 mock 数据作为示例）
    image_paths = ["image1.png", "image2.png", "image3.png"]  # 假设这是生成的图像路径

    # 调用图像合成视频的函数
    video_path = images_to_video(image_paths, output_path="outputs/anime.mp4")
    return video_path