from typing import List, Dict

def generate_images_from_storyboard(storyboard: List[Dict]) -> List[Dict]:
    images = []

    for frame in storyboard:
        images.append({
            "frame_id": frame["frame_id"],
            "prompt": frame["description"],
            "image_url": f"https://dummyimage.com/512x512/000/fff&text=frame{frame['frame_id']}"
        })

    return images
