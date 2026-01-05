# timer.py
import time

def exam_timer():
    duration = 5   # ⏱ 5 seconds
    print("\nExam started (Time limit: 5 seconds)")

    while duration > 0:
        seconds = duration
        print(f"Time left: 00:{seconds:02d}", end="\r")
        time.sleep(1)
        duration -= 1

    print("\nTime is up! Exam auto-submitted.")
