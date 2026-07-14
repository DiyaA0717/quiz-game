import json
import random
from datetime import datetime

def load_questions(filename="questions.json"):
    with open(filename, "r") as file:
        return json.load(file)

def load_history(filename="history.json"):
    try:
        with open(filename, "r") as file:
            return json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        return []

def save_history(history, filename="history.json"):
    with open(filename, "w") as file:
        json.dump(history, file, indent=4)

def get_categories(questions):
    categories = []
    for q in questions:
        if q["category"] not in categories:
            categories.append(q["category"])
    categories.sort()
    return categories

def choose_category(questions):
    categories = get_categories(questions)
    print("\nChoose a category:")
    print("  0. All categories")
    for idx, cat in enumerate(categories, start=1):
        print(f"  {idx}. {cat}")

    choice = input("Enter number: ")

    if not choice.isdigit() or int(choice) not in range(0, len(categories) + 1):
        print("Invalid choice, defaulting to All categories.")
        return questions

    choice = int(choice)
    if choice == 0:
        return questions

    selected_category = categories[choice - 1]

    filtered_questions = []
    for q in questions:
        if q["category"] == selected_category:
            filtered_questions.append(q)

    return filtered_questions

def run_quiz(questions):
    score = 0
    random.shuffle(questions)

    for i, q in enumerate(questions, start=1):
        print(f"\nQ{i}: {q['question']}")
        for idx, option in enumerate(q["options"], start=1):
            print(f"  {idx}. {option}")

        user_input = input("Your answer (enter option number): ")

        if not user_input.isdigit() or int(user_input) not in range(1, len(q["options"]) + 1):
            print("Invalid input, skipping this question.")
            continue

        selected_option = q["options"][int(user_input) - 1]

        if selected_option == q["answer"]:
            print("Correct!")
            score += 1
        else:
            print(f"Wrong! The correct answer was: {q['answer']}")

    print(f"\nQuiz over! Your score: {score}/{len(questions)}")
    return score

def show_leaderboard(history):
    if not history:
        print("\nNo past attempts yet.")
        return

    print("\n--- Leaderboard (Top 5 attempts) ---")
    sorted_history = sorted(history, key=lambda x: x["score"], reverse=True)
    for i, entry in enumerate(sorted_history[:5], start=1):
        print(f"{i}. Score: {entry['score']}/{entry['total']}  |  Date: {entry['date']}")

def main_menu():
    while True:
        print("\n===== QUIZ GAME =====")
        print("1. Play Quiz")
        print("2. View Leaderboard")
        print("3. Exit")
        choice = input("Choose an option (1-3): ")

        if choice == "1":
            all_questions = load_questions()
            questions = choose_category(all_questions)

            if not questions:
                print("No questions found in that category.")
                continue

            score = run_quiz(questions)

            history = load_history()
            history.append({
                "score": score,
                "total": len(questions),
                "date": datetime.now().strftime("%Y-%m-%d %H:%M")
            })
            save_history(history)

        elif choice == "2":
            history = load_history()
            show_leaderboard(history)

        elif choice == "3":
            print("Thanks for playing! Goodbye.")
            break

        else:
            print("Invalid choice, please enter 1, 2, or 3.")

if __name__ == "__main__":
    main_menu()