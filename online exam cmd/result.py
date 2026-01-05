# result.py

from datetime import datetime

def store_result(score, total):
    percentage = (score / total) * 100

    if percentage >= 50:
        status = "PASS"
    else:
        status = "FAIL"

    with open("results.txt", "a") as file:
        file.write(
            f"Score: {score}/{total} | "
            f"Percentage: {percentage}% | "
            f"Result: {status} | "
            f"Date: {datetime.now()}\n"
        )

    print("\nResult stored successfully in results.txt")
