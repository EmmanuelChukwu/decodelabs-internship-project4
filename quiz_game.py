# --- Data ---
questions = [
    {"question": "What is the capital of France?", "answer": "paris", "points": 1},
    {"question": "What is 5 multiplied by 6?", "answer": "30", "points": 1},
    {"question": "What language is this quiz written in?", "answer": "python", "points": 1},
]

# --- Initialize score ---
score = 0
total_points = len(questions)

# --- Run the quiz ---
print("=== GENERAL KNOWLEDGE QUIZ ===")
print(f"Answer {total_points} questions. Type your answer and press Enter.\n")

for item in questions:
    print(f"\n{item['question']}")
    user_answer = input("Your answer: ").strip().lower()

    if user_answer == item['answer']:
        print("Correct! +1 point")
        score += 1
    else:
        print(f"Wrong! The correct answer is: {item['answer'].capitalize()}")

# --- Final result ---
percentage = (score / total_points) * 100

print("\n--- QUIZ COMPLETE ---")
print(f"You scored {score} out of {total_points} ({percentage:.0f}%)")

if percentage == 100:
    print("Outstanding! Perfect score!")
elif percentage >= 60:
    print("Good effort! Keep practising.")
else:
    print("Keep studying — you'll get there!")