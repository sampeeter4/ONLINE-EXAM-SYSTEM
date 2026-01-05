# main.py

from login import login
from timer import exam_timer
from questions import show_questions, questions
from evaluation import evaluate
from result import store_result

print("Online Examination System Started")
print("Program is running...")

if login():
    exam_timer()                 # Exam timer starts
    answers = show_questions()   # User answers submitted
    score = evaluate(answers)    # Automatic evaluation
    store_result(score, len(questions))  # Result stored in file
else:
    print("Access Denied")
