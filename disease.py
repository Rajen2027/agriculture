from PIL import Image

def detect_disease(image):
    img = Image.open(image).convert("RGB")

    # Demo Output
    return "Leaf Spot (Demo)"