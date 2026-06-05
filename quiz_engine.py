import json
import random

def load_question(subject, difficulty):
    path = f"data/{subject}.json"

    with open(path, "r") as f:
        questions = json.load(f)

    filtered = [q for q in questions if q["difficulty"] == difficulty]

    return random.choice(filtered)