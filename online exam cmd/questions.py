questions = [
    {
        "question": "1. What is the capital of India?",
        "options": ["A. Delhi", "B. Mumbai", "C. Chennai", "D. Kolkata"],
        "answer": "A"
    },
    {
        "question": "2. Which language is used for this project?",
        "options": ["A. Java", "B. Python", "C. C++", "D. PHP"],
        "answer": "B"
    },
    {
        "question": "3. What does CLI stand for?",
        "options": ["A. Command Line Interface", "B. Computer Language Input", "C. Code Logic Interface", "D. Common Language Input"],
        "answer": "A"
    },
    {
        "question": "4. Which keyword is used to define a function in Python?",
        "options": ["A. function", "B. define", "C. def", "D. fun"],
        "answer": "C"
    },
    {
        "question": "5. Which data type is used to store multiple values in Python?",
        "options": ["A. int", "B. float", "C. list", "D. string"],
        "answer": "C"
    },
    {
        "question": "6. Which symbol is used for comments in Python?",
        "options": ["A. //", "B. #", "C. /* */", "D. --"],
        "answer": "B"
    },
    {
        "question": "7. Which file mode is used to read a file?",
        "options": ["A. w", "B. a", "C. r", "D. x"],
        "answer": "C"
    },
    {
        "question": "8. Which loop is used to iterate over a list?",
        "options": ["A. if", "B. while", "C. for", "D. switch"],
        "answer": "C"
    },
    {
        "question": "9. What is the output of 5 + 3 in Python?",
        "options": ["A. 53", "B. 8", "C. Error", "D. None"],
        "answer": "B"
    },
    {
        "question": "10. Which module is used for time delay?",
        "options": ["A. sys", "B. math", "C. date", "D. time"],
        "answer": "D"
    },
    {
        "question": "11. What does len() function do?",
        "options": ["A. Adds values", "B. Finds length", "C. Sorts list", "D. Deletes value"],
        "answer": "B"
    },
    {
        "question": "12. Which data structure uses key-value pairs?",
        "options": ["A. list", "B. tuple", "C. dictionary", "D. set"],
        "answer": "C"
    },
    {
        "question": "13. Which keyword is used for conditional checking?",
        "options": ["A. for", "B. if", "C. def", "D. return"],
        "answer": "B"
    },
    {
        "question": "14. What is used to store exam results permanently?",
        "options": ["A. Variable", "B. List", "C. File", "D. Function"],
        "answer": "C"
    },
    {
        "question": "15. Which function is used to take input from user?",
        "options": ["A. get()", "B. scan()", "C. read()", "D. input()"],
        "answer": "D"
    }
]
def show_questions():
    answers = []

    print("\nAnswer the following questions:")

    for q in questions:
        print("\n" + q["question"])   # ✅ FIX HERE
        for opt in q["options"]:
            print(opt)

        ans = input("Enter your answer (A/B/C/D): ").upper()
        answers.append(ans)

    return answers