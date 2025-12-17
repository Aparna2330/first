def quiz():
    questions = [
        {"question": "What is the capital of France?", "answer": "Paris"},
        {"question": "What is 2 + 2?", "answer": "4"},
        {"question": "What is the largest planet?", "answer": "Jupiter"}
    ]
    
    score = 0
    for q in questions:
        user_answer = input(q["question"] + " ")
        if user_answer.lower() == q["answer"].lower():
            score += 1
            print("Correct!\n")
        else:
            print(f"Wrong! The answer is {q['answer']}\n")
    
    print(f"Your score: {score}/{len(questions)}")

if __name__ == "__main__":
    quiz()