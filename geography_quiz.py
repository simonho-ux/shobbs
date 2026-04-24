# Geography Quiz

print("Welcome to the Geography Quiz!")
score = 0

questions = [
    {"question": "What is the capital of France?", "answer": "Paris"},
    {"question": "Which river is the longest in the world?", "answer": "Nile"},
    {"question": "Which country has a maple leaf on its flag?", "answer": "Canada"},
    {"question": "What is the largest desert in the world?", "answer": "Sahara"},
    {"question": "What mountain range separates Europe and Asia?", "answer": "Ural Mountains"},
    {"question": "Which ocean is the largest?", "answer": "Pacific Ocean"},
    {"question": "What is the currency of Japan?", "answer": "Yen"},
    {"question": "Which country is known as the Land of the Rising Sun?", "answer": "Japan"},
    {"question": "What is the smallest country in the world?", "answer": "Vatican City"},
    {"question": "Which continent is known as the Dark Continent?", "answer": "Africa"}
]

for q in questions:
    user_answer = input(q["question"] + " ")
    if user_answer.strip().lower() == q["answer"].lower():
        print("Correct!")
        score += 1
    else:
        print(f"Wrong! The correct answer is {q['answer']}")

print(f"Your total score is {score} out of {len(questions)}")