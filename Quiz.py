print("================================")
print("      WELCOME TO THE QUIZ")
print("================================")

questions = [
    {
        "question": "1. What does CPU stand for?",
        "options": ["A. Central Process Unit",
                    "B. Central Processing Unit",
                    "C. Computer Processing Unit",
                    "D. Control Processing Unit"],
        "answer": "B"
    },

    {
        "question": "2. Which language is used for Web Development?",
        "options": ["A. Python",
                    "B. Java",
                    "C. HTML",
                    "D. C++"],
        "answer": "C"
    },

    {
        "question": "3. Which keyword is used to define a function in Python?",
        "options": ["A. function",
                    "B. define",
                    "C. def",
                    "D. fun"],
        "answer": "C"
    },

    {
        "question": "4. Which data type is immutable in Python?",
        "options": ["A. List",
                    "B. Dictionary",
                    "C. Set",
                    "D. Tuple"],
        "answer": "D"
    },

    {
        "question": "5. What is the extension of a Python file?",
        "options": ["A. .java",
                    "B. .py",
                    "C. .html",
                    "D. .cpp"],
        "answer": "B"
    }
]

score = 0

for q in questions:
    print("\n" + q["question"])

    for option in q["options"]:
        print(option)

    user_answer = input("Enter your answer (A/B/C/D): ").upper()

    if user_answer == q["answer"]:
        print("✅ Correct Answer!")
        score += 1
    else:
        print("❌ Wrong Answer!")
        print("Correct Answer is:", q["answer"])

print("\n================================")
print("          QUIZ RESULT")
print("================================")
print("Your Score:", score, "/", len(questions))

percentage = (score / len(questions)) * 100
print("Percentage:", percentage, "%")

if percentage >= 80:
    print("Grade: A")
elif percentage >= 60:
    print("Grade: B")
elif percentage >= 40:
    print("Grade: C")
else:
    print("Grade: Fail")

print("Thank You for Playing!")
