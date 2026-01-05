# evaluation.py

from questions import questions

def evaluate(user_answers):
    score = 0
    total = len(questions)

    for i in range(total):
        if i < len(user_answers):
            if user_answers[i] == questions[i]["answer"]:
                score += 1

    percentage = (score / total) * 100

    print("\n----- Exam Result -----")
    print("Total Questions :", total)
    print("Correct Answers :", score)
    print("Percentage      :", percentage)

    if percentage >= 50:
        print("Result          : PASS")
    else:
        print("Result          : FAIL")

    return score
