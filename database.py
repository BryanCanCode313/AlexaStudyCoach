import json

def load_questions():
    with open("questions.json", "r") as file:
        return json.load(file)

def load_scores():
    with open("scores.json", "r") as file:
        return json.load(file)

def save_scores(scores):
    with open("scores.json", "w") as file:
        json.dump(scores, file, indent=4)