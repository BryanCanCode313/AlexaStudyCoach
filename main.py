import json
import random

# --------------------
# Load Questions
# --------------------

with open("questions.json", "r") as file:
    questions = json.load(file)

# --------------------
# Load Scores
# --------------------

with open("scores.json", "r") as file:
    scores = json.load(file)

# --------------------
# Pick Random Question
# --------------------

question = random.choice(questions)

print("\n============================")
print(" Security+ Study Coach")
print("============================\n")

print(question["question"])

print()

for i, choice in enumerate(question["choices"], start=1):
    print(f"{i}. {choice}")

answer = input("\nYour answer: ")

selected = answer

if answer.isdigit():

    index = int(answer) - 1

    if index >= 0 and index < len(question["choices"]):

        selected = question["choices"][index]

# --------------------
# Check Answer
# --------------------

if selected.lower() == question["answer"].lower():

    print("\n✅ Correct!")

    scores["correct"] += 1

else:

    print("\n❌ Incorrect.")

    print("Correct Answer:", question["answer"])

    scores["incorrect"] += 1

print("\nExplanation:")

print(question["explanation"])

# --------------------
# Save Scores
# --------------------

with open("scores.json", "w") as file:

    json.dump(scores, file, indent=4)

# --------------------
# Display Score
# --------------------

total = scores["correct"] + scores["incorrect"]

print("\n============================")

print("Total Questions:", total)

print("Correct:", scores["correct"])

print("Incorrect:", scores["incorrect"])

if total > 0:

    percent = (scores["correct"] / total) * 100

    print(f"Accuracy: {percent:.1f}%")

print("============================")