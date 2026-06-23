import json

with open("questions.json.txt", "r") as file:
    data = json.load(file)

for question in data:
    print(question["question_text"])

    for index, alternative in enumerate(question["alternatives"]):
        print(index + 1, "-", alternative)

    user_choice = int(input("Enter your answer: "))
    question["user_choice"] = user_choice

score = 0

for index, question in enumerate(data):
    if question["user_choice"] == question["correct_answer"]:
        score += 1
        result = "Correct Answer"
    else:
        result = "Wrong Answer"

    correct = question["alternatives"][question["correct_answer"] - 1]
    chosen = question["alternatives"][question["user_choice"] - 1]

    message = (
        f"{index + 1}. {result}\n"
        f"Your answer: {chosen}\n"
        f"Correct answer: {correct}\n"
    )

    print(message)

print(f"Score: {score}/{len(data)}")