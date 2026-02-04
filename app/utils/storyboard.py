import re
from typing import List

def split_storyboard(text: str, max_frames: int = 6) -> List[str]:
    """
    将一句话拆成分镜描述
    """
    # 中文标点切分
    parts = re.split(r"[，。！？；]", text)
    parts = [p.strip() for p in parts if p.strip()]

    if len(parts) >= 3:
        return parts[:max_frames]

    # 兜底：自动扩写分镜
    storyboard = [
        f"{text}，远景，环境铺垫",
        f"{text}，中景，角色登场",
        f"{text}，近景，表情特写",
        f"{text}，动作瞬间，动态姿态",
    ]

    return storyboard[:max_frames]