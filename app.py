QUESTIONS = [
    {
        "question": "What command creates a new local Git repository?",
        "answer": "git init"
    },
    {
        "question": "What file lists files that Git should ignore?",
        "answer": ".gitignore"
    },
    {
        "question": "What command uploads local commits to a remote repository?",
        "answer": "git push"
    }
]

def check_answer(user_answer: str, correct_answer: str) -> bool:
    """Compare user input against the correct answer, ignoring case and extra spaces."""
    return user_answer.strip().lower() == correct_answer.strip().lower()

def run_quiz(questions: list[dict]) -> int:
    """Run the interactive Q&A loop and return the final score."""
    score = 0
    print("--- Welcome to the Q&A Test ---\n")

    for index, item in enumerate(questions, start=1):
        print(f"Question {index}: {item['question']}")
        user_input = input("Your answer: ")

        if check_answer(user_input, item["answer"]):
            print("Correct!\n")
            score += 1
        else:
            print(f"Wrong. The correct answer was: {item['answer']}\n")

    print(f"Quiz complete! You scored {score} out of {len(questions)}.")
    return score

if __name__ == "__main__":
    run_quiz(QUESTIONS)
