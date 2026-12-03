import os

def detect_crop(image_path):
    if not os.path.exists(image_path):
        return "Image Not Found"

    return "Rice (Demo)"