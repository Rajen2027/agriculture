import json
import os

FILE_NAME = "farmer_profile.json"

def save_profile(profile):
    with open(FILE_NAME, "w") as file:
        json.dump(profile, file, indent=4)

def load_profile():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    return {}