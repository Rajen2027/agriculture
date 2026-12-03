import json
import os


os.makedirs("history", exist_ok=True)

HISTORY_FILE = "history/chat_history.json"

def save_chat(question, answer):

    if os.path.exists(HISTORY_FILE):

        with open(HISTORY_FILE, "r", encoding="utf-8") as file:
            data = json.load(file)

    else:
        data = []

    data.append({

        "question": question,

        "answer": answer

    })

    with open(HISTORY_FILE, "w", encoding="utf-8") as file:

        json.dump(data, file, indent=4)

def load_chat():
    import os
    import json

    if os.path.exists(HISTORY_FILE):
        with open(HISTORY_FILE, "r", encoding="utf-8") as file:
            return json.load(file)

    return []        