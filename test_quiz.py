
from studybuddy.chains import make_quiz

# Generate quiz questions
questions = make_quiz("Python basics")

score = 0

print("\n===== STUDYBUDDY QUIZ =====\n")

for i, q in enumerate(questions, start=1):

    # Check correct answer index
    if not 0 <= q.correct_index <= 3:
        raise ValueError("Invalid correct answer index!")

    # Check that there are exactly 4 options
    if len(q.options) != 4:
        raise ValueError("Each question must have 4 options!")

    print(f"\nQuestion {i}: {q.question}")

    # Display all four options
    for j, option in enumerate(q.options):
        print(f"{j}. {option}")

    # Get user's answer
    answer = int(input("Enter your answer (0-3): "))

    if answer not in range(4):
        print("Invalid option! Please enter a number from 0 to 3.")
        continue

    # Check answer
    if answer == q.correct_index:
        print("Correct answer!")
        score += 1
    else:
        print("Wrong answer!")
        print("Correct answer:", q.options[q.correct_index])

# Display final score
print("\n===== QUIZ RESULT =====")
print(f"Your score: {score}/{len(questions)}")
