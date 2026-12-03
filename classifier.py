import os
import numpy as np

try:
    import tensorflow as tf
except Exception:
    tf = None

MODEL_PATH = "model/crop_model.keras"
model = None

if tf is not None and os.path.exists(MODEL_PATH):
    try:
        model = tf.keras.models.load_model(MODEL_PATH)
    except Exception:
        model = None

CLASS_NAMES = [
    "Rice",
    "Wheat",
    "Maize",
    "Potato",
    "Tomato"
]

def detect_crop(image_path):
    if tf is None:
        return "Crop Detection Unavailable (TensorFlow not installed)"

    if model is None:
        return "Crop Model Not Found"

    try:
        img = tf.keras.utils.load_img(image_path, target_size=(224, 224))
        img = tf.keras.utils.img_to_array(img)
        img = np.expand_dims(img, axis=0)
        img = img / 255.0

        prediction = model.predict(img, verbose=0)
        index = np.argmax(prediction)

        return CLASS_NAMES[index]

    except Exception as e:
        return f"Error: {e}"