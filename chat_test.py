from langchain_core.messages import SystemMessage
from studybuddy.chat import chat

history = [
    SystemMessage(
        content="You are StudyBuddy, a friendly study helper. "
                "Encourage learners and ask a small question "
                "at the end of explanations."
    )
]

print("\n===== STUDYBUDDY CHAT =====")
print("Type 'exit' to stop chatting.\n")

while True:
    user_text = input("You: ")

    if user_text.lower() == "exit":
        print("StudyBuddy: Keep learning! Bye!")
        break

    reply, history = chat(history, user_text)

    print("StudyBuddy:", reply)