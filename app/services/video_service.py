# app/services/video_service.py
import cv2

def images_to_video(image_paths, output_path="output.mp4", fps=6):
    """
    将图像序列转换为视频
    :param image_paths: 图像路径列表
    :param output_path: 输出的视频路径
    :param fps: 帧率
    :return: 视频输出路径
    """
    frame = cv2.imread(image_paths[0])  # 读取第一张图片来获取尺寸
    height, width, _ = frame.shape

    # 设置视频编写器
    video = cv2.VideoWriter(output_path, cv2.VideoWriter_fourcc(*"mp4v"), fps, (width, height))

    # 将所有图像写入视频
    for img in image_paths:
        video.write(cv2.imread(img))

    video.release()  # 完成视频写入
    return output_path