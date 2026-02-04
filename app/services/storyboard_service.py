from typing import List, Dict

def generate_storyboard(prompt: str) -> List[Dict]:
    """
    文 → 分镜（mock）
    后面可换成 Coze API
    """
    return [
        {
            "frame_id": 1,
            "shot": "远景",
            "description": f"{prompt}，远景，建立环境",
        },
        {
            "frame_id": 2,
            "shot": "中景",
            "description": f"{prompt}，人物动作展开",
        },
        {
            "frame_id": 3,
            "shot": "特写",
            "description": f"{prompt}，情绪高潮",
        }
    ]