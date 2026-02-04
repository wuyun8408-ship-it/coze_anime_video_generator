# app/tools/text_to_image.py

from typing import List, Optional
from PIL import Image
import uuid
import os


def text_to_image_generation(
    prompt: str,
    reference_image: Optional[str] = None,
    output_dir: str = "outputs/images"
) -> str:
    """
    文生图 / 图生图（占位实现，后续可接 SD / ComfyUI / Coze）
    """

    os.makedirs(output_dir, exist_ok=True)

    # ⚠️ 现在只是占位图，确保系统能跑通
    image = Image.new("RGB", (768, 1024), color=(30, 30, 30))

    filename = f"{uuid.uuid4().hex}.png"
    output_path = os.path.join(output_dir, filename)

    image.save(output_path)

    return output_path