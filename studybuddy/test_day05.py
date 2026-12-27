
from studybuddy.chains import make_flashcards

# Generate flashcards
result = make_flashcards("Python basics")

print("\nTOPIC:", result.topic)
print("\n--- FLASHCARDS ---\n")

for i, card in enumerate(result.cards, start=1):
    print(f"Flashcard {i}")
    print("Q:", card.question)
    print("A:", card.answer)
    print()
