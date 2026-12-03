import json

def load_dataset():
    with open("data/farmer_data.json", "r", encoding="utf-8") as file:
        return json.load(file)